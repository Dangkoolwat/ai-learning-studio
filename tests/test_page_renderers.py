"""Unit tests for page renderers and dispatcher."""

from dataclasses import replace
from pathlib import Path
import unittest

from core.build_pipeline import parse_page_source
from core.component_engine import load_approved_component_templates
from core.errors import BuildError
from core.lesson_references import SOURCE, URLS, without_reference_tags
from core.page_registry import load_page_registry
from core.page_renderers import APPROVED_RENDERER_IDS, RENDERER_REGISTRY, render_page
from core.renderer_models import PageRendererContext
from core.renderer_validation import parse_renderer_source
from core.renderers.base import render_markdown_fragment


class PageRenderersTests(unittest.TestCase):
    """Test suite for page renderers registry and dispatching."""

    def setUp(self) -> None:
        self.repo_root = Path(__file__).resolve().parent.parent
        self.component_templates = load_approved_component_templates(self.repo_root)
        self.registry = load_page_registry(self.repo_root / "data")

    def test_reference_links_are_scoped_to_the_bibliography(self) -> None:
        heading = "# 참고 자료 및 출처\n\n"
        citation = f"[2] Farnam Street. [First Principles Thinking]({URLS[1]})."
        two_digit_citation = f"[11] Centers for Disease Control and Prevention (CDC). [What Counts as Physical Activity for Adults]({URLS[10]})."
        source = Path(SOURCE)
        self.assertEqual(len(URLS), 11)
        html = render_markdown_fragment(heading + citation, source_path=source)
        self.assertIn('id="references"', html)
        self.assertIn('target="_blank" rel="noopener noreferrer"', html)
        self.assertNotIn("://", without_reference_tags(html))
        self.assertIn("://", without_reference_tags(html.replace('target="_blank"', 'target="_self"')))
        two_digit_html = render_markdown_fragment(heading + two_digit_citation, source_path=source)
        self.assertIn('class="reference-number">[11]</span>', two_digit_html)
        self.assertIn('target="_blank" rel="noopener noreferrer"', two_digit_html)
        self.assertNotIn("://", without_reference_tags(two_digit_html))
        for path, text in (
            (Path("other.md"), heading + citation),
            (Path("pages/sections/thinking-with-ai/first-principles.md"), heading + citation),
            (source, citation),
            (source, heading + citation.replace("https:", "http:")),
            (source, heading + citation.replace(URLS[1], URLS[1] + "other/")),
            (source, heading + citation.replace("[First", "![First")),
            (source, heading + citation.replace("[2]", "[3]")),
            (source, heading + two_digit_citation.replace("[11]", "[12]")),
            (source, heading + two_digit_citation.replace("[11]", "[99]")),
        ):
            with self.subTest(text=text, path=path), self.assertRaises(BuildError):
                render_markdown_fragment(text, source_path=path)

    def test_lesson_table(self) -> None:
        table = "| A | B |\n| --- | --- |\n| <script> | [홈](/) |"
        html = render_markdown_fragment(table, source_path=Path("lesson.md"))
        self.assertIn('<th scope="col">A</th>', html)
        self.assertIn('<td>&lt;script&gt;</td><td><a href="/">홈</a></td>', html)
        fenced = render_markdown_fragment(f"```\n{table}\n```", source_path=Path("lesson.md"))
        self.assertNotIn("<table", fenced)
        with self.assertRaisesRegex(BuildError, "inconsistent table columns"):
            render_markdown_fragment(table + "\n| invalid |", source_path=Path("lesson.md"))

    def test_renderer_registry_completeness(self) -> None:
        """Verify all approved renderer IDs are registered."""
        for renderer_id in APPROVED_RENDERER_IDS:
            self.assertIn(renderer_id, RENDERER_REGISTRY)
            self.assertTrue(callable(RENDERER_REGISTRY[renderer_id]))

    def test_lesson_worksheet_keeps_literal_text(self) -> None:
        html = render_markdown_fragment("```worksheet\n1. 목표\n답: <메모>\n```", source_path=Path("lesson.md"))
        self.assertIn("<pre data-worksheet><code>1. 목표\n답: &lt;메모&gt;</code></pre>", html)

    def test_render_static_prompt_page(self) -> None:
        """Verify static-prompt page renderer execution."""
        entry = self.registry.page_by_id("ready-to-use")
        if entry:
            source_path = self.repo_root / entry.source
            page_src = parse_page_source(source_path)
            parsed_renderer = parse_renderer_source(page_src.raw_source_text, source_path=source_path)
            rendered_md_html = render_markdown_fragment(parsed_renderer.markdown_body, source_path=source_path)

            ctx = PageRendererContext(
                page_id=entry.id,
                page_type=entry.type,
                page_route=entry.route,
                page_section=entry.section or "",
                page_title=entry.title,
                page_description=entry.description,
                page_lang=entry.lang,
                source_path=source_path,
                raw_markdown_source=page_src.raw_source_text,
                parsed_front_matter=page_src.front_matter,
                markdown_body=parsed_renderer.markdown_body,
                rendered_markdown_html=rendered_md_html,
                heading_structure=parsed_renderer.heading_structure,
                source_heading_count=parsed_renderer.source_heading_count,
                active_theme_id="studio-default",
                control_blocks=parsed_renderer.control_blocks,
                component_templates=self.component_templates,
            )
            result = render_page(ctx)
            self.assertEqual(result.renderer_name, "static-prompt")
            self.assertTrue(len(result.main_html) > 0)
            self.assertTrue(len(result.component_results) > 0)

    def test_static_prompt_source_box_isolation(self) -> None:
        """Verify Source box is rendered outside practice-step-card and not trapped inside prompt-item."""
        entry = self.registry.page_by_id("image-ai-typography")
        self.assertIsNotNone(entry, "image-ai-typography page must exist in registry")
        if entry:
            source_path = self.repo_root / entry.source
            page_src = parse_page_source(source_path)
            parsed_renderer = parse_renderer_source(page_src.raw_source_text, source_path=source_path)
            rendered_md_html = render_markdown_fragment(parsed_renderer.markdown_body, source_path=source_path)

            ctx = PageRendererContext(
                page_id=entry.id,
                page_type=entry.type,
                page_route=entry.route,
                page_section=entry.section or "",
                page_title=entry.title,
                page_description=entry.description,
                page_lang=entry.lang,
                source_path=source_path,
                raw_markdown_source=page_src.raw_source_text,
                parsed_front_matter=page_src.front_matter,
                markdown_body=parsed_renderer.markdown_body,
                rendered_markdown_html=rendered_md_html,
                heading_structure=parsed_renderer.heading_structure,
                source_heading_count=parsed_renderer.source_heading_count,
                active_theme_id="studio-default",
                control_blocks=parsed_renderer.control_blocks,
                component_templates=self.component_templates,
            )
            result = render_page(ctx)
            self.assertEqual(result.renderer_name, "static-prompt")
            # 1. Source element exists in main_html
            self.assertIn('class="prompt-item__source"', result.main_html)
            self.assertIn("Source :", result.main_html)

            # 2. Source is NOT trapped inside <article class="prompt-item">
            import re
            article_match = re.search(r'<article class="prompt-item">([\s\S]*?)</article>', result.main_html)
            self.assertIsNotNone(article_match, "Prompt item article must exist")
            if article_match:
                self.assertNotIn('prompt-item__source', article_match.group(1))

            # 3. Source is placed at the very end of body content (no cards after it)
            source_pos = result.main_html.rfind('class="prompt-item__source"')
            self.assertGreater(source_pos, 0, "Source box must exist in main_html")
            after_source = result.main_html[source_pos:]
            self.assertNotIn('practice-step-card', after_source.split('</div>', 2)[-1],
                "No practice-step-card should appear after the Source box"
            )

            # Adding a control block must not change card separators or attribution.
            reading = "시작 ↓ 끝\n\n---\n\n다음 학습"
            fragment = render_markdown_fragment(reading, source_path=source_path)
            self.assertIn("step-flow-arrow", fragment)
            for source in ("", "수업 자료"):
                with self.subTest(source=source):
                    lesson = replace(
                        ctx, raw_markdown_source=reading, markdown_body=reading,
                        parsed_front_matter={"source": source}, rendered_markdown_html=fragment,
                        control_blocks=(), heading_structure=(), source_heading_count=0,
                    )
                    body = render_page(lesson).main_html
                    self.assertNotIn("step-flow-arrow", body)
                    self.assertIn("시작 ↓ 끝", body)
                    self.assertEqual(body.count('class="prompt-item__source"'), int(bool(source)))
                    if source:
                        self.assertGreater(body.index(source), body.index("다음 학습"))

    def test_render_prompt_builder_page(self) -> None:
        """Verify prompt-builder page renderer execution."""
        entry = self.registry.page_by_id("ai-assistant-language-tutor")
        if entry:
            source_path = self.repo_root / entry.source
            page_src = parse_page_source(source_path)
            parsed_renderer = parse_renderer_source(page_src.raw_source_text, source_path=source_path)
            rendered_md_html = render_markdown_fragment(parsed_renderer.markdown_body, source_path=source_path)

            ctx = PageRendererContext(
                page_id=entry.id,
                page_type=entry.type,
                page_route=entry.route,
                page_section=entry.section or "",
                page_title=entry.title,
                page_description=entry.description,
                page_lang=entry.lang,
                source_path=source_path,
                raw_markdown_source=page_src.raw_source_text,
                parsed_front_matter=page_src.front_matter,
                markdown_body=parsed_renderer.markdown_body,
                rendered_markdown_html=rendered_md_html,
                heading_structure=parsed_renderer.heading_structure,
                source_heading_count=parsed_renderer.source_heading_count,
                active_theme_id="studio-default",
                control_blocks=parsed_renderer.control_blocks,
                component_templates=self.component_templates,
            )
            result = render_page(ctx)
            self.assertEqual(result.renderer_name, "prompt-builder")
            self.assertIn("prompt-builder", result.main_html)

    def test_prompt_builder_source_placed_after_trailing_card(self) -> None:
        """Verify Source box appears at the bottom after trailing note cards on prompt-builder pages."""
        entry = self.registry.page_by_id("image-ai-color-portrait")
        self.assertIsNotNone(entry, "image-ai-color-portrait page must exist in registry")
        if entry:
            source_path = self.repo_root / entry.source
            page_src = parse_page_source(source_path)
            parsed_renderer = parse_renderer_source(page_src.raw_source_text, source_path=source_path)
            rendered_md_html = render_markdown_fragment(parsed_renderer.markdown_body, source_path=source_path)

            ctx = PageRendererContext(
                page_id=entry.id,
                page_type=entry.type,
                page_route=entry.route,
                page_section=entry.section or "",
                page_title=entry.title,
                page_description=entry.description,
                page_lang=entry.lang,
                source_path=source_path,
                raw_markdown_source=page_src.raw_source_text,
                parsed_front_matter=page_src.front_matter,
                markdown_body=parsed_renderer.markdown_body,
                rendered_markdown_html=rendered_md_html,
                heading_structure=parsed_renderer.heading_structure,
                source_heading_count=parsed_renderer.source_heading_count,
                active_theme_id="studio-default",
                control_blocks=parsed_renderer.control_blocks,
                component_templates=self.component_templates,
            )
            result = render_page(ctx)
            self.assertEqual(result.renderer_name, "prompt-builder")
            self.assertEqual(result.main_html.count('class="prompt-item__source"'), 1)

            builder_end = result.main_html.index("</section>", result.main_html.index('<section class="prompt-builder"'))
            note_pos = result.main_html.index("참고 · ‘추상 회화(Abstract Painting)’와 ‘색면 회화(Color Field Painting)’는 어디서 나온 말인가요?")
            source_pos = result.main_html.index('class="prompt-item__source"')
            self.assertLess(builder_end, note_pos)
            self.assertLess(note_pos, source_pos)
            self.assertNotIn("practice-step-card", result.main_html[source_pos:])

    def test_render_practice_timeline_page(self) -> None:
        """Verify practice-timeline page renderer execution."""
        sample_timeline_md = """---
registry_id: practice-test
title: 실습 타임라인
description: 단계별 프롬프트 실습
---

# 실습 개요

실습 가이드 본문 내용입니다.

```timeline-step
id: step-1
title: 1단계 시작하기
description: 첫 번째 단계 설명
result: 첫 번째 결과물
```

```timeline-step
id: step-2
title: 2단계 완성하기
description: 두 번째 단계 설명
result: 두 번째 결과물
```
"""
        source_path = self.repo_root / "pages" / "sections" / "practice-test.md"
        parsed_renderer = parse_renderer_source(sample_timeline_md, source_path=source_path)
        rendered_md_html = render_markdown_fragment(parsed_renderer.markdown_body, source_path=source_path)

        ctx = PageRendererContext(
            page_id="practice-test",
            page_type="practice-timeline",
            page_route="/practice-test/",
            page_section="practice",
            page_title="실습 타임라인",
            page_description="단계별 프롬프트 실습",
            page_lang="ko",
            source_path=source_path,
            raw_markdown_source=sample_timeline_md,
            parsed_front_matter={"registry_id": "practice-test", "title": "실습 타임라인"},
            markdown_body=parsed_renderer.markdown_body,
            rendered_markdown_html=rendered_md_html,
            heading_structure=parsed_renderer.heading_structure,
            source_heading_count=parsed_renderer.source_heading_count,
            active_theme_id="studio-default",
            control_blocks=parsed_renderer.control_blocks,
            component_templates=self.component_templates,
        )
        result = render_page(ctx)
        self.assertEqual(result.renderer_name, "practice-timeline")
        self.assertIn("practice-timeline", result.main_html)
        self.assertIn("1단계 시작하기", result.main_html)


if __name__ == "__main__":
    unittest.main()

