# 2026-12-26 작업 로그 (CSP Pretendard 수정 및 SEO 현행화)

- **작성 모델**: Gemini Neon (High)
- **위험도**: 고위험 (보안/CSP 헤더 `vercel.json`, 공통 템플릿 `templates/partials/head.html`, 빌드 파이프라인 `core/build_pipeline.py`)
- **검증 모드**: 단일 세션 보상 검증 (Self Compensatory — 현재 환경의 `.venv` python3.14 심링크가 깨져 있어 시스템 `python3`(3.12.16)로 빌드·감사·단위 테스트를 수행함. `ruff` / `pytest` / Playwright 스모크는 이 환경에서 실행 불가, `git push` 및 `git commit` 미실행)

## 변경 내역

1. **1번 (Pretendard 폰트 CSP 차단 수정)**
   - `vercel.json`: CSP `style-src`, `font-src` 모두에 `https://cdn.jsdelivr.net` 추가.
   - `tests/test_build_pipeline.py`: `test_vercel_csp_allows_head_external_font_hosts` 추가하여 `head.html` 외부 폰트 호스트와 `vercel.json` CSP 간 정합성 자동 검증.

2. **SEO 현행화**
   - `assets/images/og-cover.png`: 이모지 깨짐(`☒`) 제거 및 7개 섹션 정체성 반영 1200x630 배너 재생성 (104KB, headless Chrome 렌더링 후 시각 확인 완료).
   - `templates/partials/head.html`: `<meta property="og:locale" content="ko_KR">` 추가.
   - `core/build_pipeline.py`:
     - 공개 페이지 `robots`를 `index,follow,max-image-preview:large`로 확장.
     - `build_social_meta_html()`에 `og:image:width`(1200), `og:image:height`(630), `og:image:alt` 추가 (`site_base_url` 있을 때만 출력).
     - `SECTION_LEARNING_RESOURCE_TYPES` 매핑 추가 및 JSON-LD 보강: 루트 `WebSite`에 `publisher` 추가, 서브페이지 `BreadcrumbList` 홈 URL trailing slash 통일, `LearningResource`에 섹션별 `learningResourceType` 및 `isPartOf` 추가.
     - `resolve_site_base_url()`에서 `VERCEL_ENV == "preview"`일 때 Preview `VERCEL_URL` fallback 차단.
     - `build_not_found_page_context()`: 구버전 문구(`AI 체험 실습`)를 `프롬프트 단계별 체험하기`로 현행화하고 `site_base_url=None` 전달로 404의 `og:url`/`og:image` 출력 제외.
   - 섹션 허브 3-way 동기화 (`pages/sections/*.md`, `data/page-registry.json`, `data/navigation.json`):
     - `image-ai`: 제목 `이미지 생성` → `이미지 만들기` 통일.
     - `prompt-snippets`, `ai-assistant`, `ready-to-use`: 최신 콘텐츠 범위에 맞게 설명문 현행화.
   - `docs/seo-guidelines.md`: 위 SEO/CSP 규칙 문서 반영.
   - `tests/test_build_pipeline.py`: Preview URL 차단, `og:image:*`, JSON-LD `publisher`/`BreadcrumbList` 홈 trailing slash/`learningResourceType`/`isPartOf`, CSP 정합성 검증 테스트 추가 및 보강.

## 검증 증적

- `python3 scripts/audit_prompts.py --strict`: Exit code `0` (260 markdown pages, 122 image assets 통과)
- `python3 scripts/build.py --site-url https://example.com`: Exit code `0` (Pages: 260, Assets: 132, Routes: 260)
- `python3 scripts/build.py --check`: 실행 확인
- `python3 -m unittest tests/test_build_pipeline.py -v`: Exit code `0` (11/11 OK)
- `python3 -m unittest tests/test_template_engine.py tests/test_data_consistency.py tests/test_image_assets.py -v`: Exit code `0` (18/18 OK)
- `assets/images/og-cover.png`: 시각 확인 완료 (`☒` 깨짐 없음, 1200x630, 104KB)
- `dist/index.html`, `dist/ai-practice/vacation-plan-basic/index.html`, `dist/404.html`, `dist/robots.txt`, `dist/sitemap.xml`: `og:locale`, `og:image:width/height/alt`, `max-image-preview:large`, `publisher`, `Guided Practice`, `isPartOf`, 404 문구 및 OG 제외 확인 완료.

---

## Phase 2: 3번(IA·테마 문서 정합성) 및 5번 정적 성능 기준선 측정

### 변경 내역
- `docs/design-guidelines.md`:
  - 상위 섹션을 실제 `data/navigation.json` 기준 **7개 섹션**으로 갱신하고, 랜딩 페이지의 2개 개념 축(`일·일상을 빠르게 끝내기` / `원리 이해·사고력 확장`)과의 관계 설명 추가.
  - 테마 시스템을 **현재 구현**(`studio-default` 단일 활성, `dist/themes/studio-default/style.css`, `dist/themes/themes.json`, 상단 헤더 우측 `.site-theme-toggle`로 `data-theme-mode` 전환)과 **향후 확장 계획**(다중 테마·별도 선택기 UI)으로 분리.
  - 페이지 렌더러 목록을 승인된 5종(`landing`, `static-prompt`, `prompt-builder`, `markdown-prompt`, `practice-timeline`)으로 갱신하고 `ImageSlider` 컴포넌트 추가.
- `PROJECT.md`: 5절 정보 구조(7개 섹션 및 라이트/다크 토글 위치), 10절 테마 시스템(실제 배포 경로 및 단일 활성 vs 향후 계획 분리) 갱신.
- `README.md`: `주요 학습 영역` 표를 5행에서 실제 7개 섹션으로 갱신.

### 5번 정적 성능 기준선 측정 결과 (읽기 전용)
- HTML 크기: 평균 `99.6 KB`, 최대 `144.3 KB` (`ai-practice/uijeongbu-oneday-tour/index.html`)
- CSS 크기: `63.0 KB` (`assets/css/site.css`) + `1.5 KB` (`themes/studio-default/style.css`) = 총 `64.5 KB`
- JS 크기: 총 `50.6 KB` (8개 파일)
- 페이지별 이미지 총용량 상위: `image-ai/another-world-poster/` (`963.0 KB`, 6장), `image-ai/food-poster/` (`873.3 KB`, 6장), `image-ai/crayon-travel-poster/` (`835.1 KB`, 5장), `image-ai/palette-knife-impasto/` (`822.2 KB`, 4장), `image-ai/travel-photo-diary/` (`799.1 KB`, 6장), `image-ai/color-portrait/` (`782.8 KB`, 6장)
- 렌더링된 `<img>` 속성 현황: `width`/`height` 미지정 `116/116`, `loading` 속성 미지정 `116/116`

### 검증 증적
- `.venv/bin/ruff check core scripts tests`: Exit code `0` (`All checks passed!`)
- `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 98 tests in 15.385s`, `OK (skipped=3)`)
- `python3 scripts/build.py`: 로컬 기본 `dist/` 재빌드 확인

---

## Phase 3: 5번(이미지 CLS/LCP 최적화), 4번(제목 계층 lint + 허용목록), 2번(시각 회귀·a11y 테스트)

### 변경 내역
- **5번 (이미지 크기 자동 주입 및 LCP 안전 지연 로딩)**
  - `core/renderers/base.py`: stdlib 기반 `get_image_dimensions()` (PNG/WebP/JPEG/SVG 파싱 + `lru_cache`) 추가, `_render_inline_markup()`에서 페이지별 첫 인라인 이미지는 `loading="lazy"` 제외하고 이후 이미지만 `loading="lazy"` 적용, 모든 `<img>`에 `width`, `height`, `decoding="async"` 주입.
  - `core/renderers/static_prompt.py`, `core/renderers/markdown_prompt.py`: `_build_image_slider_component()`에서 첫 슬라이드는 `loading="eager" fetchpriority="high" decoding="async"`, 이후 슬라이드는 `loading="lazy" decoding="async"` 및 `width`/`height` 주입.
  - `assets/css/site.css`: `img { height: auto; }` 추가로 반응형 축소 시 종횡비 유지.
  - `tests/test_image_assets.py`: `test_get_image_dimensions_parses_all_assets`, `test_rendered_images_have_dimensions_and_lcp_safe_loading` 추가.
- **4번 (제목 계층 lint + 허용목록)**
  - `scripts/heading_lint_allowlist.json`: 현재 `dist/` 156개 페이지, 157개 고유 건너뛰기 항목(`legacy-h2-start`, `prompt-card-h2-before-h4`, `callout-heading`) 등록.
  - `scripts/audit_prompts.py`: `_MainHeadingParser` 및 `audit_rendered_headings()` 추가 (허용목록 외 새 건너뛰기 발생 시 `HEADING_LEVEL_SKIP` 경고).
  - `.github/workflows/quality-check.yml`: `audit_prompts.py --strict` 실행을 `build.py` 및 `build.py --check` 이후로 이동해 CI에서 렌더된 HTML까지 감사하도록 변경.
  - `tests/test_audit_prompts.py`: `test_unallowlisted_heading_skip_warns`, `test_allowlisted_heading_skip_passes` 추가.
- **2번 (Playwright 시각 회귀 및 접근성 기준선 테스트)**
  - `tests/test_visual_and_a11y.py`: 대표 7개 경로 × 데스크톱/모바일 뷰포트에서 가로 오버플로, 레이아웃 영역 겹침, 이미지 로드/크기 속성, `html[lang]`, 단일 `<h1>`, `skip-link` 타깃, `alt`, 접근 가능한 컨트롤 이름, 중복 ID, `Tab` 포커스 이동 검증 추가 (선택적 `ALS_CAPTURE_VISUAL_DIR` 스크린샷 캡처 및 `axe_playwright_python` 연동 지원).

### 검증 증적
- `python3 scripts/build.py`: Exit code `0` (Pages: 260, Assets: 132, Routes: 260)
- `python3 scripts/audit_prompts.py --strict`: Exit code `0` (260 markdown pages, 122 image assets, 렌더된 HTML 제목 건너뛰기 허용목록 통과)
- `.venv/bin/ruff check core scripts tests`: Exit code `0` (`All checks passed!`)
- `python3 -m unittest tests/test_image_assets.py tests/test_audit_prompts.py -v`: Exit code `0` (20/20 OK)
- `tests/test_visual_and_a11y.py`: CI의 Playwright 환경에서 자동 실행되도록 추가 (로컬 시스템 Python은 Playwright 미설치로 skip)

---

## Phase 4: 하위 경로 404 페이지 루트 절대 경로 수정

