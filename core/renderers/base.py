"""Shared renderer helpers for AI Learning Studio."""

from __future__ import annotations

from functools import lru_cache
from html import escape as escape_html
from pathlib import Path
import re
import struct

from core.errors import BuildError
from core.lesson_references import (
    SOURCE,
    is_allowed_external_download,
    render_external_download_link,
    render_reference,
)


INLINE_LINK_OR_IMAGE_RE = re.compile(r"(!?)\[([^\]]*)\]\(([^)]+)\)")
INLINE_BOLD_RE = re.compile(r"\*\*(.*?)\*\*")
_DEFAULT_REPO_ROOT = Path(__file__).resolve().parent.parent.parent


@lru_cache(maxsize=512)
def _read_image_dimensions_cached(disk_path: Path) -> tuple[int, int] | None:
    if not disk_path.is_file():
        return None
    try:
        data = disk_path.read_bytes()
    except OSError:
        return None

    ext = disk_path.suffix.lower()
    if ext == ".png" and len(data) >= 24 and data[:8] == b"\x89PNG\r\n\x1a\n":
        w, h = struct.unpack(">II", data[16:24])
        return (w, h) if w > 0 and h > 0 else None
    if ext == ".webp" and len(data) >= 30 and data[:4] == b"RIFF" and data[8:12] == b"WEBP":
        chunk = data[12:16]
        if chunk == b"VP8X":
            w = 1 + int.from_bytes(data[24:27], "little")
            h = 1 + int.from_bytes(data[27:30], "little")
            return (w, h) if w > 0 and h > 0 else None
        if chunk == b"VP8L" and data[20] == 0x2F:
            bits = int.from_bytes(data[21:25], "little")
            w = (bits & 0x3FFF) + 1
            h = ((bits >> 14) & 0x3FFF) + 1
            return (w, h) if w > 0 and h > 0 else None
        if chunk == b"VP8 ":
            w, h = struct.unpack("<HH", data[26:30])
            w &= 0x3FFF
            h &= 0x3FFF
            return (w, h) if w > 0 and h > 0 else None
    if ext in {".jpg", ".jpeg"} and len(data) >= 4 and data[:2] == b"\xff\xd8":
        idx = 2
        while idx + 9 < len(data):
            if data[idx] != 0xFF:
                break
            while idx < len(data) and data[idx] == 0xFF:
                idx += 1
            if idx >= len(data):
                break
            marker = data[idx]
            idx += 1
            if marker in {0xD8, 0xD9}:
                continue
            if idx + 2 > len(data):
                break
            length = struct.unpack(">H", data[idx : idx + 2])[0]
            if marker in {0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF}:
                h, w = struct.unpack(">HH", data[idx + 3 : idx + 7])
                return (w, h) if w > 0 and h > 0 else None
            idx += length
    if ext == ".svg":
        head = data.decode("utf-8", errors="ignore")[:2048]
        vb = re.search(r'viewBox=["\']\s*[\d.\-]+\s+[\d.\-]+\s+([\d.]+)\s+([\d.]+)\s*["\']', head)
        if vb:
            w, h = int(round(float(vb.group(1)))), int(round(float(vb.group(2))))
            return (w, h) if w > 0 and h > 0 else None
        mw = re.search(r'\bwidth=["\']([\d.]+)', head)
        mh = re.search(r'\bheight=["\']([\d.]+)', head)
        if mw and mh:
            w, h = int(round(float(mw.group(1)))), int(round(float(mh.group(1))))
            return (w, h) if w > 0 and h > 0 else None
    return None


def get_image_dimensions(image_src: str, *, repo_root: Path | None = None) -> tuple[int, int] | None:
    """Return (width, height) for a site-relative /assets/... image path, or None if unavailable."""
    clean_src = image_src.split("#", 1)[0].split("?", 1)[0].strip()
    if not clean_src.startswith("/assets/"):
        return None
    root = repo_root or _DEFAULT_REPO_ROOT
    disk_path = (root / clean_src.lstrip("/")).resolve()
    return _read_image_dimensions_cached(disk_path)


