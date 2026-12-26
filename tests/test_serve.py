"""Unit tests for local HTTPS development server helpers (scripts/serve.py)."""

from __future__ import annotations

from pathlib import Path
import tempfile
import unittest

from scripts.serve import normalize_target_path, resolve_tls_files

REPO_ROOT = Path(__file__).resolve().parent.parent


class ServeScriptTests(unittest.TestCase):
    def test_gitignore_excludes_certs_and_pem(self) -> None:
        gitignore_lines = {
            line.strip()
            for line in (REPO_ROOT / ".gitignore").read_text(encoding="utf-8").splitlines()
            if line.strip() and not line.strip().startswith("#")
        }
        self.assertIn("certs/", gitignore_lines)
        self.assertIn("*.pem", gitignore_lines)

    def test_normalize_target_path(self) -> None:
        self.assertEqual(normalize_target_path(""), "/")
        self.assertEqual(normalize_target_path("image-ai/color-portrait"), "/image-ai/color-portrait/")
        self.assertEqual(normalize_target_path("pages/sections/image-ai/typography.md"), "/image-ai/typography/")

    def test_resolve_tls_files_uses_defaults_when_present(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            tmp = Path(tmp_dir)
            cert = tmp / "localhost.cer.pem"
            key = tmp / "localhost.key.pem"
            cert.write_text("dummy cert", encoding="utf-8")
            key.write_text("dummy key", encoding="utf-8")
            self.assertEqual(
                resolve_tls_files(default_cert=cert, default_key=key),
                (cert, key),
            )

    def test_resolve_tls_files_force_http_returns_none(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            tmp = Path(tmp_dir)
            cert = tmp / "localhost.cer.pem"
            key = tmp / "localhost.key.pem"
            cert.write_text("dummy cert", encoding="utf-8")
            key.write_text("dummy key", encoding="utf-8")
            self.assertIsNone(
                resolve_tls_files(force_http=True, default_cert=cert, default_key=key)
            )

    def test_resolve_tls_files_falls_back_when_default_missing(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            tmp = Path(tmp_dir)
            self.assertIsNone(
                resolve_tls_files(
                    default_cert=tmp / "missing.cer.pem",
                    default_key=tmp / "missing.key.pem",
                )
            )

    def test_resolve_tls_files_explicit_missing_raises(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            tmp = Path(tmp_dir)
            with self.assertRaises(FileNotFoundError):
                resolve_tls_files(
                    cert_arg=str(tmp / "missing.cer.pem"),
                    key_arg=str(tmp / "missing.key.pem"),
                )

    def test_create_server_handles_parallel_https_requests(self) -> None:
        from concurrent.futures import ThreadPoolExecutor
        import ssl
        import threading
        import urllib.request
        from scripts.serve import DEFAULT_CERT_PATH, DEFAULT_KEY_PATH, create_server

        if not (DEFAULT_CERT_PATH.is_file() and DEFAULT_KEY_PATH.is_file()):
            self.skipTest("Local certs/ not present")

        with tempfile.TemporaryDirectory() as tmp_dir:
            tmp = Path(tmp_dir)
            (tmp / "index.html").write_text("<h1>OK</h1>", encoding="utf-8")
            with create_server(0, directory=tmp, tls_files=(DEFAULT_CERT_PATH, DEFAULT_KEY_PATH)) as httpd:
                port = httpd.server_address[1]
                thread = threading.Thread(target=httpd.serve_forever, daemon=True)
                thread.start()
                ctx = ssl._create_unverified_context()

                def fetch(host: str) -> int:
                    with urllib.request.urlopen(f"https://{host}:{port}/", context=ctx, timeout=5) as resp:
                        body = resp.read().decode("utf-8")
                        self.assertIn("<h1>OK</h1>", body)
                        return resp.status

                try:
                    hosts = ["localhost", "127.0.0.1"] * 4
                    with ThreadPoolExecutor(max_workers=8) as pool:
                        statuses = list(pool.map(fetch, hosts))
                    self.assertEqual(statuses, [200] * 8)
                finally:
                    httpd.shutdown()


if __name__ == "__main__":
    unittest.main()