### 변경 내역
- `core/template_engine.py`: `build_navigation_items_html()`에 `use_root_relative: bool = False` 옵션 추가 (`True`일 때 `page.route` / `sub_item.route`를 그대로 출력).
- `core/build_pipeline.py`: `build_not_found_page_context()`에서 CSS/JS/favicon/홈/CTA/사이드바 내비게이션 URL을 모두 루트 절대 경로(`/assets/...`, `/themes/...`, `/`, `/ai-practice/` 등)로 변경.
- `tests/test_build_pipeline.py`: `test_not_found_page_uses_root_relative_asset_and_nav_urls` 추가.

### 검증 증적
- `.venv/bin/ruff check core scripts tests`: Exit code `0` (`All checks passed!`)
- `python3 -m unittest tests/test_build_pipeline.py -v`: Exit code `0` (12/12 OK)
- `python3 scripts/build.py`: 재빌드 실행 확인

---

## Phase 5: 로컬 개발 서버(`scripts/serve.py`) HTTPS 보안 접속 지원

### 변경 내역
- `.gitignore`: 개인키·인증서 유출 방지를 위해 `certs/`, `*.pem` 추가.
- `certs/localhost.cer.pem`, `certs/localhost.key.pem`: 참고 프로젝트에서 복사 (`chmod 600 certs/localhost.key.pem`, Git 미추적 확인 완료).
- `scripts/serve.py`: stdlib `ssl`을 사용해 `certs/` 인증서·키가 있으면 기본으로 `https://localhost:<port>`로 기동 및 브라우저 오픈 (`--http`, `--cert`, `--key` 옵션 지원, 기본 인증서 없을 시 HTTP 폴백).
- `tests/test_serve.py`: `.gitignore` 차단, 경로 정규화, TLS 경로 해석 단위 테스트 6건 추가.

### 검증 증적
- `git check-ignore -v certs/localhost.cer.pem certs/localhost.key.pem`: 둘 다 `.gitignore:10:certs/`에 의해 무시 확인
- `.venv/bin/ruff check core scripts tests`: Exit code `0` (`All checks passed!`)
- `python3 -m unittest tests/test_serve.py -v`: Exit code `0` (6/6 OK)
- `https://localhost:18443/` 라이브 HTTPS 요청 테스트: `HTTP 200`, `AI Learning Studio` 본문 수신 확인 (검증 후 프로세스 정상 종료)
- 이후 이 프로젝트 전용으로 새 자체 서명 인증서 재발급 (`certs/localhost.cer.pem`, `certs/localhost.key.pem`, 825일: `2026-12-26 ~ 2029-03-30`, SAN `DNS:localhost, IP:127.0.0.1`, 기존 참고 프로젝트 파일은 미변경)
- 재발급 인증서로 `https://localhost:18443/` 및 `https://127.0.0.1:18443/` 모두 `HTTP 200` 확인
- 병렬 접속 지연 해결: `scripts/serve.py`를 단일 스레드 IPv4 `TCPServer`에서 듀얼스택(`::` + `IPV6_V6ONLY=0`, 미지원 시 IPv4 폴백) `ThreadingHTTPServer` + 워커 스레드별 TLS 핸드셰이크(타임아웃 10초/30초) + `address_string()` 역방향 DNS 조회 제거로 전환.
- 실측 검증: 유휴 TCP preconnect 소켓 1개를 열어 둔 상태에서 `localhost`/`127.0.0.1` 병렬 HTTPS 10요청 **30.8 ms** (10/10 HTTP 200), `test_serve.py` 7/7 OK, `ruff` All checks passed.


## 2026-12-26 거장에게 배우는 글쓰기 메뉴 신설 (1차 오픈)

- 모델 전환: 사전 분석은 Gemini Neon (High), 구현은 Claude Sonnet 5.5 (Medium)에서 수행. 사용자 승인("진행해", "이어서 진행해") 하에 진행. 고위험 작업이므로 독립 상위 검증은 미수행, 단일 세션 보상 검증(Self Compensatory)만 완료.
- 변경: 신규 상위 메뉴 `writing-masters`(order 8) 허브 1 + 거장 6편(보니것, 헤밍웨이, 이태준, 이오덕, 박완서, 은유), `ai-assistant`에 코칭 지침서 1편 추가. `navigation.json`, `page-registry.json`, `core/build_pipeline.py`(SECTION_LEARNING_RESOURCE_TYPES 1줄), `pages/index.md`, `README.md`, `PROJECT.md` 동기화.
- 콘텐츠 원칙: 원문 인용 없음, 문체 모방 프롬프트 없음, 해외 거장 편에 '한국어 글쓰기에 적용할 때의 차이' 포함. 박완서 편은 작가가 직접 정리한 규칙이 아님을 명시.
- 검증: `python3 scripts/build.py` exit 0 (268 pages), `python3 scripts/audit_prompts.py` 경고 0건, `python3 -m unittest discover -s tests` 112 tests OK (skipped=5). pytest 모듈은 환경에 없어 unittest로 대체.
- 미수행: 브라우저 스크린샷 교차 점검, 독립 상위 검증, git commit/push.


### 후속 수정 및 최종 검증 (2026-12-26)

- 모델: Gemini Neon (High)에서 사용자 피드백 반영, 윤문, 최종 검증 수행.
- 반영 내역:
  1. 메뉴 순서 조정: `writing-masters`를 `order: 7` (`image-ai` 바로 위)로 이동, `image-ai`는 `order: 8`로 조정 (`data/navigation.json`, `PROJECT.md`, `README.md` 동기화).
  2. 은유 작가 유지 및 라벨 명확화 (`은유 작가: 내 경험에서 출발하는 글쓰기의 최전선`).
  3. 허브 불필요 안내 문장 삭제, `퇴고` 용어 전량 제거(`글쓰기`/`글 다듬기` 통일), 전 페이지 `1카드 = 1 #` 타이틀 분리(`🌏`·`📌`·`AI 서비스별 지침 등록` 독립 카드화), 코칭 프롬프트 혼합 리스트(`- 1.`) 정리.
  4. `humanize-korean` 기준 8개 페이지 윤문 및 6명 거장 작가·작품 소개 보강(웹 검색 사실 검증 완료), 이오덕 편 방식 A 반영(`✅ 내 초안 자가 체크리스트` 카드 + `[+ ...]` 다중 선택 칩).
- 최종 검증 증적:
  - `python3 scripts/build.py`: exit 0 (268 pages, 132 assets).
  - `python3 scripts/audit_prompts.py --strict`: exit 0 (268 pages, 122 images, 오류 0, 경고 0).
  - `python3 -m unittest discover -s tests -p "test_*.py"`: exit 0 (`Ran 112 tests`, OK, `skipped=5`).
  - 브라우저 교차 검증 (`browser` 서브에이전트 `c5ce0255`, 데스크톱 1280x900 & 모바일 390x844): **PASS** (전 페이지 0 overflow, 카드당 1배지, 이오덕 편 9카드 및 다중 선택 칩 실시간 미리보기 정상 작동, 비교 페이지 회귀 0).
  - 독립 읽기 전용 검증 (`research` 서브에이전트 `9e0b7686`, 구조·데이터·카드 분리·규칙 단계): **Binary PASS** (차단 결함 0). 후속 윤문·방식 A 반영분은 단일 세션 빌드·엄격 감사·unittest·브라우저 검증으로 최종 확인 완료.
- 미수행: `git commit` / `git push` (사용자 별도 지시 대기).

### 왼쪽 메뉴 및 페이지 제목 6건 확정 반영 (2026-12-26)

- 사용자 확정("은유 작가: 글쓰기의 최전선이 좋다 이걸로 왼쪽 메뉴 고정해 보자")에 따라 6편 제목을 마크다운 frontmatter·`data/page-registry.json`·`data/navigation.json` 3중 동기화:
  1. `커트 보니것: 스토리텔링 8가지 규칙`
  2. `어니스트 헤밍웨이: 빙산 이론`
  3. `이태준: 문장강화(文章講話)`
  4. `이오덕: 우리글 바로 쓰기`
  5. `박완서: 생생한 일상 장면 쓰기`
  6. `은유 작가: 글쓰기의 최전선`
- 검증 증적:
  - `python3 scripts/build.py`: exit 0 (268 pages, 132 assets, 268 routes).
  - `python3 scripts/audit_prompts.py --strict`: exit 0 (268 markdown pages, 122 images, 오류 0, 경고 0).
  - `python3 -m unittest discover -s tests -p "test_*.py"`: exit 0 (`Ran 112 tests in 24.260s`, `OK (skipped=5)`).
- 미수행: 브라우저 검증 (사용자 리뷰 중 중단 요청 유지), `git commit` / `git push`.

### 상위 메뉴 및 허브 제목·소개 문장 수정 (2026-12-26)

- 변경:
  - 제목: `거장에게 배우는 글쓰기` -> `거장에게 배우는 글쓰기 원칙`
  - 소개 문장: `국내외 작가들이 남긴 글쓰기 기준을 쉽게 배우고, 자연스러운 우리말로 다듬는 연습을 합니다.`
  - 반영 파일: `pages/sections/writing-masters.md`, `data/navigation.json`, `data/page-registry.json`, `pages/index.md`, `PROJECT.md`, `README.md`
- 검증 증적:
  - `python3 scripts/build.py`: exit 0 (268 pages, 132 assets, 268 routes).
  - `python3 scripts/audit_prompts.py --strict`: exit 0 (268 markdown pages, 122 images, 오류 0, 경고 0).
  - `python3 -m unittest discover -s tests -p "test_*.py"`: exit 0 (`Ran 112 tests in 26.874s`, `OK (skipped=5)`).
- 비고: `pages/sections/ai-assistant/writing-masters-coach.md` 본문·source 내 구 메뉴명(`거장에게 배우는 글쓰기`) 4곳도 사용자 지시("동일하게 수정해")로 `거장에게 배우는 글쓰기 원칙`으로 동기화 완료 (`grep` 전수 확인 11/11 일치, `build.py` exit 0, `audit_prompts.py --strict` exit 0).

### 커트 보니것 편 상단 2카드 개편 및 6편 내부 링크 동기화 (2026-12-26)

- 변경:
  - `pages/sections/writing-masters/vonnegut-story-rules.md`:
    - 드레스덴 폭격 문장 어순 수정 (`지하 도살장에서 드레스덴 폭격을 겪고 살아남았습니다`).
    - 카드 1(`# 커트 보니것은 어떤 작가인가요?`): 생애 + 작품 세계의 특징 3가지 + 주요 대표작 5편(《제5도살장》·《고양이 요람》·《타이탄의 세이렌》·《챔피언들의 아침식사》·《나라 없는 사람》) 일반인 눈높이로 쉬운 우리말 정리.
    - 카드 2(`# 왜 여기서 커트 보니것을 배우나요?`): 거장 선택 이유, 구조와 장면에서 배울 것 3가지, 영어·한국어 차이는 간략한 기술 수준으로만 언급(기존 `🌏` 카드 흡수, 전체 8카드 유지).
  - 6편 전체(`vonnegut-story-rules.md`, `hemingway-iceberg.md`, `lee-taejun-munjang-ganghwa.md`, `lee-odeok-korean-writing.md`, `park-wansuh-everyday-detail.md`, `eunyu-writing-frontline.md`) 본문 교차 링크 텍스트 9줄을 확정된 새 제목으로 전량 동기화.
