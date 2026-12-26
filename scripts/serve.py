"""Local development server launcher with automatic browser opening for AI Learning Studio."""

from __future__ import annotations

import argparse
from functools import partial
import http.server
from pathlib import Path
import socket
import ssl
import subprocess
import sys
import threading
import time
import webbrowser

DEFAULT_PORT = 8000
REPO_ROOT = Path(__file__).resolve().parent.parent
DIST_DIR = REPO_ROOT / "dist"
DEFAULT_CERT_PATH = REPO_ROOT / "certs" / "localhost.cer.pem"
DEFAULT_KEY_PATH = REPO_ROOT / "certs" / "localhost.key.pem"
TLS_HANDSHAKE_TIMEOUT_SECONDS = 10.0
REQUEST_TIMEOUT_SECONDS = 30.0


class LocalRequestHandler(http.server.SimpleHTTPRequestHandler):
    """HTTP handler without reverse DNS lookups for snappy local responses."""

    def address_string(self) -> str:
        return self.client_address[0]


class _TLSRequestMixin:
    """Perform TLS handshakes inside worker threads so stalled preconnects never block."""

    ssl_context: ssl.SSLContext | None = None

    def process_request_thread(self, request: socket.socket, client_address: tuple[str, int]) -> None:
        conn = request
        try:
            if self.ssl_context is not None:
                conn.settimeout(TLS_HANDSHAKE_TIMEOUT_SECONDS)
                conn = self.ssl_context.wrap_socket(conn, server_side=True)
            conn.settimeout(REQUEST_TIMEOUT_SECONDS)
            self.finish_request(conn, client_address)
        except (ssl.SSLError, TimeoutError, ConnectionResetError, BrokenPipeError, OSError):
            pass
        except Exception:
            self.handle_error(conn, client_address)
        finally:
            self.shutdown_request(conn)


class DualStackTLSHTTPServer(_TLSRequestMixin, http.server.ThreadingHTTPServer):
    """Multi-threaded dual-stack (IPv6 + IPv4) server with optional per-thread TLS."""

    address_family = socket.AF_INET6
    allow_reuse_address = True
    daemon_threads = True

    def server_bind(self) -> None:
        self.socket.setsockopt(socket.IPPROTO_IPV6, socket.IPV6_V6ONLY, 0)
        super().server_bind()


class IPv4TLSHTTPServer(_TLSRequestMixin, http.server.ThreadingHTTPServer):
    """Fallback multi-threaded IPv4 server when dual-stack IPv6 is unavailable."""

    allow_reuse_address = True
    daemon_threads = True


def create_server(
    port: int,
    *,
    directory: Path,
    tls_files: tuple[Path, Path] | None = None,
) -> http.server.ThreadingHTTPServer:
    """Create a multi-threaded dual-stack local server with optional TLS."""
    handler_cls = partial(LocalRequestHandler, directory=str(directory))
    try:
        httpd: http.server.ThreadingHTTPServer = DualStackTLSHTTPServer(("::", port), handler_cls)
    except OSError:
        httpd = IPv4TLSHTTPServer(("", port), handler_cls)

    if tls_files is not None:
        cert_path, key_path = tls_files
        ssl_context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        ssl_context.load_cert_chain(certfile=str(cert_path), keyfile=str(key_path))
        httpd.ssl_context = ssl_context

    return httpd


def resolve_tls_files(
    *,
    force_http: bool = False,
    cert_arg: str | None = None,
    key_arg: str | None = None,
    default_cert: Path = DEFAULT_CERT_PATH,
    default_key: Path = DEFAULT_KEY_PATH,
) -> tuple[Path, Path] | None:
    """Resolve TLS certificate and key paths, or return None to use plain HTTP."""
    if force_http:
        return None

    if cert_arg or key_arg:
        cert_path = Path(cert_arg).expanduser().resolve() if cert_arg else default_cert
        key_path = Path(key_arg).expanduser().resolve() if key_arg else default_key
        if not cert_path.is_file():
            raise FileNotFoundError(f"TLS certificate file not found: {cert_path}")
        if not key_path.is_file():
            raise FileNotFoundError(f"TLS private key file not found: {key_path}")
        return cert_path, key_path

    if default_cert.is_file() and default_key.is_file():
        return default_cert, default_key

    return None


def run_build() -> bool:
    print("[1/2] Running build pipeline (python3 scripts/build.py)...")
    result = subprocess.run([sys.executable, "scripts/build.py"], cwd=REPO_ROOT)
    return result.returncode == 0


def normalize_target_path(raw_path: str) -> str:
    """Normalize input path to standard URL path with leading slash."""
    if not raw_path:
        return "/"

    path = raw_path.strip().replace("\\", "/")
    if path.startswith("pages/sections/"):
        path = path[len("pages/sections/"):]
    elif path.startswith("/pages/sections/"):
        path = path[len("/pages/sections/"):]

    if path.endswith(".md"):
        path = path[:-3]
    elif path.endswith(".html"):
        path = path[:-5]
    if path.endswith("/index"):
        path = path[:-6]

    path = path.strip("/")
    if not path:
        return "/"

    return f"/{path}/"


def open_browser(port: int, target_path: str, scheme: str = "http") -> None:
    time.sleep(0.8)
    url = f"{scheme}://localhost:{port}{target_path}"
    print(f"Opening browser at {url} ...")
    webbrowser.open(url)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Local development server for AI Learning Studio"
    )
    parser.add_argument(
        "path",
        nargs="?",
        default="",
        help="Optional relative path or route to open (e.g. image-ai/crayon-travel-poster)",
    )
    parser.add_argument(
        "-p",
        "--port",
        type=int,
        default=DEFAULT_PORT,
        help=f"Port number to listen on (default: {DEFAULT_PORT})",
    )
    parser.add_argument(
        "-P",
        "--path-opt",
        dest="path_flag",
        default="",
        help="Target page path (alternative to positional argument)",
    )
    parser.add_argument(
        "-n",
        "--no-browser",
        action="store_true",
        help="Do not open web browser automatically",
    )
    parser.add_argument(
        "--no-build",
        action="store_true",
        help="Skip build step before starting server",
    )
    parser.add_argument(
        "--http",
        action="store_true",
        help="Force plain HTTP instead of HTTPS",
    )
    parser.add_argument(
        "--cert",
        default=None,
        help="Path to TLS certificate PEM file",
    )
    parser.add_argument(
        "--key",
        default=None,
        help="Path to TLS private key PEM file",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    try:
        tls_files = resolve_tls_files(
            force_http=args.http,
            cert_arg=args.cert,
            key_arg=args.key,
        )
    except FileNotFoundError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)

    if not args.no_build:
        if not run_build():
            print("Build failed. Aborting server launch.", file=sys.stderr)
            sys.exit(1)

    scheme = "https" if tls_files else "http"
    target_path = normalize_target_path(args.path_flag or args.path)
    if tls_files is None and not args.http:
        print("Note: certs/localhost.cer.pem or certs/localhost.key.pem not found; falling back to HTTP.")
    print(f"\n[2/2] Starting local web server on {scheme}://localhost:{args.port}")
    if target_path != "/":
        print(f"Target page: {scheme}://localhost:{args.port}{target_path}")
    print("Press Ctrl+C to stop the server.\n")

    if not args.no_browser:
        threading.Thread(
            target=open_browser,
            args=(args.port, target_path, scheme),
            daemon=True,
        ).start()

    with create_server(args.port, directory=DIST_DIR, tls_files=tls_files) as httpd:
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServer stopped.")


if __name__ == "__main__":
    main()
