# 2026-12-21 작업 로그 · AI와 함께 생각하기 2차 업데이트

## 작업 요약
- 승인된 범위(작업 1~3)에 따라 `thinking-with-ai` 메뉴와 하위 22개 학습 페이지의 출처를 Farnam Street 및 1차 문헌 기준으로 통일하고, 도입부 로드맵·핵심 기법 가독성·기존 `prompt-snippets` 연계를 보강함.

## 변경 내역
1. **출처 및 참고 문헌 일괄 정리 (안 A)**
   - `pages/sections/thinking-with-ai.md`: 기획 배경에서 Threads 시작 서술 및 `원자료의 17개 주제` 제거, Farnam Street 및 1차 문헌 중심으로 재서술. 참고 문헌 `[1]`(Threads) 제거 후 `[1]`~`[11]` 재정렬.
   - `core/lesson_references.py`, `tests/test_page_renderers.py`: Threads URL 제거에 맞춰 허용 URL 목록(11건) 및 단위 테스트 인덱스 동기화.
   - `pages/sections/thinking-with-ai/first-principles.md` 및 하위 22개 `first-principles-*.md`: `source:`를 `Farnam Street, First Principles Thinking 및 관련 문헌을 참고해 AI Learning Studio가 교육용으로 재구성.`으로 일괄 통일. 본문 내 `Threads`/`원자료` 표현 제거(`first-principles.md`, `first-principles-foundations.md`, `first-principles-constraints.md`).
2. **도입부 로드맵 및 핵심 기법 가독성 보강**
   - `first-principles.md`: 모방(유추) vs 제1원리 사고 비교표 및 5부 22개 한눈에 보는 흐름표 추가.
   - `first-principles-foundations.md` (02): 아리스토텔레스 정의 및 `생각·믿음 vs 제1원리` 상하 구조 도식 추가.
   - `first-principles-decompose.md` (06): 통째로 보기 vs 요소 분해 비교표 도입부 배치.
   - `first-principles-five-whys.md` (07): 1줄 5 Whys 예시 흐름(지각 -> 열쇠 바구니) 도입부 추가.
   - `first-principles-constraints.md` (08): 할머니의 햄 일화 `과거의 조건 vs 지금의 조건` 비교표 추가.
   - `first-principles-minimum.md` (09): `기존 방식 vs 최소치` 비교표(보고서 10쪽 vs 핵심 수치 3개) 추가.
   - `first-principles-rebuild.md` (10): `사실 + 필수 조건 -> 새 해법` 재조립 흐름 도입부 추가.
   - `first-principles-explain.md` (11): 파인만 기법(어려운 말 vs 쉬운 말) 비교표 및 개념 도입부 추가.
   - `first-principles-assumptions.md` (18): 5질문의 목적 도입 설명 보강.
   - `first-principles-worksheet.md` (19): `한 페이지 문제 분해 5단계` 빠른 요약 도입부 추가.
3. **기존 `prompt-snippets` 실전 프롬프트 1:1 연계**
   - 03(`facts-and-assumptions`), 08(`audit-assumptions`), 10(`change-perspective`, `scamper`), 11(`change-level`), 12(`pre-mortem`, `thought-experiment`), 13(`evaluate-tradeoff`, `decision-journal`), 18(`audit-assumptions`, `detect-biases`), 19(`diagnose-first`, `ask-better`), 20(`listen-opposing`, `steelman`), 21(`reduce-hallucination`) 연결.

## 검증 결과
- `rg -n "퀀텀점프|Threads|qjc|원자료" pages/sections/thinking-with-ai.md pages/sections/thinking-with-ai/ core/lesson_references.py`: 0건 (exit code 1)
- `python3 scripts/build.py`: 통과 (Pages: 140, Assets: 77, Routes: 140, exit code 0)
- `python3 scripts/audit_prompts.py`: 통과 (140 markdown pages, 67 image assets, exit code 0)
- `python3 -m unittest tests/test_page_renderers.py`: 8 tests OK (exit code 0)

