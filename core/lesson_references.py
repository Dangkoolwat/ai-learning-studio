"""Exact external citations allowed in the first-principles bibliography."""

from html import escape
import re

PAGE_ID = "thinking-with-ai"
SOURCE = "pages/sections/thinking-with-ai.md"
URLS = (
    "https://www.threads.com/@qjc.ai/post/DhE7asPmcyF",
    "https://classics.mit.edu/Aristotle/metaphysics.5.v.html",
    "https://fs.blog/first-principles/",
    "https://jamesclear.com/first-principles",
    "https://www.wired.com/2012/10/ff-elon-musk-qa/",
    "https://www.ihi.org/library/tools/5-whys-finding-root-cause",
    "https://quoteinvestigator.com/2019/03/23/drill/",
    "https://magazine.caltech.edu/post/feynman-at-100",
)
REFERENCE = re.compile(r"\[([1-8])\] ([^\[!]+)\[([^\]]+)\]\((https://[^)]+)\)(.*)")


def _opening_tag(url: str) -> str:
    return f'<a class="reference-link" href="{url}" target="_blank" rel="noopener noreferrer">'


def render_reference(text: str) -> str | None:
    match = REFERENCE.fullmatch(text)
    if not match:
        return None
    number, author, title, url, detail = match.groups()
    if url != URLS[int(number) - 1]:
        return None
    return (
        f'<p class="lesson-reference"><span class="reference-number">[{number}]</span>'
        f'<span>{escape(author)}{_opening_tag(url)}{escape(title)}'
        '<span aria-hidden="true"> ↗</span><span class="sr-only"> (새 탭에서 열림)</span>'
        f'</a>{escape(detail)}</span></p>'
    )


def without_reference_tags(html: str) -> str:
    """Exclude only the exact generated start tags from external URL checks."""
    if 'class="reference-link"' in html:
        for url in URLS:
            html = html.replace(_opening_tag(url), "")
    return html
