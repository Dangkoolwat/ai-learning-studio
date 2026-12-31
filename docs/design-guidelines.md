# 디자인 및 컴포넌트 가이드라인 (SSOT)

정보 구조(IA), 테마 시스템, 시각 원칙, 공통 컴포넌트 규칙 정본입니다.
- 공식 5종 페이지 유형 규격 → [`docs/prompt-page-guidelines.md`](prompt-page-guidelines.md) 1절

## 1. 정보 구조 (IA) 및 내비게이션
실제 메뉴([data/navigation.json](../data/navigation.json))는 **7개 상위 섹션**으로 구성되며, 사용자 승인 없이 상위 영역·메뉴 구조를 변경하지 않습니다.

1. `ai-practice` (프롬프트 단계별 체험하기): 짧은 요청→완성 프롬프트 단계형 실습
2. `prompt-patterns` (프롬프트 패턴 연습): 23개 패턴 전후 비교·안전 사례
3. `prompt-snippets` (프롬프트 한 스푼): 사고 모델·분석 프레임워크 한 줄/대표 프롬프트
4. `ready-to-use` (바로 써보기): 이메일·회의록·기획서 등 일상·업무 완성형 프롬프트
5. `ai-assistant` (나만의 AI 만들기): ChatGPT·Claude 프로젝트·Gemini 스킬 지침서
6. `thinking-with-ai` (AI와 함께 생각하기): 사고 파트너 코스형 학습 메뉴
7. `image-ai` (이미지 만들기): 이미지 프롬프트 허브

- **랜딩 2축 분류**: 일·일상 빠르게 끝내기(`ai-practice`, `prompt-snippets`, `ready-to-use`, `image-ai`) / 원리 이해·사고력 확장(`prompt-patterns`, `ai-assistant`, `thinking-with-ai`).
- **레이아웃 필수 (MUST)**: 데스크톱 좌측 2단계 내비게이션(`thinking-with-ai`는 `.sub-nav-course-item`, `prompt-patterns`·`prompt-snippets`·`image-ai`는 `.sub-nav-group-header`), 모바일은 동일 `data/navigation.json` 기반 drawer 사용 (모바일 전용 별도 메뉴 트리 금지).

## 2. 테마 시스템 및 UI 원칙
- **단일 원본 (MUST)**: `design/studio-default/design.md`가 SSOT. 빌드 산출물(`tokens.json`, `style.css`, `manifest.json`, `dist/themes/studio-default/style.css`, `dist/themes/themes.json`) 직접 수정 금지.
- **라이트/다크 전환**: `.site-theme-toggle`이 `html[data-theme-mode]`(`light`/`dark`)와 `localStorage("als-theme-preference")`를 토글; `html[data-theme="studio-default"]` 유지.
- **시각 원칙 (MUST / NEVER)**:
  - 테마는 CSS 시각 토큰만 변경 (IA·레이아웃·기능·접근성 변경 금지).
  - 스펙트럼: Studio Warm / Neutral / Light·Dark (과도한 보라색 AI 그라데이션 금지).
  - 절제된 타이포그래피·1px 미세 보더·레이어드 섀도우·마이크로 인터랙션 적용; 다크 모드는 순수 블랙 대신 징크/차콜 톤 사용.

## 3. 공통 컴포넌트 및 사이드 이펙트 검증
- **공통 컴포넌트 9종**: `PromptDisplay`, `CopyButton`, `ExternalAiActions`, `PromptField`, `PromptResult`, `PracticeStep`, `ImageSlider`, `EmptyResult`, `ValidationMessage`.
- **개발 규칙 (MUST / NEVER)**: 기존 컴포넌트 우선 재사용, 중복 마크업·단순 wrapper 금지, 하드코딩 금지(명시적 데이터 입력), 사용자 입력·편집 문구는 `textContent` 우선(XSS 방지).
- **시각 검증 (CHECK)**: CSS(마진·패딩·gap·z-index) 및 레이아웃 수정 시 대상 페이지 외 공통 컴포넌트·연관 페이지 전체의 렌더링 부작용을 브라우저 스크린샷으로 사전/사후 교차 점검 필수.