class _ListItem:
    """Represents a list item that can hold child paragraphs, code blocks, and sub-lists."""

    def __init__(self, main_text: str) -> None:
        self.main_text: str = main_text
        self.child_blocks: list[str] = []
        self.sub_list_type: str | None = None
        self.sub_list_items: list[str] = []

    def flush_sub_list(self) -> None:
        if self.sub_list_items:
            tag = self.sub_list_type or "ul"
            items_html = "".join(f"<li>{it}</li>" for it in self.sub_list_items)
            self.child_blocks.append(f"<{tag}>{items_html}</{tag}>")
            self.sub_list_items.clear()
            self.sub_list_type = None

    def render(self) -> str:
        self.flush_sub_list()
        children_html = "".join(self.child_blocks)
        return f"<li>{self.main_text}{children_html}</li>"


def render_markdown_fragment(markdown_text: str, *, source_path: Path) -> str:
    """Render the limited Markdown subset used by the project."""

    step_cards: list[list[str]] = []
    reference_heading = "<h2>참고 자료 및 출처</h2>"
    is_reference_page = source_path.match(SOURCE)
    current_card_blocks: list[str] = []
    paragraph_lines: list[str] = []
    list_items: list[_ListItem] = []
    current_list_type: str | None = None
    code_lines: list[str] = []
    in_code_block = False
    is_worksheet = False
    in_list_code = False
    code_indent = 0
    image_counter = [0]

    def flush_paragraph() -> None:
        if not paragraph_lines:
            return
        # Only recognize standalone pipe tables with an explicit separator row.
        if (len(paragraph_lines) >= 3
                and all(line.strip().startswith("|") and line.strip().endswith("|") for line in paragraph_lines)
                and re.fullmatch(r"\|(?:\s*-{3,}\s*\|)+", paragraph_lines[1].strip())):
            rows = [[cell.strip() for cell in line.strip()[1:-1].split("|")] for line in paragraph_lines]
            if any(len(row) != len(rows[0]) for row in rows):
                raise BuildError("Render Markdown", "inconsistent table columns", path=source_path)
            headers = "".join(
                f'<th scope="col">{_render_inline_markup(cell, source_path=source_path)}</th>'
                for cell in rows[0]
            )
            body = "".join(
                "<tr>" + "".join(
                    f"<td>{_render_inline_markup(cell, source_path=source_path)}</td>" for cell in row
                ) + "</tr>" for row in rows[2:]
            )
            current_card_blocks.append(
                f'<table class="lesson-table"><thead><tr>{headers}</tr></thead><tbody>{body}</tbody></table>'
            )
            paragraph_lines.clear()
            return
        text = " ".join(line.strip() for line in paragraph_lines if line.strip())
        if (
            text.startswith("[")
            and is_reference_page
            and current_card_blocks[:1] == [reference_heading]
        ):
            reference = render_reference(text)
            if reference:
                current_card_blocks.append(reference)
                paragraph_lines.clear()
                return
        if text:
            current_card_blocks.append(
                f"<p>{_render_inline_markup(text, source_path=source_path, image_counter=image_counter)}</p>"
            )
        paragraph_lines.clear()

    def flush_list() -> None:
        nonlocal current_list_type
        if not list_items:
            return
        tag = current_list_type or "ul"
        items_html = "".join(item.render() for item in list_items)
        current_card_blocks.append(f"<{tag}>{items_html}</{tag}>")
        list_items.clear()
        current_list_type = None

    def flush_step_card() -> None:
        flush_paragraph()
        flush_list()
        step_cards.append(list(current_card_blocks))
        current_card_blocks.clear()

    for raw_line in markdown_text.splitlines():
        stripped = raw_line.strip()
        indent_len = len(raw_line) - len(raw_line.lstrip())

        if in_code_block:
            if stripped.startswith("```"):
                code_html = escape_html("\n".join(code_lines))
                if in_list_code and list_items:
                    list_items[-1].flush_sub_list()
                    list_items[-1].child_blocks.append(f"<pre><code>{code_html}</code></pre>")
                else:
                    marker = ' data-worksheet' if is_worksheet else ''
                    current_card_blocks.append(f"<pre{marker}><code>{code_html}</code></pre>")
                code_lines.clear()
                in_code_block = False
                is_worksheet = False
                in_list_code = False
                code_indent = 0
            else:
                if code_indent > 0 and raw_line.startswith(" " * code_indent):
                    code_lines.append(raw_line[code_indent:])
                else:
                    code_lines.append(raw_line)
            continue

        if stripped.startswith("```"):
            is_worksheet = stripped == "```worksheet"
            flush_paragraph()
            if indent_len >= 2 and list_items:
                list_items[-1].flush_sub_list()
                in_code_block = True
                in_list_code = True
                code_indent = indent_len
            else:
                flush_list()
                in_code_block = True
                in_list_code = False
                code_indent = 0
            continue

        if not stripped:
            flush_paragraph()
            if list_items:
                list_items[-1].flush_sub_list()
            continue

        if stripped.startswith("<!-- RENDERER_CONTROL_BLOCK:"):
            flush_paragraph()
            flush_list()
            current_card_blocks.append(stripped)
            continue

        if stripped in {"---", "***", "___"}:
            flush_step_card()
            continue

        heading_level, heading_text = _parse_heading(stripped)
        if heading_level is not None:
            flush_paragraph()
            flush_list()
            rendered_level = min(heading_level + 1, 6)
            current_card_blocks.append(f"<h{rendered_level}>{escape_html(heading_text)}</h{rendered_level}>")
            continue

        # Check for indented line belonging to active list item
        if indent_len >= 2 and list_items:
            flush_paragraph()
            if stripped.startswith("- "):
                if list_items[-1].sub_list_type and list_items[-1].sub_list_type != "ul":
                    list_items[-1].flush_sub_list()
                list_items[-1].sub_list_type = "ul"
                list_items[-1].sub_list_items.append(_render_inline_markup(stripped[2:].strip(), source_path=source_path))
                continue

            sub_ol_match = re.match(r"^\d+\.\s+(.*)$", stripped)
            if sub_ol_match:
                if list_items[-1].sub_list_type and list_items[-1].sub_list_type != "ol":
                    list_items[-1].flush_sub_list()
                list_items[-1].sub_list_type = "ol"
                list_items[-1].sub_list_items.append(_render_inline_markup(sub_ol_match.group(1).strip(), source_path=source_path))
                continue

            # Indented paragraph within active list item
            list_items[-1].flush_sub_list()
            list_items[-1].child_blocks.append(f"<p>{_render_inline_markup(stripped, source_path=source_path)}</p>")
            continue

        # Root level list items (indent_len < 2)
        if stripped.startswith("- "):
            flush_paragraph()
            if current_list_type and current_list_type != "ul":
                flush_list()
            current_list_type = "ul"
            list_items.append(_ListItem(_render_inline_markup(stripped[2:].strip(), source_path=source_path)))
            continue

        ol_match = re.match(r"^\d+\.\s+(.*)$", stripped)
        if ol_match:
            flush_paragraph()
            if current_list_type and current_list_type != "ol":
                flush_list()
            current_list_type = "ol"
            list_items.append(_ListItem(_render_inline_markup(ol_match.group(1).strip(), source_path=source_path)))
            continue

        flush_list()
        paragraph_lines.append(raw_line)

    if in_code_block:
        raise BuildError("Render Markdown", "missing closing code fence", path=source_path)

    flush_step_card()

    result_blocks: list[str] = []
    for card_blocks in step_cards:
        if not card_blocks:
            continue
        if result_blocks:
            result_blocks.append('<div class="step-flow-arrow" aria-hidden="true">↓</div>')

        is_tips_card = any("활용 꿀팁" in b or "Quick Tips" in b for b in card_blocks)
        card_cls = "practice-step-card practice-step-card--tips" if is_tips_card else "practice-step-card"
        anchor = ' id="references"' if is_reference_page and card_blocks[0] == reference_heading else ""
        result_blocks.append(f'<div class="{card_cls}"{anchor}>')
        result_blocks.extend(card_blocks)
        result_blocks.append('</div>')

    return "\n".join(result_blocks)


