# AI Learning Studio 작업 라우터 (`docs/ROUTER.md`)

단순 논의를 넘어 실제 파일 수정·빌드·검증 작업 착수 전 본 문서를 읽고, 대상 영역의 `docs/` 정본을 레이지 로드합니다.

## 1. 필수 레이지 로딩 매핑 (Policy Triggers)
**[Discovery Bootstrap 예외]**: 경로 식별용 최소 읽기 탐색(`pwd`, `list_dir`, `grep_search`, Serena 활성화, 프롬프트 지정 파일 확인)만 정책 독해 전 허용(빌드·테스트·수정 제외).

| 작업 영역 / 트리거 키워드 | 필수 가이드라인 / 스킬 | 핵심 범위 |
| :--- | :--- | :--- |
| **토큰 절약, 독해 범위, 도구 계층** | [`docs/agent-policy/tooling-efficiency.md`](agent-policy/tooling-efficiency.md) | 500줄 독해 제한, 수술적 수정, 로그 축약 |
| **코딩 스타일, JS/Python/CSS, 보안** | [`docs/agent-policy/coding-standards.md`](agent-policy/coding-standards.md) <br> `.agents/skills/best-practices/` | 수술적 수정, 생성물 보호, 웹 보안 |
| **레이아웃, 시각 토큰, UI/UX, 테마** | [`docs/design-guidelines.md`](design-guidelines.md) <br> `.agents/skills/frontend-design/` <br> `.agents/skills/web-design-guidelines/` | 정보구조, 테마·공통 컴포넌트, UI 품질 |
| **페이지 유형, 콤보박스, 원어 병기, Source UI** | [`docs/prompt-page-guidelines.md`](prompt-page-guidelines.md) | 5종 유형, 따옴표 칩, 원어 병기, `git log -p -n 3`, Source 분리 |
| **프롬프트 본문 설계, 다중 AI 모델 일관성** | [`docs/prompt-writing-guide.md`](prompt-writing-guide.md) | 6단 구조, `[핵심 원리]`/`[작성 규칙]`, 4대 가드 |
| **콘텐츠·JSON·MD 수정, 제목, 이미지, 한글 윤문** | [`docs/content-guidelines.md`](content-guidelines.md) <br> `humanize-korean` 스킬 | 마크다운 금지 문법, 3-way 동기화, WebP(1MB), 윤문·금지어, 제목 규칙 |
| **개념도·도식 이미지 생성** | [`docs/diagram-style-guide.md`](diagram-style-guide.md) | 크림/네이비 파스텔 토큰, 16:9·1:1·4:5 비율 |
| **메타태그, canonical, sitemap, SEO** | [`docs/seo-guidelines.md`](seo-guidelines.md) <br> `.agents/skills/seo/` | 정적 HTML 본문 보존, SEO 계약 |
| **접근성, ARIA, 포커스, WCAG 2.2** | [`docs/accessibility-guidelines.md`](accessibility-guidelines.md) <br> `.agents/skills/accessibility/` | 키보드·스크린 리더·반응형 접근성 |
| **빌드, 배포, 성능, Core Web Vitals** | [`docs/deployment-guidelines.md`](deployment-guidelines.md) <br> `.agents/skills/web-quality-audit/` · `core-web-vitals/` · `performance/` | `build.py`, Vercel 배포, LCP/CLS/INP |
| **위험도 판정, 모델 적합성, 사후 검증** | [`docs/agent-policy/model-routing.md`](agent-policy/model-routing.md) | High/Medium/Low 게이트, 독립 검증·Override, 스코프 잠금 |

## 2. 아키텍처 및 빌드 계약
`JSON · Markdown · Templates` -> `python3 scripts/build.py` (단일 빌드 진입점) -> `dist/` (경로별 정적 HTML) -> Vercel 정적 배포. JavaScript는 상호작용만 담당하며 `dist/` 및 자동 생성 파일은 직접 수정하지 않습니다.

## 3. 절댓칙 (Core Prohibitions)
- Vanilla JS의 프레임워크(React/Next.js/Vue/Svelte 등) 교체 및 무승인 백엔드·DB·인증·외부 AI API 도입 금지
- SPA Catch-all Rewrite/Fallback 및 클라이언트 JS에 의한 핵심 본문 지연 생성 금지
- 공식 5종 유형(`landing`, `static-prompt`, `prompt-builder`, `markdown-prompt`, `practice-timeline`) 외 유형 임의 추가 금지
- `site.css` 핵심 레이아웃·컴포넌트 구조·데이터 흐름 등 아키텍처 영향 변경의 무승인 수정 금지

## 4. 기존 내용 보존·보강 패치 규칙 (Preserve-First)
1. **현행 기준선 조사**: 기존 파일 수정 전 구조·예시·메타데이터 및 `git log -p -n 3`을 확인해 보존 기준선을 고정합니다.
2. **3분류 사전 보고**: 승인 요청 시 **유지(Keep) / 보강(Augment) / 삭제(Remove·사유 필수)**를 구분 제시합니다.
3. **섹션 단위 국소 패치**: 기존 파일의 전체 덮어쓰기(`write_file` Overwrite)나 파일 전체 치환을 금지하고, 변경 섹션·문단 단위로만 패치합니다.
4. **사후 삭제 대조**: 수정 후 `git diff`의 삭제(`-`) 라인을 대조해 승인된 `Remove` 목록 외 기존 내용이 손실되면 즉시 복구합니다.

## 5. 위험도 라우팅, 검증 및 작업 로그
- **사전/사후 게이트**: 모든 수정 전 위험도(High/Medium/Low)와 모델 적합성을 점검하며, 고위험 작업은 상위 추론 분석 없이 착수하지 않습니다. 실질 변경 후 독립 상위 검증 `PASS`를 확인합니다(불가 시 명시적 Override + 단일 세션 보상 검증, 독립 검증 사칭 금지). 세부 기준: [`docs/agent-policy/model-routing.md`](agent-policy/model-routing.md)
- **필수 검증**: 수정 후 `python3 scripts/build.py` 실행. 프롬프트·콘텐츠 변경 시 `python3 scripts/audit_prompts.py` 병행. CSS·레이아웃 변경 시 연관 페이지 전체를 브라우저 스크린샷으로 교차 점검.
- **작업 로그**: 변경 작업은 `agent-logs/YYYY-MM-DD-모델이름/progress-log.md`에 누적 기록, 실패·사고는 `agent-logs/incident-reports/`에 별도 보관.
