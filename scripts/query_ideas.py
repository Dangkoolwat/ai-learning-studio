#!/usr/bin/env python3
"""AI Learning Studio 아이디어·기획 문서 통합 탐색·추출 및 색인 생성 CLI.

외부 패키지나 AI API 없이 Python 표준 라이브러리만으로 docs/ 내 아이디어·로드맵·백로그
문서를 파싱해 검색, 미착수 필터링, 외부 AI 전달용 경량 표 추출, docs/ideas-index.md
자동 생성을 수행합니다.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from datetime import datetime
import json
from pathlib import Path
import re
import sys

ROOT_DIR = Path(__file__).resolve().parent.parent
DOCS_DIR = ROOT_DIR / "docs"
NAVIGATION_PATH = ROOT_DIR / "data" / "navigation.json"
INDEX_OUTPUT_PATH = DOCS_DIR / "ideas-index.md"

EXCLUDED_DOCS = {
    "ROUTER.md",
    "ideas-index.md",
    "thinking-with-ai-catalog-review-prompt.md",
    "prompt-snippets-visual-checklist.md",
}

IDEA_PATTERNS = (
    "*-ideas.md",
    "*-roadmap.md",
    "*-techniques.md",
    "*-notes.md",
    "plans/*checklist*.md",
)

SKIP_SECTION_KEYWORDS = (
    "착수 전 체크리스트",
    "작업 규칙",
    "공통 작성 및 품질 원칙",
    "조사 체크리스트",
    "정리 원칙",
    "선정 기준",
    "범위 및 중복 제외 기준",
    "배경",
    "기존 현황",
    "문서 읽는 법",
    "다음 기여자를 위한 규칙",
    "의사결정과 착수 전 체크리스트",
    "미확인 사항",
    "다음 단계",
    "작업 범위",
    "이 문서의 역할",
    "요청과 배경",
    "기존 콘텐츠 지형",
    "이름과 자리",
    "연령 축",
    "추천 우선순위",
    "종합 추천 착수 순서",
    "다른 섹션과의 경계",
    "사이트 내 배치 그릇",
    "여러 AI 친구와 아이디어를",
    "개별 편 5단",
    "같은 현상, 서로 다른",
    "6가지 직업 유형",
    "기획 의도와 핵심 질문",
)

TABLE_ID_RE = re.compile(r"^\|\s*((?:T|PRO-)\d{2,3})\s*\|(.+)\|\s*$")
ROADMAP_ROW_RE = re.compile(r"^\|\s*(\d{1,2})\s*\|\s*([^|]+)\|\s*([^|]+)\|\s*([^|]+)\|(.+)\|\s*$")
NUMBERED_BOLD_RE = re.compile(r"^\d+\.\s+\*\*(.+?)\*\*(.*)$")
CHECKBOX_RE = re.compile(r"^\s*-\s*\[([ xX])\]\s+(.+?)\s*$")
HEADING_RE = re.compile(r"^(#{1,4})\s+(.+?)\s*$")
LINK_PAGE_RE = re.compile(r"(?:\.\./pages/sections/|/)([a-z0-9-]+/[a-z0-9-]+)(?:\.md|/)")


@dataclass
class IdeaItem:
    doc_rel: str
    category: str
    line: int
    item_id: str
    title: str
    detail: str
    status: str  # "open" | "done" | "absorbed"
    kind: str    # "table" | "checkbox" | "heading"


@dataclass
class DocSummary:
    rel_path: str
    category: str
    title: str
    created_at: str
    doc_status: str
    line_count: int
    items: list[IdeaItem]


def classify_doc(rel_path: str) -> str:
    name = rel_path.lower()
    if "thinking-with-ai" in name or "profession" in name or "mental-models" in name:
        return "사고법·차기 코스"
    if "learning-with-ai" in name:
        return "신규 섹션 (공부하기)"
    if "writing" in name or "han-kang" in name:
        return "글쓰기 거장"
    return "한 스푼·인물·고전 백로그"


def discover_idea_docs() -> list[Path]:
    found: set[Path] = set()
    for pattern in IDEA_PATTERNS:
        for path in DOCS_DIR.glob(pattern):
            if path.is_file() and path.name not in EXCLUDED_DOCS:
                found.add(path)
    return sorted(found, key=lambda p: p.relative_to(DOCS_DIR).as_posix())


def load_published_routes() -> set[str]:
    if not NAVIGATION_PATH.exists():
        return set()
    data = json.loads(NAVIGATION_PATH.read_text(encoding="utf-8"))
    routes: set[str] = set()
    for section in data.get("sections", []):
        for item in section.get("items", []):
            route = item.get("route", "").strip("/")
            if route:
                routes.add(route)
    return routes


def clean_markdown(text: str) -> str:
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = text.replace("**", "").replace("`", "")
    text = re.sub(r"\s+", " ", text).strip()
    return text


def is_skip_section(section_title: str) -> bool:
    cleaned = clean_markdown(section_title)
    return any(keyword in cleaned for keyword in SKIP_SECTION_KEYWORDS)


def detect_done_from_text(text: str, published_routes: set[str]) -> bool:
    if any(token in text for token in ("반영 완료", "등록 완료", "(완료)", "작성 완료")):
        return True
    for match in LINK_PAGE_RE.finditer(text):
        if match.group(1) in published_routes:
            return True
    return False


def parse_doc(path: Path, published_routes: set[str]) -> DocSummary:
    rel_path = path.relative_to(DOCS_DIR).as_posix()
    category = classify_doc(rel_path)
    raw_lines = path.read_text(encoding="utf-8").splitlines()

    doc_title = path.stem
    created_at = "-"
    doc_status = "-"
    items: list[IdeaItem] = []

    current_h2 = ""
    current_h3 = ""
    in_code_block = False

    # Pass 1: metadata + structured extraction
    id_table_items: list[IdeaItem] = []
    roadmap_items: list[IdeaItem] = []
    checkbox_items: list[IdeaItem] = []
    heading_items: list[IdeaItem] = []
    numbered_items: list[IdeaItem] = []
    h3_with_h4_children: set[str] = set()
    active_heading_item: IdeaItem | None = None

    for lineno, line in enumerate(raw_lines, start=1):
        stripped = line.strip()
        if stripped.startswith("```"):
            in_code_block = not in_code_block
            continue
        if in_code_block:
            continue

        h_match = HEADING_RE.match(stripped)
        if h_match:
            level = len(h_match.group(1))
            heading_text = clean_markdown(h_match.group(2))
            active_heading_item = None
            if level == 1 and doc_title == path.stem:
                doc_title = heading_text
            elif level == 2:
                current_h2 = heading_text
                current_h3 = ""
            elif level == 3:
                current_h3 = heading_text
                if not is_skip_section(current_h2) and not is_skip_section(heading_text):
                    if any(
                        marker in heading_text
                        for marker in ("후보", "추천도", "·", "9단", "평론가", "그레이엄", "이순신", "파인만", "노먼", "베이조스")
                    ) or re.match(r"^\d+\.\s+", heading_text):
                        status = "done" if detect_done_from_text(stripped, published_routes) else "open"
                        item = IdeaItem(
                            doc_rel=rel_path,
                            category=category,
                            line=lineno,
                            item_id="-",
                            title=heading_text,
                            detail=current_h2,
                            status=status,
                            kind="heading",
                        )
                        heading_items.append(item)
                        active_heading_item = item
            elif level == 4:
                if not is_skip_section(current_h2) and not is_skip_section(current_h3):
                    if "《" in heading_text or "추천도" in heading_text or "후보" in heading_text:
                        h3_with_h4_children.add(current_h3)
                        status = "done" if detect_done_from_text(stripped, published_routes) else "open"
                        item = IdeaItem(
                            doc_rel=rel_path,
                            category=category,
                            line=lineno,
                            item_id="-",
                            title=heading_text,
                            detail=f"{current_h2} / {current_h3}" if current_h3 else current_h2,
                            status=status,
                            kind="heading",
                        )
                        heading_items.append(item)
                        active_heading_item = item
            continue

        if created_at == "-" and ("작성일:" in stripped or "기준일" in stripped):
            m_date = re.search(r"(\d{4}-\d{2}-\d{2})", stripped)
            if m_date:
                created_at = m_date.group(1)

        if doc_status == "-" and stripped.startswith("상태:"):
            doc_status = clean_markdown(stripped.split(":", 1)[1])[:72]
        elif doc_status == "-" and "현재 반영 현황" in stripped:
            doc_status = clean_markdown(stripped.split(":", 1)[1])[:72]

        # Propagate explicit completion marker in heading body (e.g. "- **반영 완료**: ...")
        if active_heading_item is not None and active_heading_item.status == "open":
            if stripped.startswith("- **반영 완료**") or detect_done_from_text(stripped, published_routes):
                active_heading_item.status = "done"

        # 1) Master ID tables (T001, PRO-01)
        t_match = TABLE_ID_RE.match(stripped)
        if t_match:
            item_id = t_match.group(1)
            cols = [clean_markdown(c) for c in t_match.group(2).split("|")]
            if item_id.startswith("T") and len(cols) >= 6:
                title = cols[0]
                question = cols[1]
                state_col = cols[5]
                status = "absorbed" if "흡수" in state_col else ("done" if "완료" in state_col else "open")
                detail = f"{question} [{cols[2]} / {state_col}]"
            elif item_id.startswith("PRO-") and len(cols) >= 5:
                title = f"{cols[1]} ({cols[0]})"
                vocab = cols[2]
                question = cols[3]
                state_col = cols[-1]
                status = "done" if "완료" in state_col else "open"
                detail = f"{question} [어휘: {vocab}]"
            else:
                title = cols[0] if cols else item_id
                detail = " · ".join(cols[1:3])
                status = "open"
            id_table_items.append(
                IdeaItem(
                    doc_rel=rel_path,
                    category=category,
                    line=lineno,
                    item_id=item_id,
                    title=title,
                    detail=detail,
                    status=status,
                    kind="table",
                )
            )
            continue

        # 2) Numbered roadmap tables (e.g. writing-masters-roadmap.md)
        r_match = ROADMAP_ROW_RE.match(stripped)
        if r_match and not is_skip_section(current_h2):
            state_raw = clean_markdown(r_match.group(2))
            person = clean_markdown(r_match.group(3)).replace("<br>", " ")
            topic = clean_markdown(r_match.group(4))
            rest = [clean_markdown(c) for c in r_match.group(5).split("|")]
            status = "done" if detect_done_from_text(stripped, published_routes) or "완료" in state_raw else "open"
            area = rest[-1] if rest else ""
            roadmap_items.append(
                IdeaItem(
                    doc_rel=rel_path,
                    category=category,
                    line=lineno,
                    item_id="-",
                    title=f"{person} · {topic}"[:85],
                    detail=f"{area} [{state_raw}]".strip(),
                    status=status,
                    kind="table",
                )
            )
            continue

        # 3) Candidate checkboxes outside process/admin sections
        c_match = CHECKBOX_RE.match(line)
        if c_match and not is_skip_section(current_h2) and not is_skip_section(current_h3):
            checked = c_match.group(1).lower() == "x"
            raw_body = c_match.group(2)
            cleaned = clean_markdown(raw_body)
            if ":" in cleaned:
                title_part, detail_part = cleaned.split(":", 1)
            elif "·" in cleaned:
                title_part, detail_part = cleaned.split("·", 1)
            else:
                title_part, detail_part = cleaned, current_h3 or current_h2
            status = "done" if (checked or detect_done_from_text(raw_body, published_routes)) else "open"
            checkbox_items.append(
                IdeaItem(
                    doc_rel=rel_path,
                    category=category,
                    line=lineno,
                    item_id="-",
                    title=title_part.strip()[:80],
                    detail=detail_part.strip()[:120],
                    status=status,
                    kind="checkbox",
                )
            )
            continue

        # 4) Top-level numbered bold candidates inside candidate sections (e.g. baduk-thinking-ideas.md §3)
        nb_match = NUMBERED_BOLD_RE.match(line)
        if nb_match and "후보" in current_h2 and not is_skip_section(current_h2):
            title_part = clean_markdown(nb_match.group(1))
            rest_part = clean_markdown(nb_match.group(2)).lstrip("·:").strip()
            status = "done" if detect_done_from_text(stripped, published_routes) else "open"
            numbered_items.append(
                IdeaItem(
                    doc_rel=rel_path,
                    category=category,
                    line=lineno,
                    item_id="-",
                    title=title_part[:80],
                    detail=f"{current_h2} ({rest_part})" if rest_part else current_h2,
                    status=status,
                    kind="heading",
                )
            )

    # Filter out H3 group headers that merely wrap H4 candidates
    if h3_with_h4_children:
        heading_items = [i for i in heading_items if i.title not in h3_with_h4_children]

    # Mark heading items done if doc header explicitly notes their name as "반영 완료"
    if "반영 완료" in doc_status:
        for item in heading_items:
            if item.status == "open":
                first_token = item.title.split()[0]
                if len(first_token) >= 2 and first_token in doc_status:
                    item.status = "done"

    # Prefer authoritative structure per doc so we do not double-count
    if id_table_items:
        items = id_table_items
    elif roadmap_items:
        items = roadmap_items
    elif checkbox_items:
        items = checkbox_items
    else:
        items = heading_items + numbered_items

    # Special fallback for single-figure note docs (e.g. han-kang-writing-notes.md)
    if not items:
        status = "done" if detect_done_from_text(doc_status, published_routes) else "open"
        items.append(
            IdeaItem(
                doc_rel=rel_path,
                category=category,
                line=1,
                item_id="-",
                title=doc_title,
                detail=doc_status,
                status=status,
                kind="heading",
            )
        )

    return DocSummary(
        rel_path=rel_path,
        category=category,
        title=doc_title,
        created_at=created_at,
        doc_status=doc_status,
        line_count=len(raw_lines),
        items=items,
    )


def search_fulltext(docs: list[DocSummary], terms: list[str]) -> list[tuple[str, int, str]]:
    hits: list[tuple[str, int, str]] = []
    lowered = [t.lower() for t in terms]
    for doc in docs:
        path = DOCS_DIR / doc.rel_path
        for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
            low = line.lower()
            if all(term in low for term in lowered):
                hits.append((doc.rel_path, lineno, clean_markdown(line)[:140]))
    return hits


def format_status_badge(status: str) -> str:
    return {"open": "미착수", "done": "완료", "absorbed": "흡수"}.get(status, status)


def build_index_markdown(docs: list[DocSummary]) -> str:
    today = datetime.now().strftime("%Y-%m-%d")
    total_lines = sum(d.line_count for d in docs)
    all_items = [item for d in docs for item in d.items]
    open_count = sum(1 for i in all_items if i.status == "open")
    absorbed_count = sum(1 for i in all_items if i.status == "absorbed")
    done_count = sum(1 for i in all_items if i.status == "done")

    out: list[str] = [
        "# AI Learning Studio · 아이디어 문서 통합 색인",
        "",
        f"갱신일: {today}  ",
        f"대상 문서: {len(docs)}개 ({total_lines:,}줄) · 추출 글감: 총 {len(all_items)}건 (미착수 {open_count} · 흡수 {absorbed_count} · 완료 {done_count})",
        "",
        "> 이 파일은 `python3 scripts/query_ideas.py --write-index`로 자동 생성한 통합 색인입니다.  ",
        "> 개별 아이디어는 각 원본 문서를 수정한 뒤 위 명령으로 색인을 다시 생성하세요.",
        "",
        "## 빠른 검색·추출 명령어 (토큰 비용 0원)",
        "",
        "```bash",
        "# 전체 14개 아이디어 문서 현황 요약",
        "python3 scripts/query_ideas.py",
        "",
        "# 키워드 통합 검색 (구조화 항목 + 본문 줄번호)",
        'python3 scripts/query_ideas.py --query "협상"',
        "",
        "# 미착수 글감만 목록으로 추출",
        "python3 scripts/query_ideas.py --only-open --list",
        "",
        "# 외부 AI(모드 A Pass 2 등)에 붙여 넣을 경량 통합 대조표 출력",
        "python3 scripts/query_ideas.py --export-brief",
        "",
        "# 이 통합 색인 문서(docs/ideas-index.md) 최신화",
        "python3 scripts/query_ideas.py --write-index",
        "```",
        "",
        "## 1. 아이디어 문서 전체 지도",
        "",
        "| 분류 | 문서 | 기준일 | 줄 수 | 추출 항목 (미착수/흡수/완료) | 요약 상태 |",
        "| :--- | :--- | :--- | ---: | :--- | :--- |",
    ]

    for doc in docs:
        d_open = sum(1 for i in doc.items if i.status == "open")
        d_abs = sum(1 for i in doc.items if i.status == "absorbed")
        d_done = sum(1 for i in doc.items if i.status == "done")
        stat_text = f"{len(doc.items)} ({d_open}/{d_abs}/{d_done})"
        safe_status = doc.doc_status.replace("|", "/")
        out.append(
            f"| {doc.category} | [{doc.title}]({doc.rel_path}) | {doc.created_at} | {doc.line_count} | {stat_text} | {safe_status} |"
        )

    out.extend([
        "",
        "## 2. 문서별 핵심 미착수 글감 한눈에 보기",
        "",
        "완료(`- [x]`, 반영 완료) 항목은 접고, 아직 만들지 않은 미착수(`open`) 글감만 문서별로 모았습니다.",
        "",
    ])

    for doc in docs:
        open_items = [i for i in doc.items if i.status == "open"]
        out.append(f"### [{doc.title}]({doc.rel_path}) · 미착수 {len(open_items)}건")
        out.append("")
        if not open_items:
            out.append("- 미착수 추출 항목 없음 (모든 추출 항목 완료 또는 흡수 상태)")
            out.append("")
            continue
        out.append("| ID | 글감 제목 | 핵심 내용·메모 | 위치 |")
        out.append("| :--- | :--- | :--- | :--- |")
        for item in open_items:
            t_safe = item.title.replace("|", "/")
            d_safe = item.detail.replace("|", "/")
            out.append(f"| {item.item_id} | {t_safe} | {d_safe} | [L{item.line}]({doc.rel_path}#L{item.line}) |")
        out.append("")

    return "\n".join(out).rstrip() + "\n"


def print_summary(docs: list[DocSummary]) -> None:
    total_lines = sum(d.line_count for d in docs)
    all_items = [i for d in docs for i in d.items]
    open_n = sum(1 for i in all_items if i.status == "open")
    abs_n = sum(1 for i in all_items if i.status == "absorbed")
    done_n = sum(1 for i in all_items if i.status == "done")

    print(f"=== AI Learning Studio 아이디어 문서 요약 ({len(docs)}개, {total_lines:,}줄) ===")
    print(f"추출 글감: 총 {len(all_items)}건 (미착수 {open_n} / 흡수 {abs_n} / 완료 {done_n})\n")
    for doc in docs:
        d_open = sum(1 for i in doc.items if i.status == "open")
        d_abs = sum(1 for i in doc.items if i.status == "absorbed")
        d_done = sum(1 for i in doc.items if i.status == "done")
        print(
            f"- [{doc.category}] docs/{doc.rel_path} ({doc.line_count}줄) "
            f": 총 {len(doc.items)}건 (미착수 {d_open}, 흡수 {d_abs}, 완료 {d_done})"
        )


def print_brief_table(items: list[IdeaItem]) -> None:
    print("| 문서 | ID | 상태 | 글감 | 핵심 메모 |")
    print("| :--- | :--- | :--- | :--- | :--- |")
    for item in items:
        doc_short = Path(item.doc_rel).stem
        t_safe = item.title.replace("|", "/")
        d_safe = item.detail.replace("|", "/")[:90]
        print(f"| {doc_short} | {item.item_id} | {format_status_badge(item.status)} | {t_safe} | {d_safe} |")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="docs/ 내 아이디어·기획 문서를 통합 검색·추출하고 docs/ideas-index.md를 생성합니다."
    )
    parser.add_argument("--query", "-q", nargs="+", help="통합 검색 키워드 (여러 단어는 AND 조건)")
    parser.add_argument("--doc", help="특정 문서 경로 일부로 필터링 (예: profession, eastern)")
    parser.add_argument("--kind", choices=("table", "checkbox", "heading"), help="추출 형식 필터")
    parser.add_argument("--only-open", action="store_true", help="미착수 항목만 표시")
    parser.add_argument("--list", action="store_true", help="추출된 개별 글감 목록 출력")
    parser.add_argument("--fulltext", action="store_true", help="--query 사용 시 본문 전체 줄 검색 결과도 함께 출력")
    parser.add_argument("--export-brief", action="store_true", help="외부 AI 전달용 경량 마크다운 표 출력")
    parser.add_argument("--write-index", action="store_true", help="docs/ideas-index.md 통합 색인 파일 생성·갱신")
    args = parser.parse_args()

    doc_paths = discover_idea_docs()
    if not doc_paths:
        print("오류: docs/에서 아이디어 문서를 찾지 못했습니다.", file=sys.stderr)
        return 1

    published_routes = load_published_routes()
    docs = [parse_doc(path, published_routes) for path in doc_paths]

    if args.doc:
        needle = args.doc.lower()
        docs = [d for d in docs if needle in d.rel_path.lower() or needle in d.title.lower()]
        if not docs:
            print(f"일치하는 문서가 없습니다: {args.doc}")
            return 0

    if args.write_index:
        content = build_index_markdown(docs)
        INDEX_OUTPUT_PATH.write_text(content, encoding="utf-8")
        print(f"생성 완료: {INDEX_OUTPUT_PATH.relative_to(ROOT_DIR)} ({len(content.splitlines())}줄)")
        return 0

    items = [item for d in docs for item in d.items]
    if args.only_open:
        items = [i for i in items if i.status == "open"]
    if args.kind:
        items = [i for i in items if i.kind == args.kind]
    if args.query:
        terms = [t.lower() for t in args.query]
        items = [
            i
            for i in items
            if all(
                term in f"{i.doc_rel} {i.item_id} {i.title} {i.detail}".lower()
                for term in terms
            )
        ]

    if args.export_brief:
        print_brief_table(items)
        return 0

    if args.query or args.list or args.only_open or args.kind or args.doc:
        print(f"=== 추출 결과: {len(items)}건 ===")
        for item in items:
            id_part = f"{item.item_id} " if item.item_id != "-" else ""
            print(
                f"- docs/{item.doc_rel}:{item.line} [{format_status_badge(item.status)}] "
                f"{id_part}{item.title} :: {item.detail}"
            )
        if args.query and (args.fulltext or not items):
            ft_hits = search_fulltext(docs, args.query)
            print(f"\n=== 본문 전체 줄 검색: {len(ft_hits)}건 (최대 30건 표시) ===")
            for rel, lineno, snippet in ft_hits[:30]:
                print(f"- docs/{rel}:{lineno} :: {snippet}")
        return 0

    print_summary(docs)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
