"""Unit tests for template loading, context building, and page rendering."""

from pathlib import Path
import unittest

from core.errors import BuildError
from core.navigation import load_navigation
from core.page_registry import load_page_registry
from core.template_engine import (
    build_body_class,
    build_navigation_items_html,
    load_approved_templates,
    render_placeholder_template,
    route_href_for_output,
)
from core.template_models import APPROVED_TEMPLATE_SPECS
from core.template_validation import validate_template_source


class TemplateEngineTests(unittest.TestCase):
    """Test suite for HTML template engine operations."""

    def setUp(self) -> None:
        self.repo_root = Path(__file__).resolve().parent.parent
        self.templates = load_approved_templates(self.repo_root)
        self.nav_data = load_navigation(self.repo_root / "data")
        self.registry = load_page_registry(self.repo_root / "data")

    def test_load_approved_templates(self) -> None:
        """Verify all approved templates are properly loaded and cached."""
        self.assertTrue(len(self.templates.base_html) > 0)
        self.assertTrue(len(self.templates.head_html) > 0)
        self.assertTrue(len(self.templates.site_header_html) > 0)
        self.assertTrue(len(self.templates.navigation_html) > 0)
        self.assertTrue(len(self.templates.footer_html) > 0)

    def test_build_body_class(self) -> None:
        """Verify body class name resolution."""
        body_class = build_body_class("image-ai", "static-prompt", "image-ai")
        self.assertIn("page-id-image-ai", body_class)
        self.assertIn("page-section-image-ai", body_class)

    def test_route_href_for_output(self) -> None:
        """Verify relative href link generation across paths."""
        dist_root = self.repo_root / "dist"
        cur = dist_root / "ai-assistant" / "language-tutor-guide" / "index.html"
        href = route_href_for_output(cur, "/image-ai/typography/", dist_root)
        self.assertEqual(href, "../../image-ai/typography/")

    def test_render_placeholder_template(self) -> None:
        """Verify simple placeholder replacement."""
        tpl = "Hello {{ title }}!"
        rendered = render_placeholder_template(
            tpl,
            template_name="test",
            approved_placeholders=("title",),
            replacements={"title": "World"},
        )
        self.assertEqual(rendered, "Hello World!")

    def test_course_navigation_renders_nested_courses_and_preserves_other_sections(self) -> None:
        """Verify thinking-with-ai renders nested course groups while non-course sections stay flat."""
        dist_root = self.repo_root / "dist"
        active_page = next(p for p in self.registry.pages if p.id == "thinking-with-ai-metacognition-overview")
        output_path = dist_root / "thinking-with-ai" / "metacognition-overview" / "index.html"
        html = build_navigation_items_html(
            current_page=active_page,
            registry=self.registry,
            navigation=self.nav_data,
            current_output_path=output_path,
            dist_root=dist_root,
        )
        self.assertIn('<li class="sub-nav-course-item is-course-active">', html)
        self.assertIn('<span class="sub-nav-course-title">1코스 · 제1원리 사고법</span>', html)
        self.assertIn('<span class="sub-nav-course-title">2코스 · 멘탈 모델</span>', html)
        self.assertIn('<span class="sub-nav-course-title">3코스 · 메타인지</span>', html)
        self.assertIn('<span class="sub-nav-course-title">4코스 · 시스템 사고</span>', html)
        self.assertIn('<span class="sub-nav-course-title">5코스 · 빠른 생각, 느린 생각</span>', html)
        self.assertIn('<span class="sub-nav-course-title">6코스 · 불확실성 시대의 판단과 전략</span>', html)
        self.assertIn('<ul class="sub-nav-course-list">', html)
        self.assertIn("sub-nav-course-overview", html)
        self.assertIn('<li class="sub-nav-standalone-item">', html)
        thinking_section = next(s for s in self.nav_data.sections if s.id == "thinking-with-ai")
        expected_course_count = len({item.course for item in thinking_section.items if item.course})
        self.assertEqual(html.count('<li class="sub-nav-course-item is-course-active">'), 1)
        self.assertEqual(html.count('<li class="sub-nav-course-item">'), expected_course_count - 1)

        # Verify grouped non-course sections render collapsible group lists without course containers,
        # while ungrouped sections stay flat without data-lesson-groups.
        patterns_start = html.index("프롬프트 패턴 연습")
        snippets_start = html.index("프롬프트 한 스푼")
        ready_start = html.index("바로 써보기")
        assistant_start = html.index("나만의 AI 만들기")
        thinking_start = html.index("AI와 함께 생각하기")
        image_start = html.index("이미지 만들기")

        for section_slice in (
            html[patterns_start:snippets_start],
            html[snippets_start:ready_start],
            html[image_start:],
        ):
            self.assertIn("data-lesson-groups", section_slice)
            self.assertIn("sub-nav-group-header", section_slice)
            self.assertNotIn("sub-nav-course-item", section_slice)

        for flat_slice in (
            html[:patterns_start],
            html[ready_start:assistant_start],
            html[assistant_start:thinking_start],
        ):
            self.assertNotIn("sub-nav-course-item", flat_slice)
            self.assertNotIn("data-lesson-groups", flat_slice)

    def test_head_template_allows_pretendard_cdn_and_blocks_other_jsdelivr_urls(self) -> None:
        """Verify Pretendard CDN CSS is allowed while arbitrary external CDN URLs remain blocked."""
        head_spec = next(s for s in APPROVED_TEMPLATE_SPECS if s.logical_name == "head")
        head_path = self.repo_root / head_spec.relative_path
        head_text = head_path.read_text(encoding="utf-8")

        validate_template_source(head_path, head_text, spec=head_spec)

        malicious_text = head_text + '\n<script src="https://cdn.jsdelivr.net/npm/evil/index.js"></script>'
        with self.assertRaises(BuildError):
            validate_template_source(head_path, malicious_text, spec=head_spec)


if __name__ == "__main__":
    unittest.main()