def build_page_intro_html(*, page_title: str, page_description: str) -> str:
    """Build the shared page intro fragment."""

    description_html = f'    <p class="page-description">{escape_html(page_description)}</p>\n'
    return (
        "    <header class=\"page-intro\">\n"
        f"      <h1>{escape_html(page_title)}</h1>\n"
        f"{description_html}"
        "    </header>"
    )


def indent_preserving_pre(html_text: str, prefix: str = "    ") -> str:
    """Indent HTML text while preserving raw content inside <pre>...</pre> and preview <code>...</code> tags."""
    lines = html_text.splitlines()
    indented_lines: list[str] = []
    in_pre = False

    for line in lines:
        if in_pre:
            indented_lines.append(line)
            if "</pre>" in line or "</code>" in line or "</template>" in line:
                in_pre = False
            continue

        if "<pre" in line or '<code class="prompt-item__preview-code"' in line or "<template" in line:
            in_pre = True
            indented_lines.append(prefix + line if line.strip() else line)
            if "</pre>" in line or "</code>" in line or "</template>" in line:
                in_pre = False
            continue

        indented_lines.append(prefix + line if line.strip() else line)

    return "\n".join(indented_lines)


def build_main_html(
    *,
    page_type: str,
    intro_html: str,
    body_html: str,
    section_html: str | None = None,
) -> str:
    """Build the renderer-owned main region."""

    parts = [
        '<main class="site-main" id="main-content">',
        f'  <article class="page-content page-content--{page_type}">',
        indent_preserving_pre(intro_html, "    "),
        "",
        indent_preserving_pre(body_html, "    "),
    ]
    if section_html:
        parts.extend(["", indent_preserving_pre(section_html, "    ")])
    parts.extend([
        "  </article>",
        "</main>",
    ])
    return "\n".join(parts)