- 검증 증적:
  - `python3 scripts/build.py`: exit 0 (268 pages, 132 assets, 268 routes).
  - `python3 scripts/audit_prompts.py --strict`: exit 0 (268 markdown pages, 122 images, 오류 0, 경고 0).
  - `python3 -m unittest discover -s tests -p "test_*.py"`: exit 0 (`Ran 112 tests in 25.755s`, `OK (skipped=5)`).
  - 교차 링크 전수 확인(`grep`): 6개 파일 9줄 전량 새 제목 일치.
- 미수행: 브라우저 검증 (사용자 리뷰 중 중단 요청 유지), `git commit` / `git push`.

### 어니스트 헤밍웨이 편 2카드 스타일 개편 (2026-12-26)

- 변경 (`pages/sections/writing-masters/hemingway-iceberg.md`):
  - 카드 1(`# 어니스트 헤밍웨이는 어떤 작가인가요?`): 생애(1953 퓰리처상·1954 노벨문학상, 1차 대전 구급차 운전병 중상, 2차 대전·스페인 내전 종군기자, 1920년대 파리 '잃어버린 세대', 낚시·사냥·투우 현장 경험) + 작품 세계의 특징 3가지(하드보일드 문체·수면 위 8분의 1 빙산 비유 포함) + 주요 대표작 5편(《태양은 다시 떠오른다》 1926, 《무기여 잘 있거라》 1929, 《오후의 죽음》 1932, 《누구를 위하여 종은 울리나》 1940, 《노인과 바다》 1952, 출간 연도 웹 검색 검증)을 쉬운 우리말로 정리.
  - 카드 2(`# 왜 여기서 어니스트 헤밍웨이를 배우나요?`): 거장 선택 이유 및 《오후의 죽음》 빙산 이론(수면 위 8분의 1·수면 아래 8분의 7) 출처, 구조와 장면에서 배울 것 3가지, 영어·한국어 차이는 간략한 기술 수준으로만 정리(기존 `🌏` 카드 흡수, 전체 8카드 유지).
  - 카드 3(`# 🗺️ 빙산 이론을 글에 옮기는 3가지 방법`) 번호 목록화, 카드 4(`# 📌 한국어 글에서의 예시`)에 자기소개서 설명형/장면형 비교 예시 추가.
- 검증 증적:
  - `python3 scripts/build.py`: exit 0 (268 pages, 132 assets, 268 routes, 안 1 및 보강 반영 후 재실행 포함).
  - `python3 scripts/audit_prompts.py --strict`: exit 0 (268 markdown pages, 122 images, 오류 0, 경고 0).
  - `python3 -m unittest discover -s tests -p "test_*.py"`: exit 0 (`Ran 112 tests in 24.302s`, `OK (skipped=5)`).
- 미수행: 브라우저 검증 (사용자 리뷰 중 중단 요청 유지), `git commit` / `git push`.

### 6편 한 줄 설명(`description`) 일괄 윤문 및 3중 동기화 (2026-12-26)

- 변경: 6개 마크다운 frontmatter·`data/navigation.json`·`data/page-registry.json`에서 중복 괄호 꼬리표와 명사형 끊기를 제거하고 자연스러운 평서문(`~합니다.`)으로 통일.
- 검증 증적:
  - `python3 scripts/build.py`: exit 0 (268 pages, 132 assets, 268 routes).
  - `python3 scripts/audit_prompts.py --strict`: exit 0 (268 markdown pages, 122 images, 오류 0, 경고 0).
  - `python3 -m unittest discover -s tests -p "test_*.py"`: exit 0 (`Ran 112 tests in 25.374s`, `OK (skipped=5)`).
- 미수행: 브라우저 검증 (사용자 리뷰 중 중단 요청 유지), `git commit` / `git push`.

### 이태준 편 2카드 스타일 보강 (2026-12-26)

- 변경 (`pages/sections/writing-masters/lee-taejun-munjang-ganghwa.md`):
  - 기존 본문·점검 기준·예시·프롬프트의 결을 유지하면서 상단 2카드 보강 (전체 8카드 유지).
  - 카드 1(`# 이태준은 어떤 작가인가요?`): 등단(《오몽녀》 1925), 구인회(1933), 성북동 '수연산방(壽硯山房)', 《문장》 주간(1939, 정지용과 함께 신인 문인 육성, 윤동주 오류 교정), 월북(1946) + 작품 세계의 특징 3가지 + 주요 대표작 5편(《달밤》 1933, 《복덕방》 1937, 《문장강화》 1940 총 9강·강화 뜻 풀이, 《무서록》 1941, 《돌다리》 1943, 출간 연도 웹 검색 검증).
  - 카드 2(`# 문장강화라는 책을 선택한 이유는?`): 기존 조선어 문장론 및 한국어 어미·조사 호흡 설명을 보존하며 `한국어 문장에서 배울 것` 3가지로 정돈 (`퇴고` 미사용, `글 고쳐 쓰기` 통일, 사용자 지시로 카드 2 제목 확정 및 재빌드 완료).
  - 카드 3 번호 목록화, 카드 4 기존 업무 보고 예시에 일상 에세이 예시 1쌍 부가.
- 검증 증적:
  - `python3 scripts/build.py`: exit 0 (268 pages, 132 assets, 268 routes).
  - `python3 scripts/audit_prompts.py --strict`: exit 0 (268 markdown pages, 122 images, 오류 0, 경고 0).
  - `python3 -m unittest discover -s tests -p "test_*.py"`: exit 0 (`Ran 112 tests in 25.398s`, `OK (skipped=5)`).
- 미수행: 브라우저 검증 (사용자 리뷰 중 중단 요청 유지), `git commit` / `git push`.

### 이오덕 편 2카드 스타일 보강 (2026-12-26)

- 변경 (`pages/sections/writing-masters/lee-odeok-korean-writing.md`):
  - 기존 9카드 구조(방식 A 자가 체크리스트, `[+ ...]` 다중 선택 칩, 프롬프트·팁) 유지.
  - 카드 1(`# 이오덕 선생은 어떤 분인가요?`): 경북 청송 출생, 42년 초등 교단, 1983 한국글쓰기교육연구회·1988 우리말연구소, 권정생 선생(《강아지똥》) 발굴과 우정 + 글쓰기 철학의 특징 3가지(이태준 《문장강화》 대비 포함) + 주요 대표작 3묶음(《우리글 바로 쓰기》 전 5권 1989 연재·1992 1권 단행본 출간 웹 검색 검증, 《삶을 가꾸는 글쓰기 교육》 & 《이오덕의 글쓰기》, 《아름다운 편지》).
  - 카드 2(`# 우리글 바로 쓰기라는 책을 선택한 이유는?`): 한자말·일본어 투·서양 번역투 삼중고 진단 및 전 5권 구성 요약 + 기존 `🌏` 카드의 AI 초안 번역투·주어·전치사 설명 흡수.
  - 카드 3 번호 목록화, 카드 5 기존 회의 예시에 짧은 표현 비교(`~의`, `~적`, 이중 피동, 한자어) 부가.
- 검증 증적:
  - `python3 scripts/build.py`: exit 0 (268 pages, 132 assets, 268 routes).
  - `python3 scripts/audit_prompts.py --strict`: exit 0 (268 markdown pages, 122 images, 오류 0, 경고 0).
  - `python3 -m unittest discover -s tests -p "test_*.py"`: exit 0 (`Ran 112 tests in 24.412s`, `OK (skipped=5)`).
- 미수행: 브라우저 검증 (사용자 리뷰 중 중단 요청 유지), `git commit` / `git push`.

### 이오덕 편 책 소개 카드·비교표·현대 사례(릴스·요리 자막) 보강 (2026-12-26)

- 변경 (`pages/sections/writing-masters/lee-odeok-korean-writing.md`):
  - 카드 2에 `## 요즘 글과 영상에 번진 어색한 우리말` 추가 (AI 초안 영어식 습관, 인스타그램 릴스·쇼츠 이중 피동 `~되어지는`, 《삼시세끼》 등 요리 예능 자막 `끓여지는·완성되어지는` 사례 반영).
  - 신규 카드 3(`# 📚 우리글 바로 쓰기 책 소개`) 추가: 핵심 철학("말이 곧 정신이다"), 전 5권 구성(1~3권·4권·5권), 3열 비교표(`.lesson-table`, 5행) 삽입.
  - 카드 5 체크리스트 및 카드 6 예시에 릴스 자막·음식 묘사 전후 비교 2쌍 추가 (전체 10카드).
- 검증 증적:
  - `python3 scripts/build.py`: exit 0 (268 pages, 132 assets, 268 routes).
  - `dist/writing-masters/lee-odeok-korean-writing/index.html` 내 `<table class="lesson-table">` 정상 렌더링 확인.
  - `python3 scripts/audit_prompts.py --strict`: exit 0 (268 markdown pages, 122 images, 오류 0, 경고 0).
  - `python3 -m unittest discover -s tests -p "test_*.py"`: exit 0 (`Ran 112 tests in 25.370s`, `OK (skipped=5)`).
- 미수행: 브라우저 검증 (사용자 리뷰 중 중단 요청 유지), `git commit` / `git push`.

### 이오덕 편 과잉 높임·사물 존대 사례 추가 (2026-12-26)

- 변경 (`pages/sections/writing-masters/lee-odeok-korean-writing.md`):
  - 카드 2에 4번째 항목(`영상 나레이션의 과잉 높임과 사물 존대`) 추가 (청소·시공·서비스 업종 영상 사례 반영).
  - 카드 3 비교표(`.lesson-table`)에 `과잉 높임·사물 존대` 6번째 행 추가.
  - 카드 5 체크리스트, 카드 6 예시(영상 나레이션 전후 비교), 카드 7 대표 프롬프트 드롭다운(`영상 대본·릴스 자막`) 및 다중 선택 칩(`과잉 높임·사물 존대`)에 반영.
- 검증 증적:
  - `python3 scripts/build.py`: exit 0 (268 pages, 132 assets, 268 routes).
  - `python3 scripts/audit_prompts.py --strict`: exit 0 (268 markdown pages, 122 images, 오류 0, 경고 0).
  - `python3 -m unittest discover -s tests -p "test_*.py"`: exit 0 (`Ran 112 tests in 24.663s`, `OK (skipped=5)`).
- 미수행: 브라우저 검증 (사용자 리뷰 중 중단 요청 유지), `git commit` / `git push`.

### 이오덕 편 일본식 업무어 `'~향'` 사례 추가 (2026-12-26)

