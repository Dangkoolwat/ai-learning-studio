"""Visual layout regression and accessibility baseline tests for representative pages.

Runs automatically under pytest in CI when Playwright is installed.
Optional screenshot capture: set ALS_CAPTURE_VISUAL_DIR=/path/to/dir to export
header, sidebar, and main-content PNGs for diffing across CSS changes.
Optional axe-core check: runs automatically if axe_playwright_python is installed.
"""

from __future__ import annotations

from functools import partial
import http.server
import os
from pathlib import Path
import socketserver
import threading
import unittest

try:
    from playwright.sync_api import sync_playwright

    PLAYWRIGHT_AVAILABLE = True
except ImportError:
    PLAYWRIGHT_AVAILABLE = False

try:
    from axe_playwright_python.sync_playwright import Axe

    AXE_AVAILABLE = True
except ImportError:
    AXE_AVAILABLE = False


REPRESENTATIVE_ROUTES: tuple[str, ...] = (
    "/",
    "/image-ai/",
    "/ai-practice/vacation-plan-basic/",
    "/image-ai/color-portrait/",
    "/ai-assistant/life-story-interviewer/",
    "/image-ai/travel-photo-diary/",
    "/404.html",
)

VIEWPORTS: tuple[tuple[str, dict[str, int]], ...] = (
    ("desktop", {"width": 1280, "height": 800}),
    ("mobile", {"width": 375, "height": 667}),
)


def _route_slug(route: str) -> str:
    cleaned = route.strip("/").replace("/", "_").replace(".html", "")
    return cleaned or "home"


