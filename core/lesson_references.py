"""Exact external citations allowed in the first-principles bibliography."""

from html import escape
from pathlib import Path
import re

PAGE_ID = "thinking-with-ai-references"
SOURCE = "pages/sections/thinking-with-ai/references.md"
ALLOWED_EXTERNAL_DOWNLOADS: tuple[tuple[str, str, str], ...] = (
    (
        "ai-assistant-bluehouse-report-coach",
        "pages/sections/ai-assistant/bluehouse-report-coach.md",
        "https://www.maip.kr/bbs/board.php?bo_table=b51&wr_id=1452",
    ),
    (
        "prompt-snippets-bluehouse-report-4types",
        "pages/sections/prompt-snippets/bluehouse-report-4types.md",
        "https://www.maip.kr/bbs/board.php?bo_table=b51&wr_id=1452",
    ),
)
URLS = (
    "https://classics.mit.edu/Aristotle/metaphysics.5.v.html",
    "https://fs.blog/first-principles/",
    "https://jamesclear.com/first-principles",
    "https://fs.blog/second-order-thinking/",
    "https://www.wired.com/2012/10/ff-elon-musk-qa/",
    "https://www.ihi.org/library/tools/5-whys-finding-root-cause",
    "https://quoteinvestigator.com/2019/03/23/drill/",
    "https://www.snopes.com/fact-check/grandmas-cooking-secret/",
    "https://magazine.caltech.edu/post/feynman-at-100",
    "https://arxiv.org/abs/2310.13548",
    "https://www.cdc.gov/physical-activity-basics/adding-adults/what-counts.html",
)
REFERENCE = re.compile(r"\[([1-9]|[1-9]\d+)\] ([^\[!]+)\[([^\]]+)\]\((https://[^)]+)\)(.*)")


def _opening_tag(url: str) -> str:
    return f'<a class="reference-link" href="{url}" target="_blank" rel="noopener noreferrer">'


def render_reference(text: str) -> str | None:
    match = REFERENCE.fullmatch(text)
    if not match:
        return None
    number, author, title, url, detail = match.groups()
    index = int(number) - 1
    if index < 0 or index >= len(URLS) or url != URLS[index]:
        return None
    return (
        f'<p class="lesson-reference"><span class="reference-number">[{number}]</span>'
        f'<span>{escape(author)}{_opening_tag(url)}{escape(title)}'
        '<span aria-hidden="true"> ↗</span><span class="sr-only"> (새 탭에서 열림)</span>'
        f'</a>{escape(detail)}</span></p>'
    )


def _external_download_opening_tag(url: str) -> str:
    return (
        f'<a class="reference-link" href="{escape(url, quote=True)}" '
        'target="_blank" rel="noopener noreferrer">'
    )


def is_external_link_allowed_page(page_id: str) -> bool:
    return page_id == PAGE_ID or any(pid == page_id for pid, _, _ in ALLOWED_EXTERNAL_DOWNLOADS)


def is_allowed_external_download(source_path: Path, href: str) -> bool:
    return any(
        source_path.match(src) and href == url
        for _, src, url in ALLOWED_EXTERNAL_DOWNLOADS
    )


def render_external_download_link(href: str, label_html: str) -> str:
    return (
        f'{_external_download_opening_tag(href)}{label_html}'
        '<span aria-hidden="true"> ↗</span><span class="sr-only"> (새 창에서 열림)</span></a>'
    )


def without_reference_tags(html: str) -> str:
    """Exclude only the exact generated start tags from external URL checks."""
    if 'class="reference-link"' in html:
        for url in URLS:
            html = html.replace(_opening_tag(url), "")
        for _, _, url in ALLOWED_EXTERNAL_DOWNLOADS:
            html = html.replace(_external_download_opening_tag(url), "")
    return html