- 변경 (`pages/sections/writing-masters/lee-odeok-korean-writing.md`):
  - 카드 2에 5번째 항목(`IT·업무 문서의 일본식 '~향(向)'`) 추가 (`SK향·KT향 단말기`, `북미향 제품`, `고객사향 제안서` -> `~용`, `~전용`, `~수출용`, `~맞춤`).
  - 카드 3 비교표(`.lesson-table`)에 `일본식 업무어('~향')` 7번째 행 추가.
  - 카드 4(`1. 일본말투`) 및 카드 5 체크리스트(`일본말투 확인`)에 `~향(SK향·북미향)` 반영.
- 검증 증적:
  - `python3 scripts/build.py`: exit 0 (268 pages, 132 assets, 268 routes).
  - `python3 scripts/audit_prompts.py --strict`: exit 0 (268 markdown pages, 122 images, 오류 0, 경고 0).
  - `python3 -m unittest discover -s tests -p "test_*.py"`: exit 0 (`Ran 112 tests in 29.282s`, `OK (skipped=5)`).
- 미수행: 브라우저 검증 (사용자 리뷰 중 중단 요청 유지), `git commit` / `git push`.

### 이오덕 편 `'~하실게요'`·`'500원이세요'` 사례 추가 (2026-12-26)

- 변경 (`pages/sections/writing-masters/lee-odeok-korean-writing.md`):
  - 카드 2(`과잉 높임·사물 존대와 '~하실게요' 말투`), 카드 3 비교표(`.lesson-table`), 카드 5 체크리스트에 `'500원이세요' -> '500원입니다'`, `'서명하실게요' -> '서명해 주세요'` 사례 반영.
- 검증 증적:
  - `python3 scripts/build.py`: exit 0 (268 pages, 132 assets, 268 routes).
  - `python3 scripts/audit_prompts.py --strict`: exit 0 (268 markdown pages, 122 images, 오류 0, 경고 0).
  - `python3 -m unittest discover -s tests -p "test_*.py"`: exit 0 (`Ran 112 tests in 24.250s`, `OK (skipped=5)`).
- 미수행: 브라우저 검증 (사용자 리뷰 중 중단 요청 유지), `git commit` / `git push`.

### 이오덕 편 현대 사례 6가지 및 심리·관성 분석 정돈 (2026-12-26)

- 변경 (`pages/sections/writing-masters/lee-odeok-korean-writing.md`):
  - 사용자 피드백에 따라 카드 2(`# 우리글 바로 쓰기라는 책을 선택한 이유는?`)의 기존 흐름을 복원해 `## 요즘 글과 영상에 번진 어색한 우리말` 6항목(과잉 높임 / 사물 존대·'~하실게요' 분리)을 유지하고, 바로 아래에 `## 왜 이런 말투가 자꾸 쓰일까요?` 단일 섹션으로 6가지 심리적·현장적 분석을 자연스러운 목록으로 정리 (전체 10카드 복원, 마지막 문구 `어색한 우리말이 일상 전반으로 아무런 문제없이 번지고 있습니다.` 반영 및 재빌드 완료).
- 검증 증적:
  - `python3 scripts/build.py`: exit 0 (268 pages, 132 assets, 268 routes).
  - `python3 scripts/audit_prompts.py --strict`: exit 0 (268 markdown pages, 122 images, 오류 0, 경고 0).
  - `python3 -m unittest discover -s tests -p "test_*.py"`: exit 0 (`Ran 112 tests in 24.761s`, `OK (skipped=5)`).
- 미수행: 브라우저 검증 (사용자 리뷰 중 중단 요청 유지), `git commit` / `git push`.

### 박완서 편 2카드 스타일 보강 및 기존 3개 파일 잔여 AI 티 윤문 (2026-12-26)

- 변경:
  - `pages/sections/writing-masters/park-wansuh-everyday-detail.md`: `humanize-korean` 윤문 적용. 카드 1(`# 박완서는 어떤 작가인가요?`)에 일상 장면 묘사 4가지 특징 + 대표작 4묶음(《꼴찌에게 보내는 갈채》 1977, 《엄마의 말뚝》 1980~1981, 《나는 왜 작은 일에만 분개하는가》 1990, 《그 많던 싱아는 누가 다 먹었을까》 1992, 《친절한 복희씨》 2007, 《못 가본 길이 더 아름답다》 2010, 《기나긴 하루》 2012 유고집, 출간 연도 웹 검색 검증) 부가. 카드 2(`# 왜 박완서의 작품과 산문에서 배우나요?`)에 별도 교본 아님 안내와 한국 일상 결 설명 통합(전체 8카드 유지). 카드 3 번호 목록화, 카드 4에 몸의 감각 일상 예시 1쌍 부가.
  - `pages/sections/writing-masters/lee-odeok-korean-writing.md`: 본문 설명의 `~적인` 5건(`형식적인`, `구체적인`, `절대적인`, `노골적인`, `객관적인`)을 쉬운 우리말로 교체.
  - `pages/sections/writing-masters/hemingway-iceberg.md`: `그려지는` -> `펼쳐지는`, `~적인` 3건 윤문.
  - `pages/sections/writing-masters.md`: `정식 출간본을 통해` -> `정식 출간본으로`.
- 검증 증적:
  - `python3 scripts/build.py`: exit 0 (268 pages, 132 assets, 268 routes).
  - `python3 scripts/audit_prompts.py --strict`: exit 0 (268 markdown pages, 122 images, 오류 0, 경고 0).
  - `python3 -m unittest discover -s tests -p "test_*.py"`: exit 0 (`Ran 112 tests in 24.728s`, `OK (skipped=5)`).
- 미수행: 브라우저 검증 (사용자 리뷰 중 중단 요청 유지), `git commit` / `git push`.

### 은유 작가 편 2카드 스타일 보강 (2026-12-26)

- 변경 (`pages/sections/writing-masters/eunyu-writing-frontline.md`):
  - `humanize-korean` 윤문 적용 및 사실 교정(`《쓰기의 말들》` 2017 -> 2016, `《글쓰기의 최전선》` 2015 초판·2022 개정판, `《은유의 글쓰기 상담소》` 2023, `《있지만 없는 아이들》` 2021, `《생업》` 2026 웹 검색 검증). 후속 재윤문으로 완료형 중복(`열어 왔고 ~ 기록해 왔습니다`), `'작가'` 중복, AI 요약체(`~단계를 넘어`, `~를 지향합니다`, `큰 울림을 주지요`, `~에 강하다면 ~에 강합니다`), `'담은'` 3회 반복, 외래어(`피드백`)·한자어(`서적`) 정리(패턴 스캔 0건, 재빌드 및 엄격 감사 exit 0).
  - 카드 1(`# 은유 작가는 어떤 작가인가요?`): 본명·출생(김지영, 1971년생), 비전공·서른다섯 무렵 출발, 수유너머R·가장자리, 《한겨레》·《시사IN》 연재 + 핵심 글쓰기 철학 3가지 + 분야별 대표 저서 3갈래(글쓰기론·인터뷰/르포·일상/독서 에세이).
  - 카드 2(`# 글쓰기의 최전선이라는 책을 선택한 이유는?`): 기존 핵심 문장 + 4가지 수업 방식(키워드 글쓰기·시 낭독과 베껴 쓰기·합평과 인터뷰·추천 도서 목록) + 기존 `🌏` 카드의 AI 시대 글쓰기 설명 통합(전체 8카드 유지).
  - 카드 3 번호 목록화, 카드 4에 '일과 휴식' 큰 주제형 vs 내 경험형 비교 1쌍 부가, 카드 5~8 원본 유지.
- 검증 증적:
  - `python3 scripts/build.py`: exit 0 (268 pages, 132 assets, 268 routes).
  - `python3 scripts/audit_prompts.py --strict`: exit 0 (268 markdown pages, 122 images, 오류 0, 경고 0).
  - `python3 -m unittest discover -s tests -p "test_*.py"`: exit 0 (`Ran 112 tests in 24.328s`, `OK (skipped=5)`).
- 미수행: 브라우저 검증 (사용자 리뷰 중 중단 요청 유지), `git commit` / `git push`.

### 에이전트 정책 규칙 업데이트: 신규·수정 페이지 `humanize-korean` 윤문 의무화 (2026-12-26)

- 사용자 승인("진행")에 따라 반영:
  - `AGENTS.md`: 2장 필수 레이지 로딩 매핑 표(`Markdown 콘텐츠 (페이지 생성·수정)`)에 `humanize-korean` 스킬 추가, 7장 필수 정책에 `한글 문장 윤문 의무 (humanize-korean)` 신설.
  - `docs/content-guidelines.md`: 4장 `한국어 문장 윤문 규칙 (humanize-korean 필수)` 신설.
- 검증 증적:
  - `git diff -- AGENTS.md docs/content-guidelines.md`: 2 files changed, +11/-1.
  - `python3 scripts/build.py`: exit 0 (268 pages, 132 assets, 268 routes).
  - `python3 scripts/audit_prompts.py --strict`: exit 0 (268 markdown pages, 122 images, 오류 0, 경고 0).
- 미수행: 브라우저 검증 (사용자 리뷰 중 중단 요청 유지), `git commit` / `git push`.

### 거장 4편 추가: 스티븐 킹·조지 오웰·유시민·정철 카피라이터 (2026-12-26)

- 신규 생성 (4편, 전 파일 8카드·`1카드=1 #`·`humanize-korean` 윤문 및 출간 연도 웹 검색 검증 완료):
  1. `pages/sections/writing-masters/stephen-king-on-writing.md` (`스티븐 킹: 초안 10% 덜어내기`, order 253)
  2. `pages/sections/writing-masters/george-orwell-clear-writing.md` (`조지 오웰: 명료한 글쓰기 6가지 규칙`, order 254)
  3. `pages/sections/writing-masters/ryu-simin-writing-lecture.md` (`유시민: 글쓰기 특강`, order 255)
  4. `pages/sections/writing-masters/jeong-cheol-copybook.md` (`정철 카피라이터: 카피책`, order 256, 조선 송강 정철과 구분 및 카피라이터 정체성 명시)
- 수정 동기화 (3개): `data/navigation.json` (`writing-masters` 총 10편: 해외 4 + 한국 6), `data/page-registry.json` (`order: 253~256`), `pages/sections/writing-masters.md` (허브 거장 목록 10명 반영).
- 검증 증적:
  - `humanize-korean` 및 스타일 규칙 스캔: 4개 신규 파일 모두 `**`·`U+2014`·`퇴고`·완료형(`~해 왔`)·`I-1`·`C-11` 실제 위반 0건, 전 파일 8카드·1배지.
  - `python3 scripts/build.py`: exit 0 (272 pages, 132 assets, 272 routes).
  - `python3 scripts/audit_prompts.py --strict`: exit 0 (272 markdown pages, 122 images, 오류 0, 경고 0).
  - `python3 -m unittest discover -s tests -p "test_*.py"`: exit 0 (`Ran 112 tests in 24.779s`, `OK (skipped=5)`).