def _parse_heading(text: str) -> tuple[int | None, str]:
    if not text.startswith("#"):
        return None, text
    if text.startswith("###### "):
        return 6, text[7:].strip()
    if text.startswith("##### "):
        return 5, text[6:].strip()
    if text.startswith("#### "):
        return 4, text[5:].strip()
    if text.startswith("### "):
        return 3, text[4:].strip()
    if text.startswith("## "):
        return 2, text[3:].strip()
    if text.startswith("# "):
        return 1, text[2:].strip()
    return None, text


def _render_bold_and_escape(text: str) -> str:
    """Render inline bold tags (**text** -> <strong>text</strong>) and escape raw HTML."""
    rendered_parts: list[str] = []
    last_index = 0

    for match in INLINE_BOLD_RE.finditer(text):
        rendered_parts.append(escape_html(text[last_index:match.start()]))
        bold_content = escape_html(match.group(1))
        rendered_parts.append(f"<strong>{bold_content}</strong>")
        last_index = match.end()

    rendered_parts.append(escape_html(text[last_index:]))
    return "".join(rendered_parts)


def _render_inline_markup(
    text: str,
    *,
    source_path: Path,
    image_counter: list[int] | None = None,
) -> str:
    """Render the small inline subset (links, bold, images) used by the project."""

    rendered_parts: list[str] = []
    last_index = 0

    for match in INLINE_LINK_OR_IMAGE_RE.finditer(text):
        rendered_parts.append(_render_bold_and_escape(text[last_index:match.start()]))
        is_image = bool(match.group(1))
        label = _render_bold_and_escape(match.group(2))
        href = match.group(3).strip()
        if not _is_safe_internal_href(href):
            if not is_image and is_allowed_external_download(source_path, href):
                rendered_parts.append(render_external_download_link(href, label))
                last_index = match.end()
                continue
            raise BuildError("Render Markdown", "only internal links/images are allowed in markdown content", path=source_path)

        if is_image:
            dims = get_image_dimensions(href)
            dim_attrs = f' width="{dims[0]}" height="{dims[1]}"' if dims else ""
            img_index = image_counter[0] if image_counter is not None else 0
            loading_attr = ' loading="lazy"' if img_index >= 1 else ""
            if image_counter is not None:
                image_counter[0] += 1
            extra_attrs = f'{dim_attrs}{loading_attr} decoding="async"'
            if "#lightbox" in label:
                clean_label = label.replace("#lightbox", "").strip()
                filename = href.split('/')[-1].split('#')[0].split('?')[0]
                if not filename:
                    filename = 'download'
                svg_icon = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"></path><polyline points="7 10 12 15 17 10"></polyline><line x1="12" y1="15" x2="12" y2="3"></line></svg>'

                wrapper_html = (
                    f'<div class="image-wrapper lightbox-enabled">'
                    f'<img src="{escape_html(href, quote=True)}" alt="{clean_label}"{extra_attrs}>'
                    f'<a class="image-hover-download" href="{escape_html(href, quote=True)}" download="{escape_html(filename, quote=True)}" title="다운로드" aria-label="다운로드">{svg_icon}</a>'
                    f'</div>'
                )
                rendered_parts.append(wrapper_html)
            else:
                rendered_parts.append(f'<img src="{escape_html(href, quote=True)}" alt="{label}"{extra_attrs}>')
        else:
            rendered_parts.append(f'<a href="{escape_html(href, quote=True)}">{label}</a>')

        last_index = match.end()

    rendered_parts.append(_render_bold_and_escape(text[last_index:]))
    return "".join(rendered_parts)


def _is_safe_internal_href(href: str) -> bool:
    if href.startswith(("/", "./", "../", "#", "mailto:")):
        return not href.startswith("//")
    return False