@unittest.skipUnless(PLAYWRIGHT_AVAILABLE, "Playwright is not installed. Skipping visual and a11y tests.")
class TestVisualAndA11y(unittest.TestCase):
    """Browser-level layout geometry and accessibility checks across representative pages."""

    server: socketserver.TCPServer
    server_thread: threading.Thread
    port: int
    dist_dir: Path

    @classmethod
    def setUpClass(cls) -> None:
        if not PLAYWRIGHT_AVAILABLE:
            return

        cls.repo_root = Path(__file__).resolve().parent.parent
        cls.dist_dir = cls.repo_root / "dist"
        if not (cls.dist_dir / "index.html").exists():
            raise RuntimeError("dist/index.html not found. Run python3 scripts/build.py before running browser tests.")

        handler = partial(http.server.SimpleHTTPRequestHandler, directory=str(cls.dist_dir))
        cls.server = socketserver.TCPServer(("127.0.0.1", 0), handler)
        cls.port = cls.server.server_address[1]
        cls.server_thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.server_thread.start()

    @classmethod
    def tearDownClass(cls) -> None:
        if hasattr(cls, "server"):
            cls.server.shutdown()
            cls.server.server_close()

    def test_layout_geometry_and_overflow_across_viewports(self) -> None:
        """Verify zero horizontal overflow, clean region geometry, and loaded images across viewports."""
        capture_dir_env = os.environ.get("ALS_CAPTURE_VISUAL_DIR", "").strip()
        capture_dir = Path(capture_dir_env) if capture_dir_env else None
        if capture_dir is not None:
            capture_dir.mkdir(parents=True, exist_ok=True)

        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            try:
                for vp_name, vp_size in VIEWPORTS:
                    context = browser.new_context(viewport=vp_size)
                    page = context.new_page()
                    for route in REPRESENTATIVE_ROUTES:
                        url = f"http://127.0.0.1:{self.port}{route}"
                        page.goto(url, wait_until="networkidle")

                        metrics = page.evaluate(
                            """() => {
                              const header = document.querySelector('.site-header');
                              const main = document.querySelector('main#main-content');
                              const nav = document.querySelector('.site-navigation');
                              const headerRect = header ? header.getBoundingClientRect() : null;
                              const mainRect = main ? main.getBoundingClientRect() : null;
                              const navRect = nav ? nav.getBoundingClientRect() : null;
                              const badImgs = [];
                              for (const img of document.querySelectorAll('img')) {
                                const rect = img.getBoundingClientRect();
                                const visible = rect.width > 0 && rect.height > 0;
                                if (visible && (!img.complete || img.naturalWidth === 0 || !img.getAttribute('width') || !img.getAttribute('height'))) {
                                  badImgs.push({
                                    src: img.getAttribute('src'),
                                    complete: img.complete,
                                    naturalWidth: img.naturalWidth,
                                    width: img.getAttribute('width'),
                                    height: img.getAttribute('height'),
                                  });
                                }
                              }
                              return {
                                scrollWidth: document.documentElement.scrollWidth,
                                innerWidth: window.innerWidth,
                                headerRect,
                                mainRect,
                                navRect,
                                badImgs,
                              };
                            }"""
                        )

                        self.assertLessEqual(
                            metrics["scrollWidth"],
                            metrics["innerWidth"] + 1,
                            f"Horizontal overflow on {route} ({vp_name}): {metrics['scrollWidth']} > {metrics['innerWidth']}",
                        )
                        self.assertIsNotNone(metrics["headerRect"], f"Missing .site-header on {route} ({vp_name})")
                        self.assertIsNotNone(metrics["mainRect"], f"Missing main#main-content on {route} ({vp_name})")
                        self.assertGreater(metrics["headerRect"]["height"], 0)
                        self.assertGreater(metrics["mainRect"]["width"], 0)
                        self.assertGreater(metrics["mainRect"]["height"], 0)
                        if vp_name == "desktop":
                            self.assertIsNotNone(metrics["navRect"], f"Missing .site-navigation on {route} ({vp_name})")
                            self.assertGreater(metrics["navRect"]["width"], 0)
                            self.assertLessEqual(
                                metrics["navRect"]["right"],
                                metrics["mainRect"]["left"] + 1,
                                f"Sidebar overlaps main content on {route}",
                            )
                        self.assertEqual(metrics["badImgs"], [], f"Invalid visible images on {route} ({vp_name}): {metrics['badImgs']}")

                        if capture_dir is not None:
                            slug = _route_slug(route)
                            page.locator(".site-header").screenshot(path=str(capture_dir / f"{slug}_{vp_name}_header.png"))
                            page.locator("main#main-content").screenshot(path=str(capture_dir / f"{slug}_{vp_name}_main.png"))
                            if vp_name == "desktop":
                                page.locator(".site-navigation").screenshot(path=str(capture_dir / f"{slug}_{vp_name}_nav.png"))
                    context.close()
            finally:
                browser.close()

    def test_accessibility_baseline_across_representative_pages(self) -> None:
        """Verify core a11y semantics (lang, single H1, skip link, alt, accessible names, IDs, keyboard focus)."""
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            try:
                context = browser.new_context(viewport={"width": 1280, "height": 800})
                page = context.new_page()
                for route in REPRESENTATIVE_ROUTES:
                    url = f"http://127.0.0.1:{self.port}{route}"
                    page.goto(url, wait_until="networkidle")

                    report = page.evaluate(
                        """() => {
                          const lang = document.documentElement.lang;
                          const h1s = [...document.querySelectorAll('h1')];
                          const h1Texts = h1s.map(h => (h.textContent || '').trim());
                          const skip = document.querySelector('.skip-link');
                          const skipHref = skip ? skip.getAttribute('href') : null;
                          const skipTargetExists = skipHref && skipHref.startsWith('#')
                            ? !!document.querySelector(skipHref)
                            : false;

                          const missingAlt = [...document.querySelectorAll('img')]
                            .filter(img => !img.hasAttribute('alt'))
                            .map(img => img.getAttribute('src'));

                          const unnamedControls = [];
                          for (const el of document.querySelectorAll('button, a, input, select, textarea')) {
                            const rect = el.getBoundingClientRect();
                            if (rect.width === 0 || rect.height === 0) continue;
                            const id = el.getAttribute('id');
                            const hasLabel = id ? !!document.querySelector(`label[for="${CSS.escape(id)}"]`) : false;
                            const name = (
                              el.getAttribute('aria-label') ||
                              el.getAttribute('aria-labelledby') ||
                              el.getAttribute('title') ||
                              (el.textContent || '').trim() ||
                              (hasLabel ? 'label' : '')
                            );
                            if (!name) {
                              unnamedControls.push({ tag: el.tagName, cls: el.className });
                            }
                          }

                          const seenIds = new Set();
                          const dupIds = [];
                          for (const el of document.querySelectorAll('[id]')) {
                            const id = el.getAttribute('id');
                            if (!id) continue;
                            if (seenIds.has(id)) dupIds.push(id);
                            seenIds.add(id);
                          }

                          return {
                            lang,
                            h1Count: h1s.length,
                            h1Texts,
                            skipTargetExists,
                            missingAlt,
                            unnamedControls,
                            dupIds,
                          };
                        }"""
                    )

                    self.assertEqual(report["lang"], "ko", f"Unexpected html[lang] on {route}")
                    self.assertEqual(report["h1Count"], 1, f"Expected 1 H1 on {route}, got {report['h1Count']}")
                    self.assertTrue(report["h1Texts"][0], f"Empty H1 on {route}")
                    self.assertTrue(report["skipTargetExists"], f"Missing skip-link target on {route}")
                    self.assertEqual(report["missingAlt"], [], f"Images missing alt on {route}: {report['missingAlt']}")
                    self.assertEqual(report["unnamedControls"], [], f"Unnamed controls on {route}: {report['unnamedControls']}")
                    self.assertEqual(report["dupIds"], [], f"Duplicate IDs on {route}: {report['dupIds']}")

                    page.keyboard.press("Tab")
                    active_tag = page.evaluate("document.activeElement ? document.activeElement.tagName : 'NONE'")
                    self.assertNotIn(active_tag, {"BODY", "NONE"}, f"Tab did not focus an element on {route}")

                    if AXE_AVAILABLE:
                        axe_results = Axe().run(page)
                        severe = [
                            v for v in axe_results.response.get("violations", [])
                            if v.get("impact") in {"critical", "serious"}
                        ]
                        self.assertEqual(severe, [], f"Severe axe violations on {route}: {severe}")
                context.close()
            finally:
                browser.close()


if __name__ == "__main__":
    unittest.main()