- 미수행: 브라우저 검증 (사용자 리뷰 중 중단 요청 유지), `git commit` / `git push`.

### 유시민 편 쉽고 간결한 단문·설명력 및 이오덕 편 연결 보강 (2026-12-26)

- 변경 (`pages/sections/writing-masters/ryu-simin-writing-lecture.md`):
  - 카드 1: 쉽고 간결한 단문·어려운 전문 지식을 쉽게 풀어 쓰는 설명력 중심의 4가지 특징 반영, 《유시민의 글쓰기 특강》 내 [이오덕: 우리글 바로 쓰기](/writing-masters/lee-odeok-korean-writing/) 추천 연결, 대표작에 《유시민의 공감필법》(2016)·《유럽 도시 기행》(2019~) 추가(출간 연도 웹 검색 검증).
  - 카드 2·4·5: 어려운 개념을 쉬운 단문으로 풀기 항목, 인플레이션 개념 설명 전후 예시 1쌍, 대표 프롬프트 5번 진단 항목 추가.
- 검증 증적:
  - `humanize-korean` 패턴 스캔: 위반 0건, 8카드·1배지.
  - `python3 scripts/build.py`: exit 0 (272 pages, 132 assets, 272 routes).
  - `python3 scripts/audit_prompts.py --strict`: exit 0 (272 markdown pages, 122 images, 오류 0, 경고 0).
  - `python3 -m unittest discover -s tests -p "test_*.py"`: exit 0 (`Ran 112 tests in 24.660s`, `OK (skipped=5)`).
- 미수행: 브라우저 검증 (사용자 리뷰 중 중단 요청 유지), `git commit` / `git push`.

### 2차 확장 (2편): 다산 정약용·강원국 추가 및 한국 거장 역대순 정렬 (2026-12-26)

- 신규 생성 (2편, 각 8카드·`1카드=1 #`·`humanize-korean` 윤문 및 사실 웹 검색 검증 완료):
  1. `pages/sections/writing-masters/jeong-yakyong-choseo.md` (`정약용: 초서(抄書) 글쓰기`, order 257, `신유사옥(辛酉邪獄)` 한자 병기, 강진 유배 18년·3박자 독서법·1표 2서, 필사 vs 초서·기준(저울)·발췌와 내 생각 분리(표절 예방)·오늘 바로 해 보는 4단계 루틴 반영)
  2. `pages/sections/writing-masters/kang-wonguk-practical-writing.md` (`강원국: 말하듯 쓰는 실무 글쓰기`, order 258, 대우그룹·청와대 연설비서관실 경력, 대표작 4권 출간 연도 검증, 유시민 논증 편과 대비되는 직장 보고서·발표 실무 소통 중심)
- 수정 동기화 (4개):
  - `data/navigation.json`: 한국 거장 8편을 출생 연도 역대순(`정약용 1762` -> `이태준 1904` -> `이오덕 1925` -> `박완서 1931` -> `유시민 1959` -> `정철 카피라이터 1961` -> `강원국 1962` -> `은유 작가 1971`)으로 정렬.
  - `data/page-registry.json`: `order: 257~258` 등록(총 274 pages).
  - `pages/sections/writing-masters.md`: 허브 거장 12명 목록 및 `## 고민별 바로 가기` 섹션 추가.
  - `docs/writing-masters-roadmap.md`: 역대순 로드맵 저장 및 다산 정약용·강원국 `반영 완료` 갱신.
- 검증 증적:
  - `humanize-korean` 및 스타일 규칙 스캔: 2개 신규 파일 모두 위반 0건, 8카드·1배지.
  - `python3 scripts/build.py`: exit 0 (274 pages, 132 assets, 274 routes).
  - `python3 scripts/audit_prompts.py --strict`: exit 0 (274 markdown pages, 122 images, 오류 0, 경고 0).
  - `python3 -m unittest discover -s tests -p "test_*.py"`: exit 0 (`Ran 112 tests in 26.840s`, `OK (skipped=5)`).
- 미수행: 브라우저 검증 (사용자 리뷰 중 중단 요청 유지), `git commit` / `git push` (별도 지시 대기).

### 전 12편 프롬프트 자급자족(Self-Contained) 고도화 (2026-12-26)

- 배경: 경량·미학습 AI 모델에 작가·책 이름만 건네면 규칙을 오해하거나 개념 설명만 늘어놓을 위험을 제거하기 위해 전 12편 프롬프트 전수 점검.
- 점검 및 수정 (9편 보강, 기존 자급자족 완료 3편 `이태준`·`박완서`·`은유 작가` 유지):
  - `vonnegut-story-rules.md`: `[점검 기준: 8가지 이야기 규칙]` 프롬프트 내 직접 명시, 블록 2·3 작가명 의존 제거.
  - `hemingway-iceberg.md`: 빙산 이론 기준(행동·사물·여백·설명 덜어내기) 직접 명시, 이론 설명 생략 조건 추가.
  - `stephen-king-on-writing.md`: 10% 감량·부사/동사·한 생각 한 문단 기준 직접 명시.
  - `george-orwell-clear-writing.md`: 1~6번 규칙(6번 예외 원칙 포함) 전체 프롬프트 내 직접 명시, 블록 2 작가명 의존 제거.
  - `jeong-yakyong-choseo.md`: `[작업 규칙]`(전체 요약 금지·원문 발췌와 내 생각 절대 분리·예외 상자 분리·개념 설명 생략) 및 블록 2 재배열·연결 질문 규칙 명시.
  - `lee-odeok-korean-writing.md`: `[영역별 점검 기준]` 5개 영역(일본말투 `~향`, 이중·억지 피동 `~되어지는·끓여지는`, 한자말·명사, 긴 문장, 과잉 높임·사물 존대 `'500원이세요'·'~하실게요'`) 프롬프트 내 직접 명시.
  - `ryu-simin-writing-lecture.md`, `jeong-cheol-copybook.md`, `kang-wonguk-practical-writing.md`: 책·작가명 의존 문장을 구체 기준 문장으로 치환 및 이론 설명 생략 조건 명시.
- 검증 증적:
  - 사용자 피드백 반영: 9편 첫 줄에 거장·책 이름표(다산 초서법·보니것 8가지 규칙·조지 오웰 6가지 규칙·이오덕 《우리글 바로 쓰기》 등)를 복원하면서 하단 `[작업 규칙]`/`[점검 기준]`/`[영역별 점검 기준]` 블록과 이론 설명 생략 조건을 병행 유지(상위 모델 맥락 활성화 + 경량 모델 일관성 동시 확보).
  - `python3 scripts/build.py`: exit 0 (274 pages, 132 assets, 274 routes).
  - `python3 scripts/audit_prompts.py --strict`: exit 0 (274 markdown pages, 122 images, 오류 0, 경고 0).
  - `python3 -m unittest discover -s tests -p "test_*.py"`: exit 0 (`Ran 112 tests in 26.974s`, `OK (skipped=5)`).
- 미수행: 브라우저 검증 (사용자 리뷰 중 중단 요청 유지), `git commit` / `git push` (별도 지시 대기).

### 김훈 작가 편 추가 및 한국 거장 역대순 반영 (2026-12-26)

- 신규 생성 (1편, 8카드·`1카드=1 #`·`humanize-korean` 윤문 및 사실 웹 검색 검증 완료):
  - `pages/sections/writing-masters/kim-hoon-fact-prose.md` (`김훈: 형용사 빼고 사실로 쓰는 문장`, order 259, 1948년 서울 출생·한국일보 기자·연필 원고지 집필, 작품 세계 4축·대표작 6편《자전거 여행》 2000·《칼의 노래》 2001·《밥벌이의 지겨움》 2003·《남한산성》 2007·《라면을 끓이며》 2015·《하얼빈》 2022, 별도 교본 아님·문체 모방 금지 명시, 왜 형용사를 빼는가 3가지 + 문장의 4가지 구조적 특징(추상의 물질화·조사 '은/는'과 '이/가'·단호한 끝맺음), 4가지 연습법, `.lesson-table` 전후 비교표 5행, 이름표+구체 기준 병행 프롬프트, 문장 다듬기 `빚어낸다는 평가를 받습니다`·`본받아` 반영).
- 수정 동기화 (5개):
  - `pages/sections/writing-masters/park-wansuh-everyday-detail.md`: 어색한 `태도를 빌려` -> `태도를 본받아` 함께 정리.
  - `data/navigation.json`: 한국 거장 9편 역대순(`정약용 -> 이태준 -> 이오덕 -> 박완서 -> 김훈 -> 유시민 -> 정철 카피라이터 -> 강원국 -> 은유 작가`).
  - `data/page-registry.json`: `order: 259` 등록(총 275 pages).
  - `pages/sections/writing-masters.md`, `docs/writing-masters-roadmap.md` 동기화.
- 검증 증적:
  - `humanize-korean` 패턴 스캔: 위반 0건, 8카드·1배지.
  - `dist/writing-masters/kim-hoon-fact-prose/index.html` 내 `<table class="lesson-table">` 정상 렌더링 확인.
  - `python3 scripts/build.py`: exit 0 (275 pages, 132 assets, 275 routes).
  - `python3 scripts/audit_prompts.py --strict`: exit 0 (275 markdown pages, 122 images, 오류 0, 경고 0).
  - `python3 -m unittest discover -s tests -p "test_*.py"`: exit 0 (`Ran 112 tests in 25.439s`, `OK (skipped=5)`).
- 미수행: 브라우저 검증 (사용자 리뷰 중 중단 요청 유지), `git commit` / `git push` (별도 지시 대기).

### 한국 선조 3편 추가 (서간 논변·이덕무·추사 김정희) 및 사이드바 3그룹 승격 (2026-12-26)

- 신규 생성 (3편, 각 8카드·`1카드=1 #`·핵심 개념/한자어 한자 병기·이름표+구체 규칙 병행 프롬프트·`humanize-korean` 윤문 및 사실 웹 검색 검증 완료):
  1. `pages/sections/writing-masters/joseon-letter-debate.md` (`조선 선비들의 서간 논변: 질문과 반례 검증`, order 260, 이황·기대승 1559~1566 사단칠정(四端七情)·이이·성혼 1572~ 인심도심(人心道心) 서간 논변, AI 동조 편향·환각 검증)
  2. `pages/sections/writing-masters/lee-deokmu-imokgusimseo.md` (`이덕무: 이목구심서(耳目口心書)와 초미세 메모`, order 261, 청장관(靑莊館) 이덕무 1741~1793·간서치(看書痴)·질서(疾書)·소품(小品)·《청장관전서》·《이목구심서》·《사소절》, 귀·눈·입·마음 4칸 메모법)
  3. `pages/sections/writing-masters/kim-jeonghui-debate-letter.md` (`추사 김정희: 품격 있는 반론과 지음(知音)의 편지`, order 262, 추사 김정희 1786~1856·실사구시(實事求是)·《세한도》 1844·백파스님 `<백파망증15조>`/백파율사비·초의선사 40년 지음 서간)