## 추가 작업 · 핵심 기법 개념도 이미지 8종 제작 및 삽입
- 기존 5종(`01`, `03`, `05`, `12`, `13`)과 동일한 1200×900 해상도·색상 팔레트·Pretendard 타이포그래피로 8종 개념도 제작 및 `optimize_images.py --replace` WebP 변환(각 33~47KB) 완료.
  - `first-principles/concept.webp` (모방 vs 제1원리 사고 비교)
  - `first-principles-foundations/concept.webp` (생각·믿음 vs 제1원리 토대 구조)
  - `first-principles-decompose/concept.webp` (로켓 완성품 vs 원자재 4종 약 2% 분해)
  - `first-principles-five-whys/concept.webp` (지각 -> 열쇠 바구니 5 Whys 흐름)
  - `first-principles-constraints/concept.webp` (할머니의 햄 & 보고서 10쪽 -> 1쪽)
  - `first-principles-rebuild/concept.webp` (사실 + 필수 제약 -> 새로운 해법 조립)
  - `first-principles-explain/concept.webp` (파인만 기법: 어려운 말 vs 쉬운 말)
  - `first-principles-worksheet/concept.webp` (종이 한 장 문제 분해 5단계)
- 참고: `optimize_images.py --replace` 실행 시 함께 변환된 기존 `assets/images/og-cover.png`는 작업 범위 외이므로 즉시 원복함.
- 검증 결과:
  - `python3 scripts/build.py`: 통과 (Pages: 140, Assets: 85, Routes: 140, exit code 0)
  - `python3 scripts/audit_prompts.py`: 통과 (140 markdown pages, 75 image assets, exit code 0)
  - `python3 -m unittest tests/test_image_assets.py`: 4 tests OK (exit code 0)

## 추가 작업 · `/thinking-with-ai/` 섹션 도입부 훅·목표·대표 개념도 보강
- `pages/sections/thinking-with-ai.md`:
  - 상단 헤드라인을 “AI는 틀린 질문에도 그럴듯한 답을 줍니다”로 강화하고, ‘정답 자판기 vs 생각의 파트너’ 핵심 훅 추가.
  - 3가지 핵심 목표 표(전제 점검 / 사고 파트너 / 작은 실험) 및 상단 빠른 진입 링크(`[첫 수업 · 제1원리 사고 바로 시작하기 →](/thinking-with-ai/first-principles/)`) 배치.
- `assets/images/thinking-with-ai/concept.webp` (1200×900, 43.0KB): 정답 자판기 vs 생각의 파트너 흐름 비교 대표 개념도 제작 및 삽입 (`og-cover.png` 원복 유지).
- 검증 결과:
  - `python3 scripts/build.py`: 통과 (Pages: 140, Assets: 86, Routes: 140, exit code 0)
  - `python3 scripts/audit_prompts.py`: 통과 (140 markdown pages, 76 image assets, exit code 0)
  - `python3 -m unittest tests/test_page_renderers.py tests/test_image_assets.py`: 12 tests OK (exit code 0)

## 추가 작업 · 제1원리 정의 보강 및 제2·제3원칙 오해 문구 삭제
- `pages/sections/thinking-with-ai.md`, `pages/sections/thinking-with-ai/first-principles.md`, `pages/sections/thinking-with-ai/first-principles-foundations.md`:
  - `제2원리`/`제2원칙`/`제3원칙` 오해 소지 문구 전면 삭제 (잔존 0건 확인).
  - 아리스토텔레스 정의(“무언가를 알 수 있게 하는 최초의 근거”), 제1원리·사실·가정 구분 표, “여러 번역이 있으나 여기서는 제1원리 사고법으로 통일해 이야기합니다” 용어 안내 반영.
- 검증 결과:
  - `python3 scripts/build.py`: 통과 (Pages: 140, Assets: 86, Routes: 140, exit code 0)
  - `python3 scripts/audit_prompts.py`: 통과 (140 markdown pages, 76 image assets, exit code 0)

## 추가 작업 · 섹션 흐름 재배치, 설명문·용어 통일 및 `humanize-korean` 윤문
- **메타데이터·용어 동기화**:
  - `pages/sections/thinking-with-ai.md`, `data/navigation.json`, `data/page-registry.json`, `pages/index.md`: 섹션 대표 설명문을 “AI를 정답 자판기가 아닌 사고 파트너로 활용해, 문제의 본질을 찾고 논리적으로 해결하는 법을 배웁니다.”로 개선 및 동기화.
  - `제1원리 사고법` 용어 통일 (`first-principles.md`, `first-principles-foundations.md`, `navigation.json`, `page-registry.json`).
  - 하위 8개 페이지(`02`, `03`, `08`, `09`, `10`, `11`, `15`, `19`)의 `description`을 가상 인물 중심에서 핵심 기법 중심으로 정비 및 3곳(`md`, `navigation.json`, `page-registry.json`) 동기화.
