# AI 코딩 에이전트 작업 안내 (v5.1-Thin-Router)

**AI Learning Studio** 저장소의 최상위 얇은 라우터입니다. 세부 규칙은 작업 트리거 시 `docs/`에서 레이지 로드합니다.

## 1. 우선순위 (Source of Truth)
1. 현재 사용자 요청 → 2. 최근 확정된 프로젝트 결정 → 3. 본 `AGENTS.md` → 4. 로드된 `docs/` 가이드라인 → 5. `PROJECT.md`·`README.md` → 6. 기존 코드 관례

## 1.5 사전 보고 및 명시적 승인 필수 (Approval Gate)
- **초기 요청 ≠ 수정 승인**: 첫 파일 쓰기 전 현상 파악·수정 범위·검증 계획을 보고하고 사용자의 명시적 승인(`Proceed`, `승인`, `진행해` 등)을 확인한 뒤에만 수정합니다.
- **절대 우선 및 범위 제한**: 자율 실행 모드보다 절대 우선하며 사소하거나 일회성인 작업에도 예외를 두지 않습니다. 승인 범위를 벗어나는 추가 수정은 별도 승인을 받습니다.
- **Fail-Closed**: 승인이 모호하면 수정·설치·커밋·배포를 중단하고 차단 사유를 보고한 채 대기합니다.

## 1.6 자기통제 및 외부 쓰기 통제
사용자 명시 요청·사전 승인 없이 금지:
1. `AGENTS.md`, `docs/agent-policy/`, 모델 라우팅·도구 설정 변경
2. 패키지 설치/업그레이드(`npm`, `pip`, `brew` 등) 및 플러그인·MCP·스킬·전역 환경 변경
3. `git commit`, 브랜치 변경, `git push` (계획 승인 후에도 별도 푸시 지시 전 절대 금지)
4. 배포(Vercel, CI/CD) 트리거 및 PR·이슈·외부 API 쓰기

읽기 전용 검사만 허용하며, `agent-logs/` 기록도 승인 범위 내에서만 수행합니다.

## 2. 필수 레이지 로딩 매핑 (Policy Triggers)
**[Discovery Bootstrap 예외]**: 경로 식별용 최소 읽기 탐색(`pwd`, `list_dir`, `grep_search`, Serena 활성화, 프롬프트 지정 파일 확인)만 정책 독해 전 허용(빌드·테스트·수정 제외).

| 작업 영역 / 트리거 키워드 | 필수 가이드라인 / 스킬 | 핵심 범위 |
| :--- | :--- | :--- |
| **토큰 절약, 독해 범위, 도구 계층** | [`docs/agent-policy/tooling-efficiency.md`](docs/agent-policy/tooling-efficiency.md) | 500줄 독해 제한, 수술적 수정, 로그 축약 |
| **코딩 스타일, JS/Python/CSS, 보안** | [`docs/agent-policy/coding-standards.md`](docs/agent-policy/coding-standards.md) <br> `.agents/skills/best-practices/` | 수술적 수정, 생성물 보호, 웹 보안 |
| **레이아웃, 시각 토큰, UI/UX, 테마** | [`docs/design-guidelines.md`](docs/design-guidelines.md) <br> `.agents/skills/frontend-design/` <br> `.agents/skills/web-design-guidelines/` | 정보구조, 테마·공통 컴포넌트, UI 품질 |
| **페이지 유형, 콤보박스, 원어 병기, Source UI** | [`docs/prompt-page-guidelines.md`](docs/prompt-page-guidelines.md) | 5종 유형, 따옴표 칩, 원어 병기, `git log -p -n 3`, Source 분리 |
| **프롬프트 본문 설계, 다중 AI 모델 일관성** | [`docs/prompt-writing-guide.md`](docs/prompt-writing-guide.md) | 6단 구조, `[핵심 원리]`/`[작성 규칙]`, 4대 가드 |
| **콘텐츠·JSON·MD 수정, 제목, 이미지, 한글 윤문** | [`docs/content-guidelines.md`](docs/content-guidelines.md) <br> `humanize-korean` 스킬 | 마크다운 금지 문법, 3-way 동기화, WebP(1MB), 윤문·금지어, 제목 규칙 |
| **개념도·도식 이미지 생성** | [`docs/diagram-style-guide.md`](docs/diagram-style-guide.md) | 크림/네이비 파스텔 토큰, 16:9·1:1·4:5 비율 |
| **메타태그, canonical, sitemap, SEO** | [`docs/seo-guidelines.md`](docs/seo-guidelines.md) <br> `.agents/skills/seo/` | 정적 HTML 본문 보존, SEO 계약 |
| **접근성, ARIA, 포커스, WCAG 2.2** | [`docs/accessibility-guidelines.md`](docs/accessibility-guidelines.md) <br> `.agents/skills/accessibility/` | 키보드·스크린 리더·반응형 접근성 |
| **빌드, 배포, 성능, Core Web Vitals** | [`docs/deployment-guidelines.md`](docs/deployment-guidelines.md) <br> `.agents/skills/web-quality-audit/` · `core-web-vitals/` · `performance/` | `build.py`, Vercel 배포, LCP/CLS/INP |
| **위험도 판정, 모델 적합성, 사후 검증** | [`docs/agent-policy/model-routing.md`](docs/agent-policy/model-routing.md) | High/Medium/Low 게이트, 독립 검증·Override, 스코프 잠금 |

## 3. 아키텍처 및 빌드 계약
`JSON · Markdown · Templates` -> `python3 scripts/build.py` (단일 빌드 진입점) -> `dist/` (경로별 정적 HTML) -> Vercel 정적 배포. JavaScript는 상호작용만 담당하며 `dist/` 및 자동 생성 파일은 직접 수정하지 않습니다.

## 4. 절댓칙 (Core Prohibitions)
- Vanilla JS의 프레임워크(React/Next.js/Vue/Svelte 등) 교체 및 무승인 백엔드·DB·인증·외부 AI API 도입 금지
- SPA Catch-all Rewrite/Fallback 및 클라이언트 JS에 의한 핵심 본문 지연 생성 금지
- 공식 5종 유형(`landing`, `static-prompt`, `prompt-builder`, `markdown-prompt`, `practice-timeline`) 외 유형 임의 추가 금지
- `site.css` 핵심 레이아웃·컴포넌트 구조·데이터 흐름 등 아키텍처 영향 변경의 무승인 수정 금지

## 5. 위험도 라우팅, 검증 및 작업 로그
- **사전/사후 게이트**: 모든 수정 전 위험도(High/Medium/Low)와 모델 적합성을 점검하며, 고위험 작업은 상위 추론 분석 없이 착수하지 않습니다. 실질 변경 후 독립 상위 검증 `PASS`를 확인합니다(불가 시 명시적 Override + 단일 세션 보상 검증, 독립 검증 사칭 금지). 세부 기준: [`docs/agent-policy/model-routing.md`](docs/agent-policy/model-routing.md)
- **필수 검증**: 수정 후 `python3 scripts/build.py` 실행. 프롬프트·콘텐츠 변경 시 `python3 scripts/audit_prompts.py` 병행. CSS·레이아웃 변경 시 연관 페이지 전체를 브라우저 스크린샷으로 교차 점검.
- **작업 로그**: 변경 작업은 `agent-logs/YYYY-MM-DD-모델이름/progress-log.md`에 누적 기록, 실패·사고는 `agent-logs/incident-reports/`에 별도 보관.