- 수정 동기화 (4개):
  - `data/navigation.json`: `writing-masters` 16편을 3그룹(`🌍 해외 거장 · 구조와 장면` 4편 / `📜 선조 · 고전의 지혜` 4편 역대순 / `🇰🇷 한국 현대 · 문장과 실천` 8편 역대순)으로 승격 정리.
  - `data/page-registry.json`: `order: 260~262` 등록(총 278 pages).
  - `pages/sections/writing-masters.md`: 허브 16명 목록, `## 선조들의 지혜로 AI 글쓰기 보완하기` 4행 요약 표(`.lesson-table`), `## 고민별 바로 가기` 갱신.
  - `docs/writing-masters-roadmap.md`: 한국 선조 5부작(완료 4 + 박지원 1) 및 총 16명 완료 상태 동기화.
- 검증 증적:
  - `humanize-korean` 패턴 스캔: 3개 신규 파일 모두 실제 위반 0건, 각 8카드·1배지.
  - `dist/writing-masters/index.html` 허브 요약 표(`.lesson-table`) 정상 렌더링 확인.
  - `python3 scripts/build.py`: exit 0 (278 pages, 132 assets, 278 routes).
  - `python3 scripts/audit_prompts.py --strict`: exit 0 (278 markdown pages, 122 images, 오류 0, 경고 0).
  - `python3 -m unittest discover -s tests -p "test_*.py"`: exit 0 (`Ran 112 tests in 26.869s`, `OK (skipped=5)`).
- 미수행: 브라우저 검증 (사용자 리뷰 중 중단 요청 유지), `git commit` / `git push` (별도 지시 대기).

### 사명대사 연계 콘텐츠 3편 추가 (거장 글쓰기·프롬프트 한 스푼·협상 리허설 코치) (2026-12-26)

- 신규 생성 (3편, 전 파일 `static-prompt`·역사적 사실(1604~1605년 일본 사행·후시미성 도쿠가와 이에야스 회담·조선인 포로 3,000여 명 송환·1607년 조선통신사 물꼬) 및 전승 시 문답(`石上難生草~` ↔ `我本靑山鶴~`) 정사/야사 구분 수록·`humanize-korean` 윤문 완료):
  1. `pages/sections/writing-masters/samyeong-daesa-reframing.md` (`사명대사: 불리한 판을 뒤집는 품격 있는 응수`, order 263, 8카드 구조)
  2. `pages/sections/prompt-snippets/frame-reversal-reply.md` (`프레임 역전 응수: 압박·도발에 품격 있게 선 긋기`, order 264, `📣 설득 & 말하기·쓰기 공식` 그룹)
  3. `pages/sections/ai-assistant/negotiation-rehearsal-coach.md` (`기싸움·압박 협상 리허설 코치`, order 265, ChatGPT/Claude Projects·Gemini Skills 상시 지침서)
- 수정 동기화 (5개):
  - `data/navigation.json`: 3개 항목 추가 (`writing-masters` 선조 그룹 역대순 2번 위치, `prompt-snippets` 설득 공식 그룹, `ai-assistant` 말미).
  - `data/page-registry.json`: `order: 263~265` 등록(총 281 pages, 3중 title/description 동기화).
  - `pages/sections/writing-masters.md`, `pages/sections/prompt-snippets.md`, `docs/writing-masters-roadmap.md` 동기화.
- 독립 검증 및 재검증 루프 (`6157c70c-4332-4faf-a9c3-9bdab8379cd7`):
  - 1차 검증 `FAIL`: `samyeong-daesa-reframing.md` 118행 자유 입력 칩 내부 `/`가 드롭다운 구분자로 오파싱된 결함 1건 + `humanize-korean` C-11 연결어미 쉼표 2건 지적.
  - 수정 반영 후 재빌드 및 재검증 결과 `Independent Higher-Tier PASS` (`data-type="text"` 자유 입력 칩 정상 렌더링 확인).
- 검증 증적:
  - `python3 scripts/build.py`: exit 0 (281 pages, 132 assets, 281 routes).
  - `python3 scripts/audit_prompts.py --strict`: exit 0 (281 markdown pages, 122 images, 오류 0, 경고 0).
  - `python3 -m unittest discover -s tests -p "test_*.py"`: exit 0 (`Ran 112 tests in 27.845s`, `OK (skipped=5)`).
- 미수행: 브라우저 자동 검증 (사용자 요청으로 중단, 로컬 프리뷰 서버 `http://localhost:8765` 유지로 직접 확인 지원), `git commit` / `git push` (별도 지시 대기).
- `[차기 참고 메모]`: `docs/writing-masters-roadmap.md` 10·12·75행의 기존 소제목 표현(`한국 선조 5부작`)은 사명대사 편 추가로 총 6항목이 되었으므로 차기 로드맵 정리 시 갱신 권장.

### `writing-masters` 7개 파일 3인칭 대명사(`그는`·`그의`·`그가`) 일괄 교정 (2026-12-26)

- 사용자 피드백 및 승인("전부 수정해")에 따라 `pages/sections/writing-masters/` 전체 7개 파일 9곳의 번역투 3인칭 대명사를 자연스러운 우리말(명사 복원·주어 생략·구체 주어 치환)로 일괄 교정:
  - `samyeong-daesa-reframing.md` (13행 `그의` -> `사명대사의` + 후속 중복 주어 정리)
  - `george-orwell-clear-writing.md` (11행 `그의 통찰` -> `통찰`)
  - `hemingway-iceberg.md` (33행 `그가` -> `헤밍웨이가`, 53행 `그는 무척 슬펐다` -> `'무척 슬펐다'`)
  - `kim-hoon-fact-prose.md` (65행 `그는` 2건 -> `병사는`)
  - `kim-jeonghui-debate-letter.md` (11행 `그의 진면목` -> `추사의 진면목`)
  - `lee-deokmu-imokgusimseo.md` (11행 `그의 유고` -> `유고`)
  - `vonnegut-story-rules.md` (40행 `그가 바라는 것` -> `응원할 인물이 무엇을 바라고 ~`)
- 검증 증적:
  - `pages/sections/writing-masters/*.md` 3인칭 대명사 패턴 스캔: 0건 (`Total hits: 0`).
  - `python3 scripts/build.py`: exit 0 (281 pages, 132 assets, 281 routes).
  - `python3 scripts/audit_prompts.py --strict`: exit 0 (281 markdown pages, 122 images, 오류 0, 경고 0).

### 정책 문서 업데이트: 인물·소개글 3인칭 대명사(`그는`·`그의`·`그가`) 사용 금지 규칙 반영 (2026-12-26)

- 사용자 명시 승인("2개 파일 작업해")에 따라 반영 (`2 files changed, +2/-1`):
  - `AGENTS.md` (7장 `한글 문장 윤문 의무`): 인물·소개글에서 `그는`·`그의`·`그가`·`그를`·`그녀는` 등 3인칭 대명사 사용 금지 및 주어 생략·이름/역할/구체적 명사 대체 원칙 명시.
  - `docs/content-guidelines.md` (4장 `한국어 문장 윤문 규칙`): `인물·소개글 3인칭 대명사 금지` 항목 신설.
- 검증 증적:
  - `git diff --stat -- AGENTS.md docs/content-guidelines.md`: 2 files changed, +2/-1.
  - `python3 scripts/build.py`: exit 0 (281 pages, 132 assets, 281 routes).
  - `python3 scripts/audit_prompts.py --strict`: exit 0 (281 markdown pages, 122 images, 오류 0, 경고 0).

### 방안 A 반영: 기존 3편 프롬프트 보강(안설·용어 합의·사간원 레드티밍) + 소크라테스 산파술 튜터 신규 추가 (2026-12-26)

- 보강 (기존 3편, 3인칭 대명사 0건·`humanize-korean` 윤문 준수):
  1. `pages/sections/writing-masters/jeong-yakyong-choseo.md`: `안설(按說)` 설명 보강, 리서치 분석 추가 프롬프트(`다산의 초서·안설(按說) 방식으로 방대한 자료 분석하기`) 1블록 추가, 82행 자유 입력 칩 내부 `/` -> `,` 교정.
  2. `pages/sections/writing-masters/joseon-letter-debate.md`: 사단칠정 서신 토론식 연쇄 질문 프롬프트(`핵심 용어 3가지 정의부터 합의하며 이어 가는 서신 토론`) 1블록 추가.
  3. `pages/sections/prompt-snippets/ai-sycophancy-check.md`: 조선시대 경연(經筵)·사간원(司諫院) 직언 제도 해설 + `조선 사간원 대사간 방식의 기획안 직언 검토 (레드티밍)` 추가 프롬프트(환각 방지 `'확인 필요'`·사극 말투 금지 포함) 및 `source` 보강.
- 신규 생성 (1편) 및 데이터 동기화 (2개):
  - `pages/sections/ai-assistant/socratic-maieutics-tutor.md` (`소크라테스 산파술 학습 튜터`, order 266, `Active Recall 코치` 역할 분담 안내, 무한 문답 탈출구 2회 막힘/힌트·5~6턴 요약·현대어 대화체 포함).
  - `data/navigation.json`, `data/page-registry.json` (총 282 pages, 3-way 동기화).
- 독립 검증 및 재검증 루프 (`54765149-408f-411c-94fb-3c6be7463d43`):
  - 1차 검증 `FAIL`: `jeong-yakyong-choseo.md` 신규 블록의 `[기준 발췌]`·`[안설(按說)]`·`[예외 기록]` 대괄호 입력 칩 오파싱 + 신규 문장 S1 3건 지적.
  - 콜론 표기(`1. 기준 발췌:` 등) 전환 및 S1 3건 해소 후 재빌드·재검증 결과 `Independent Higher-Tier PASS`.
- 검증 증적:
  - `python3 scripts/build.py`: exit 0 (282 pages, 132 assets, 282 routes).
  - `python3 scripts/audit_prompts.py --strict`: exit 0 (282 markdown pages, 122 images, 오류 0, 경고 0).
  - `python3 -m unittest discover -s tests -p "test_*.py"`: exit 0 (`Ran 112 tests in 28.997s`, `OK (skipped=5)`).
- 미수행: 브라우저 자동 검증 (사용자 직접 확인 유지, 로컬 프리뷰 `http://localhost:8765`), `git commit` / `git push` (별도 지시 대기).
- `[차기 참고 메모]`: `jeong-yakyong-choseo.md` 기존 대표 프롬프트 L84의 `[원문 발췌·출처(제목·자료 번호)]`, `[내 생각 채울 칸(동의·반박·현장 사례)]` 인라인 대괄호 칩 파싱은 차기 정비 시 확인 권장.

