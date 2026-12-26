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