- **정보 흐름 재배치 (`pages/sections/thinking-with-ai.md`)**:
  - `왜 필요한가 → 무엇을 어떻게 배우는가 → 지금 바로 시작하기(제1원리 사고법 + 바로 쓰는 프롬프트) → 기획 배경 및 참고 문헌` 순으로 재배치해 긴 제작기가 학습 진입 흐름을 끊지 않도록 정리.
- **`humanize-korean` 기반 윤문 (맥락·수치·인용 100% 보존)**:
  - `thinking-with-ai.md` 및 하위 9개 페이지(`dialogue`, `facts`, `five-whys`, `decompose`, `job-search`, `constraints`, `assumptions`, `foundations`, `coach`)에서 탐지된 AI 티 패턴(이모지 헤더 `🤖`/`🙋`, `~를 통해`, `~을 바탕으로`, `~하는 것이다`, `가지고`, em-dash `—` 등) 윤문.
- **검증 결과**:
  - S1 AI 티 패턴 잔존 스캔(`—|🤖|🙋|을 통해|를 통해|가지고 있|되어지|하는 것이다|인 것이다`): 0건 (exit code 1)
  - `python3 scripts/build.py`: 통과 (Pages: 140, Assets: 86, Routes: 140, exit code 0)
  - `python3 scripts/audit_prompts.py`: 통과 (140 markdown pages, 76 image assets, exit code 0)
  - `python3 -m unittest tests/test_page_renderers.py tests/test_image_assets.py`: 12 tests OK (exit code 0)

## 추가 작업 · 제작 배경 및 참고 자료 부록 페이지 분리 (`/thinking-with-ai/references/`)
- 신규 부록 페이지 생성: `pages/sections/thinking-with-ai/references.md` (기획 배경, 제작 과정, 생성형 AI 활용 안내, 참고 문헌 11건)
- 왼쪽 서브 메뉴·레지스트리 등록: `data/navigation.json` (`부록 · 참고 자료` 그룹 추가), `data/page-registry.json` (`thinking-with-ai-references`)
- 참고 문헌 허용 경로 변경: `core/lesson_references.py` (`PAGE_ID = "thinking-with-ai-references"`, `SOURCE = "pages/sections/thinking-with-ai/references.md"`)
- 기존 링크 정리: `pages/sections/thinking-with-ai.md` 하단에서 제작기·문헌 제거 후 한 줄 링크로 연결 + 하위 23개 페이지의 `/thinking-with-ai/#references` 링크를 `/thinking-with-ai/references/`로 일괄 교체.
- 검증 결과:
  - 구 `/thinking-with-ai/#references` 링크 잔존: 0건 (exit code 1)
  - `python3 scripts/build.py`: 통과 (Pages: 141, Assets: 86, Routes: 141, exit code 0)
  - `python3 scripts/audit_prompts.py`: 통과 (141 markdown pages, 76 image assets, exit code 0)
  - `python3 -m unittest tests/test_page_renderers.py tests/test_image_assets.py`: 12 tests OK (exit code 0)

## 추가 작업 · `부록 · 참고 자료` 단일 서브 메뉴 정리
- `data/navigation.json`, `data/page-registry.json`, `pages/sections/thinking-with-ai/references.md`: `group` 제거 및 `label`/`title`을 `부록 · 참고 자료`로 통일.
- `core/template_engine.py`, `assets/js/navigation.js`: 그룹 뒤 단독 항목에 `is-standalone` 클래스를 부여해 `5부` 아코디언에 접히지 않고 단일 메뉴로 항상 표시되도록 수정.
- 검증 결과:
  - `python3 scripts/build.py`: 통과 (Pages: 141, Assets: 86, Routes: 141, exit code 0)
  - `python3 scripts/audit_prompts.py`: 통과 (exit code 0)
  - `python3 -m unittest tests/test_page_renderers.py`: 8 tests OK (exit code 0)