### 사간원 레드티밍 독립 페이지 신설 및 `안설(按說)` 상세 설명 보충 (2026-12-26)

- 사용자 피드백 및 선택 반영:
  - 신규 생성 (`pages/sections/prompt-snippets/saganwon-red-teaming.md`, `order: 267`, `🔍 검토 & 문제 찾기`): 조선시대 경연(經筵)·사간원(司諫院)·대사간(간쟁·봉박·언로 보호) 해설 + 실전 예제 2종 + 바로 붙여 쓰는 한 줄/대표/추가(삼사 3각 검증·봉박 심사) 프롬프트 구성.
  - 분리·동기화: `ai-sycophancy-check.md`에서 사간원 블록 제거 및 상호 링크 연결, `data/navigation.json`·`data/page-registry.json`(총 283 pages)·`pages/sections/prompt-snippets.md` 동기화.
  - 보충 설명: `pages/sections/writing-masters/jeong-yakyong-choseo.md`에 `## 안설(按說) 방식이란 무엇인가요?` 상세 해설 추가.
- 검증 증적:
  - 독립 상위 검증(`54765149-408f-411c-94fb-3c6be7463d43`): **PASS** (3인칭 대명사·볼드·S1·인라인 칩 오파싱 0건, 독립 `prompt-item__source` 확인).
  - `python3 scripts/build.py`: exit 0 (283 pages, 132 assets, 283 routes).
  - `python3 scripts/audit_prompts.py --strict`: exit 0 (283 markdown pages, 122 images, 오류 0, 경고 0).
  - `python3 -m unittest discover -s tests -p "test_*.py"`: exit 0 (`Ran 112 tests in 27.822s`, `OK (skipped=5)`).

### 4개 페이지 읽기 쉬운 연결·부연설명 보강 (2026-12-26)

- 사용자 피드백 및 승인("진행")에 따라 역사 설명 외에 "왜 이 페이지의 연장선에서 이걸 넣었는지·원래 어떤 쓰임인지" 쉬운 일상 문장으로 부연설명 보강 (신규 보강 구간 3인칭 대명사·볼드·S1 0건):
  - `pages/sections/writing-masters/joseon-letter-debate.md`: `## 글쓰기 전부터 개념 뜻을 맞춰 두는 서신 토론` 연결 문단 추가.
  - `pages/sections/writing-masters/jeong-yakyong-choseo.md`: `## 왜 초서 글쓰기 연장선에서 '안설(按說)'을 함께 보나요?`로 보완해 초서-안설의 실무 연결 설명 강화.
  - `pages/sections/prompt-snippets/saganwon-red-teaming.md`: 도입부에 `AI 동조 경계` 연장선 안내 추가 + 추가 프롬프트 2종(`삼사 3각 검증`, `봉박 최종 점검`) 앞에 각각 `##` 소제목과 쉬운 연결 설명 추가.
  - `pages/sections/ai-assistant/socratic-maieutics-tutor.md`: 도입부에 산파술의 일상 원리 및 `Active Recall 코치`와의 연장선 안내 보강.
  - 추가 분리(독립 카드화): `jeong-yakyong-choseo.md`(`안설`), `joseon-letter-debate.md`(`서신 토론`), `saganwon-red-teaming.md`(`삼사 3각 교차 검증`, `봉박 최종 점검`)을 각각 `---` + `#` 독립 `.practice-step-card`로 분리 (카드 수 9 / 9 / 8 확인).
- 검증 증적:
  - `python3 scripts/build.py`: exit 0 (283 pages, 132 assets, 283 routes).
  - `python3 scripts/audit_prompts.py --strict`: exit 0 (283 markdown pages, 122 images, 오류 0, 경고 0).

### `다산 안설(按說) 리서치` 독립 페이지 신설 및 정약용 논문 비교 표 추가 (2026-12-26)

- 사용자 피드백 및 승인("진행")에 따라 반영:
  - 보강 (`pages/sections/writing-masters/jeong-yakyong-choseo.md`): 독립 안설 카드에 다산의 기록 단계 ↔ 현대 학술 논문·보고서 구조 1:1 비교 표 추가 및 신규 `anseol-research-analysis` 상호 링크 연결.
  - 신규 생성 (`pages/sections/prompt-snippets/anseol-research-analysis.md`, `order: 268`, `🔍 검토 & 문제 찾기`): 총 8개 독립 카드, 논문 비교 표, 바로 붙여 쓰는 한 줄 / 대표(논문·보고서 1편 정밀 분석) / 교차 안설 비교표 / 논문형 1장 리서치 노트 구성.
  - 동기화: `data/navigation.json`, `data/page-registry.json` (총 284 pages), `pages/sections/prompt-snippets.md`.
- 검증 증적:
  - 독립 상위 검증(`54765149-408f-411c-94fb-3c6be7463d43`): **PASS** (3인칭 대명사·볼드·S1·인라인 칩 오파싱 0건, 독립 카드 및 독립 `prompt-item__source` 확인).
  - `python3 scripts/build.py`: exit 0 (284 pages, 132 assets, 284 routes).
  - `python3 scripts/audit_prompts.py --strict`: exit 0 (284 markdown pages, 122 images, 오류 0, 경고 0).
  - `python3 -m unittest discover -s tests -p "test_*.py"`: exit 0 (`Ran 112 tests in 28.753s`, `OK (skipped=5)`).
- `[차기 참고 메모]`: `saganwon-red-teaming.md` Card 1의 도입부(L10)와 말미(L25)에서 "AI 동조 편향으로 단점을 슬쩍 넘기기 쉽다"는 취지가 한 번 겹쳐 차기 문장 다듬기 시 압축 참고.

### `1카드 = 1배지` 레이아웃 분리 및 정약용 메뉴·제목 통일 (2026-12-26)

- 사용자 스크린샷·피드백 및 승인("진행")에 따라 반영 (총 11개 파일):
  - `1카드 = 1배지` 분리 (3개 파일): `anseol-research-analysis.md`, `saganwon-red-teaming.md`, `frame-reversal-reply.md`에서 `# 📌 상황별 실전 예제`와 `# 언제 사용하나요?` 앞에 각각 `---` 경계선 추가 (중복 배지 카드 0건 확인).
  - 정약용 제목 3중 동기화 및 링크 통일 (`정약용: 초서(抄書) 글쓰기` -> `정약용: 초서(抄書) 글쓰기 및 안설(按說)`): `data/navigation.json`, `data/page-registry.json`, `jeong-yakyong-choseo.md`, `writing-masters.md`, `anseol-research-analysis.md`(조사 `를` -> `을` 함께 교정), `joseon-letter-debate.md`, `kang-wonguk-practical-writing.md`, `lee-deokmu-imokgusimseo.md`, `docs/writing-masters-roadmap.md`.
- 검증 증적:
  - `1카드 = 1배지` 전수 스캔: 중복 배지 0건 (`Total multi-badge cards: 0`).
  - `python3 scripts/build.py`: exit 0 (284 pages, 132 assets, 284 routes).
  - `python3 scripts/audit_prompts.py --strict`: exit 0 (284 markdown pages, 122 images, 오류 0, 경고 0).

### 정약용 편 소개 문구(`description`) 및 허브 요약에 안설(按說) 반영 (2026-12-26)

- 사용자 피드백 및 승인("수정")에 따라 반영 (4개 파일):
  - 3중 `description` 동기화 (`jeong-yakyong-choseo.md`, `data/navigation.json`, `data/page-registry.json`): `목적을 먼저 세우고 방대한 자료에서 핵심만 가려 뽑는 초서와 원문 아래 내 의견을 따로 붙여 쓰는 안설(按說) 글쓰기를 익힙니다.`
  - 허브 요약 보강 (`pages/sections/writing-masters.md`): 선조 비교표(`정약용 (초서·안설)`) 및 고민별 바로 가기 문구에 원문·해석 분리 내용 반영.
- 검증 증적:
  - `python3 scripts/build.py`: exit 0 (284 pages, 132 assets, 284 routes).
  - `python3 scripts/audit_prompts.py --strict`: exit 0 (284 markdown pages, 122 images, 오류 0, 경고 0).

### `joseon-letter-debate.md` 추가 프롬프트 보충설명 추가 (2026-12-26)

- 사용자 피드백 및 승인("진행")에 따라 반영:
  - `pages/sections/writing-masters/joseon-letter-debate.md`: `# 추가 프롬프트` 바로 아래(프롬프트 박스 위)에 2차 반론 왕복 점검 취지와 사용법을 담은 안내 문단 2개 추가.
- 검증 증적:
  - `python3 scripts/build.py`: exit 0 (284 pages, 132 assets, 284 routes).
  - `python3 scripts/audit_prompts.py --strict`: exit 0 (284 markdown pages, 122 images, 오류 0, 경고 0).

### `frame-reversal-reply` 어색한 나이 수식 제거 및 2편 제목 축약·동기화 (2026-12-26)

- 사용자 피드백 및 승인("전부 진행")에 따라 반영 (8개 파일):
  - `pages/sections/prompt-snippets/frame-reversal-reply.md`: `예순하나의 사명대사 유정(惟政)을` -> `사명대사 유정(惟政)을` (번역투 관형격 제거).
  - 안설 리서치 제목 축약 (`다산 안설(按說) 리서치: 원문과 AI 해석 분리하기`): `anseol-research-analysis.md`, `navigation.json`, `page-registry.json`, `jeong-yakyong-choseo.md` 교차 링크 동기화.
  - 사간원 페이지 제목 축약 (`사간원 직언: 칭찬 빼고 기획안 허점 찾기`): `saganwon-red-teaming.md`, `navigation.json`, `page-registry.json`, `ai-sycophancy-check.md`, `anseol-research-analysis.md`, `prompt-snippets.md` 교차 링크 동기화.
- 검증 증적:
  - 구 제목·구 문구 잔존 검색(`grep`): 0건.
  - `python3 scripts/build.py`: exit 0 (284 pages, 132 assets, 284 routes).
  - `python3 scripts/audit_prompts.py --strict`: exit 0 (284 markdown pages, 122 images, 오류 0, 경고 0).

### `프롬프트 한 스푼` 99개 메뉴 10그룹 재분류 및 스타일 2 타이틀 일괄 개편 (2026-12-26)

