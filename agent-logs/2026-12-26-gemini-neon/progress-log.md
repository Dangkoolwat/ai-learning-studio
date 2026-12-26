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