## 추가 작업 · 푸터 연락처(`Contact: chingoo2@naver.com`) 추가
- `templates/partials/footer.html`: `&copy; {{ current_year }} {{ site_name }} &middot; Contact: <a href="mailto:chingoo2@naver.com">chingoo2@naver.com</a>` 반영.
- 검증 결과:
  - `python3 scripts/build.py`: 통과 (Pages: 141, Assets: 86, Routes: 141, exit code 0)
  - `python3 -m unittest tests/test_page_renderers.py`: 8 tests OK (exit code 0)

## 추가 작업 · `부록 · 참고 자료` 독립 서브 메뉴 시각 위계 분리 (`assets/css/site.css`)
- `[data-lesson-groups] .sub-navigation-item.is-standalone`: 상단 점선 구분선(`border-top: 1px dashed var(--site-border)`)과 여백을 추가하고, 링크 텍스트 크기·굵기·색상·좌측 정렬을 `1부~5부` 그룹 헤더와 동일하게 맞춰 `5부` 내부 항목처럼 보이지 않도록 분리.
- 검증: `python3 scripts/build.py` 통과 (Pages: 141, Assets: 86, Routes: 141, exit code 0).

## 추가 작업 · 푸터 원복 (`templates/partials/footer.html`)
- `templates/partials/footer.html`: 개인 이메일 노출을 피하기 위해 기존 `&copy; {{ current_year }} {{ site_name }}` 단일 표기로 원복.
- 검증: `python3 scripts/build.py` 통과 (Pages: 141, Assets: 86, Routes: 141, exit code 0).

## 추가 작업 · `부록 · 참고 자료` HTML 클래스 분리 (`.sub-nav-standalone-item`)
- `core/template_engine.py`: 단독 항목 `<li>` 클래스를 `.sub-navigation-item`과 완전히 분리된 `.sub-nav-standalone-item`으로 변경해 캐시된 JS에서도 `5부` 아코디언에 묶이지 않도록 해결.
- `assets/css/site.css`: `.sub-nav-standalone-item`을 `1부~5부` 그룹 헤더와 동일한 높이(`2.6rem`), 상단 점선, 글자 크기(`0.78rem`), 굵기(`700`)로 스타일링.
- `assets/js/navigation.js`: 검색 필터에서도 단독 항목이 직전 그룹 상태와 분리되도록 처리.
- 검증: `python3 scripts/build.py` 통과 (Pages: 141, Assets: 86, Routes: 141, exit code 0).

## 추가 작업 · `# 콘텐츠 재구성 안내` 부록 통합 및 메뉴명 변경 (`부록 · 제작 안내 및 출처`)
- `pages/sections/thinking-with-ai/first-principles.md`: 하단 중복 `# 콘텐츠 재구성 안내`를 제거하고 `[부록 · 제작 안내 및 출처 보기](/thinking-with-ai/references/)` 단일 링크로 정리.
- `pages/sections/thinking-with-ai/references.md`: `## 콘텐츠 재구성 안내` 섹션 통합 및 `제1원리 사고법` 표기 통일.
- `data/navigation.json`, `data/page-registry.json`, `references.md`: 제목/라벨을 `부록 · 제작 안내 및 출처`로 동기화.
- 검증: `python3 scripts/build.py` (Pages: 141, Assets: 86, Routes: 141, exit code 0), `python3 scripts/audit_prompts.py` (exit code 0) 통과.

## 추가 작업 · 16개 페이지 `source:` 본문 근거 1:1 정밀화
- `references.md`: 하단 렌더링 위치에 맞춰 `"아래 참고 문헌"` → `"위 참고 문헌"`으로 수정.
- 1차 문헌 직접 인용 8개 페이지(`02`, `05`, `06`, `07`, `08`, `11`, `14`, `18`): 본문 인용 원전(Aristotle, Quote Investigator, WIRED, IHI, Snopes, Caltech, CDC, Sharma et al.)을 `source:`에 1:1 명시.
- 한국형 가상 사례·AI 실습 중심 7개 페이지(`15`, `16`, `17`, `19`, `20`, `21`, `22`): 원리 참고와 AI Learning Studio 자체 작성 범위를 구분 표기.
- 검증: `python3 scripts/build.py` (Pages: 141, Assets: 86, Routes: 141, exit code 0), `python3 scripts/audit_prompts.py` (exit code 0) 통과.