- 1단계 검토표 아티팩트(`prompt-snippets-reorg-plan.md`) 승인(`Proceed`)에 따라 2단계 실행:
  - `data/navigation.json`: `prompt-snippets` 99개 항목을 10개 균형 그룹(`8, 10, 7, 10, 10, 12, 11, 12, 13, 6`)으로 재배치 및 77개 `label` 갱신 (URL 변경 0건).
  - `data/page-registry.json` & `pages/sections/prompt-snippets/*.md`: 77개 `title` 3중 동기화.
  - 전체 교차 링크 동기화(`pages/**/*.md`): 정확 일치 구 제목 링크 252건 갱신 및 후행 한국어 조사 12건 자동 교정.
  - `pages/sections/prompt-snippets.md`: `목적별 프롬프트 가이드맵 (10개 분류)` 개편 및 신규 구간 `humanize-korean` 준수.
- 검증 증적:
  - `python3 scripts/build.py`: exit 0 (284 pages, 132 assets, 284 routes).
  - `python3 scripts/audit_prompts.py --strict`: exit 0 (284 markdown pages, 122 images, 오류 0, 경고 0).
  - `python3 -m unittest discover -s tests -p "test_*.py"`: exit 0 (`Ran 112 tests in 30.513s`, `OK (skipped=5)`).
  - 독립 상위 검증(`b35e52d3-b951-4b45-931c-f6d2d45438cb`, `research`/`pro`): 구조·3중 동기화·조사 104/104·내부 링크·`dist/` 렌더링 전원 일치 확인. 단, 승인표 내 글자 수 오계산으로 6개 타이틀이 공백 포함 19~20자(`5 Whys · 5번 물어 원인 찾기` 등)이며 `prompt-snippets.md` 미수정 상단부 기존 C-11 쉼표 7건이 남아 엄격 기준 `FAIL` 판정(사용자 확인 후 필요 시 추가 정리 예정).

### `프롬프트 한 스푼` 29편 끝 괄호(한국 고전·풀네임 인물·핵심 기법) 보강 및 허브 윤문 (2026-12-26)

- 사용자 승인("1번하고 2. 나머지도 출처나 사람을 명시하니 훨씬 더 좋은 듯. 진행해줘")에 따라 반영:
  - 한국 고전 3편 끝 괄호 통일: `프레임 역전 응수 (사명대사)`, `안설 · 원문과 해석 분리 (정약용)`, `기획안 허점 직언 (조선 사간원)`.
  - 핵심 이론·풀네임 인물·기업 출처 26편 추가 보강 (`파인만 기법`, `악마의 변호인`, `제1원리 사고`, `무지의 베일`, `5M1E`, `KJ법`, `TOWS`, `도요타`, `벤저민 그레이엄`, `워런 버핏`, `찰리 멍거`, `나심 탈레브`, `바바라 민토`, `도넬라 메도스`, `일론 머스크`, `오타니 쇼헤이`, `맥킨지`, `마이클 포터`, `피터 센게`, `에드워드 드 보노`, `대니얼 카너먼`, `If-Then`). 99편 전원 공백 포함 20자 이하 달성.
  - 3중 동기화(`navigation.json`, `page-registry.json`, `pages/sections/prompt-snippets/*.md`) + 교차 링크 119건 갱신 + 후행 한국어 조사 10건 자동 교정 + `pages/sections/prompt-snippets.md` 상단 기존 C-11 쉼표 7건 정리.
- 검증 증적:
  - `python3 scripts/build.py`: exit 0 (284 pages, 132 assets, 284 routes).
  - `python3 scripts/audit_prompts.py --strict`: exit 0 (284 markdown pages, 122 images, 오류 0, 경고 0).
  - `python3 -m unittest discover -s tests -p "test_*.py"`: exit 0 (`Ran 112 tests in 26.803s`, `OK (skipped=5)`).
  - 독립 상위 검증(`b35e52d3-b951-4b45-931c-f6d2d45438cb`, `research`/`pro`): **PASS** (99편 전원 `<= 20자`, 3중 동기화 불일치 0건, 조사 125/125 오류 0건, `prompt-snippets.md` C-11 쉼표 0건, 깨진 링크 0건, `dist/` 사이드바 10그룹·99항목 정상 출력 확인).

### `하늘·비·우산 보고 (맥킨지)` 소개 페이지 전면 보강 (2026-12-26)

- 사용자 요청 및 승인("진행")에 따라 `pages/sections/prompt-snippets/sky-rain-umbrella.md` 보강:
  - 카드 1(비하인드 스토리·유명해진 계기: 1980년대 초 맥킨지 일본 지사 사내 암호 유래, 사이토 요시노리 2001·와타나베 겐 2007 대중화) 및 카드 2(보고·AI·메뉴 연결 3관점 + 망하는 보고 3유형 비교표 `.lesson-table`) 신설.
  - 헤딩 `#`/`##` 정규화, 11개 독립 카드(`1카드 = 1배지`) 분리, 추가 프롬프트 2종 보충설명 추가, `[추가 확인 필요]` 오파싱 방지 교정, `humanize-korean` 윤문.
- 검증 증적:
  - `python3 scripts/build.py`: exit 0 (284 pages, 132 assets, 284 routes).
  - `python3 scripts/audit_prompts.py --strict`: exit 0 (284 markdown pages, 122 images, 오류 0, 경고 0).
  - `dist/prompt-snippets/sky-rain-umbrella/index.html`: 11개 카드, `.lesson-table` 1개, 독립 `prompt-item__source`, 칩 6개 정상 렌더링 확인.

### `MECE`·`의미 나무`·`가설 주도`·`빙산 모델` 4편 스토리·예제·표 전면 보강 (2026-12-26)

- 사용자 승인("전부 진행")에 따라 `pages/sections/prompt-snippets/` 4편 보강:
  - `mece-breakdown.md`: 바바라 민토(1963 맥킨지 최초 여성 MBA·'미스' 발음 일화) 스토리 + 3관점 + 잘못된 분류 비교표 + 11개 독립 카드.
  - `semantic-tree.md`: 일론 머스크(2015 Reddit AMA)와 오수벨(1968 유의미 학습)의 정확한 관계 정리 + MECE(가로) vs 의미 나무(세로) 비교 + 3층 표 + 실전 예제 3종 신설 + 9개 독립 카드.
  - `hypothesis-driven.md`: "바다를 다 끓이지 마라"·이선 라시엘(1999) 스토리 + 맥킨지 3부작 시리즈 연결 + 비교표 + 11개 독립 카드.
  - `iceberg-model.md`: MIT 시스템 사고 학파 3인(제이 포레스터 → 피터 센게 → 마이클 굿맨, 도넬라 메도스 연결) 계보 + 4층 표 + 실전 예제 3종 신설 + 9개 독립 카드.
- 검증 증적:
  - `python3 scripts/build.py`: exit 0 (284 pages, 132 assets, 284 routes).
  - `python3 scripts/audit_prompts.py --strict`: exit 0 (284 markdown pages, 122 images, 오류 0, 경고 0).
  - 4편 `dist/` HTML 카드·`.lesson-table`·독립 `source`·C-11 쉼표 0건·3인칭 대명사 0건 확인.


### `프롬프트 한 스푼` 36편 추가 스토리텔링 보강 (누적 41편 완료) 및 `*"..."*` 이탤릭 버그 수정 (2026-12-26)

- 사용자 승인("전부 업데이트하라", "전부 보강해줘") 및 제보(`semantic-tree.md` `*"..."*` 깨짐)에 따라 일괄 반영:
  - **1차 추가 17편 + 기존 5편 교정 (총 22편 배치)**:
    - 시스템 사고 3편(`fixes-that-fail`, `feedback-loops`, `leverage-points`), 행동경제학·심리 5편(`question-substitution`, `anchoring-reset`, `framing-flip`, `self-distancing`, `outside-view-baserate`), 창의·발상 4편(`lateral-thinking`, `beginners-mind`, `janusian-thinking`, `negative-capability`), 확률·전략 5편(`occams-razor`, `bayesian-expected-value`, `antifragile-barbell`, `porters-five-forces`, `value-chain-analysis`).
    - 독립 검증 지적사항 및 이탤릭 깨짐 일괄 수정: `semantic-tree.md`, `mece-breakdown.md`, `negative-capability.md` 3곳의 `*"..."*` 단일 별표 인용 버그 제거(전체 99편 0건 확인), `outside-view-baserate.md` 인용 연도 `1979` 및 저자명 순서(`대니얼 카너먼·아모스 트버스키`) 정정, 잔존 C-11 쉼표·조사·`~것입니다` 어미 제거.
  - **2차 추가 19편 (4개 시리즈 전편 보강)**:
    - 시리즈 1 버핏·멍거 세상 지혜 5편(`margin-of-safety`, `hammer-bias`, `circle-of-competence`, `lollapalooza-check`, `follow-incentives`) — 자유입력 `"[...]"` 내 `/` 오파싱 3건 및 em dash(`—`) 1건 교정 포함.
    - 시리즈 2 과학·철학·탐구 5편(`change-level`, `listen-opposing`, `pre-mortem`, `audit-assumptions`, `explanatory-depth-check`).
    - 시리즈 3 공장·경영 고전 프레임워크 5편(`pyramid-principle`, `five-whys`, `fishbone-root-cause`, `dynamic-swot`, `bcg-resource-matrix`) — 맨 `[확인 필요]`/`[검증 필요]` 오파싱 2건 및 구 링크 2건 교정 포함.
    - 시리즈 4 목표·실행의 대가들 4편(`pareto-priority`, `eisenhower-matrix`, `personal-okr`, `mandalart`) — 마크다운 파이프 표 전환(`.lesson-table` 정상 렌더링), `퇴고하기` -> `문장 다듬기`, 구 링크 4건 동기화 포함.
  - **3중 메타데이터 동기화**: `hammer-bias`, `circle-of-competence`, `pre-mortem`의 `description` C-11 쉼표 제거분을 `data/navigation.json` 및 `data/page-registry.json`에 동일 반영.
- 검증 증적:
  - `python3 scripts/build.py`: exit 0 (284 pages, 132 assets, 284 routes).
  - `python3 scripts/audit_prompts.py --strict`: exit 0 (284 markdown pages, 122 image assets, 오류 0, 경고 0).
  - `python3 -m unittest discover -s tests -p "test_*.py"`: exit 0 (`Ran 112 tests in 26.822s`, `OK (skipped=5)`).
  - 독립 상위 검증(`b35e52d3-b951-4b45-931c-f6d2d45438cb`, `research`/`pro`): 1차 검수에서 C-11 쉼표 5건 적출 후 전량 수정·재빌드 → 2차 재검증 **PASS** (41편 전수 기준 Blocking 결함 0건, `<table class="lesson-table">` 41/41, `&lt;table` 0건, `*"..."*` 0건, 인라인 칩 188개 오류 0건, 3-way 메타 불일치 0건, 깨진 링크 0건, 역사적 인물·연도·저서 웹 교차 확인 오류 0건).
- 미수행: 브라우저 자동 검수 (사용자 명시 중단 요청 준수 — 로컬 서버 `http://localhost:8765` 실행 유지), `git commit` / `git push` (별도 지시 대기).
