# 디자인 및 컴포넌트 가이드라인

이 문서는 **AI Learning Studio** 프로젝트의 정보 구조, 테마 시스템, 시각 디자인 원칙 및 공통 컴포넌트 규칙을 다룹니다.

---

## 1. 정보 구조 (Information Architecture)

### 상위 섹션 (7개 실행 메뉴)
실제 내비게이션([navigation.json](../data/navigation.json))은 아래 **7개 상위 섹션**으로 구성됩니다.

1. **`ai-practice` · 프롬프트 단계별 체험하기** - 짧은 요청이 하나의 완성된 프롬프트로 발전하는 과정을 직접 체험하는 단계형 실습 메뉴
2. **`prompt-patterns` · 프롬프트 패턴 연습** - 23개 프롬프트 패턴을 전후 비교 실습과 안전 사례로 익히는 메뉴
3. **`prompt-snippets` · 프롬프트 한 스푼** - 요약·비교·사실 확인부터 사고 모델과 컨설팅 분석 프레임워크까지, 답변 품질을 한 단계 높이는 한 줄 프롬프트 모음
4. **`ready-to-use` · 바로 써보기** - 이메일·회의록·기획서·여행 계획 등 일상과 업무에 자주 쓰는 완성형 프롬프트를 내 조건에 맞게 고쳐 바로 활용하는 메뉴
5. **`ai-assistant` · 나만의 AI 만들기** - ChatGPT·Claude 프로젝트와 Gemini 스킬(Skills)에 등록해 쓰는 학습 코치·업무 도우미·사고 파트너 지침서 모음
6. **`thinking-with-ai` · AI와 함께 생각하기** - AI를 정답 자판기가 아닌 사고 파트너로 활용해 문제의 본질을 찾고 논리적으로 해결하는 법을 배우는 코스형 학습 메뉴
7. **`image-ai` · 이미지 만들기** - 이미지 프롬프트의 특징을 이해하고 이미지를 더 정확하게 만드는 프롬프트 허브

> **개념 축과의 관계**: 랜딩 페이지에서는 위 7개 메뉴를 사용자 목적에 따라 두 축으로 안내합니다.
> - **일·일상을 빠르게 끝내기**: `ai-practice`, `prompt-snippets`, `ready-to-use`, `image-ai`
> - **원리 이해·사고력 확장**: `prompt-patterns`, `ai-assistant`, `thinking-with-ai`
>
> **주의**: 상위 영역과 메뉴 구조는 사용자 승인 없이 변경하지 않습니다.

### 내비게이션 레이아웃
- **데스크톱**: 왼쪽 목적 기반 내비게이션, 오른쪽 작업 페이지 (메뉴 깊이 최대 2단계)
  - `thinking-with-ai`는 코스별 접기/펼치기 그룹(`sub-nav-course-item`)으로, `prompt-patterns`·`prompt-snippets`·`image-ai`는 하위 주제 그룹(`sub-nav-group-header`)으로 렌더링됩니다.
- **모바일**: 내비게이션 패널/drawer, 데스크톱과 동일한 `data/navigation.json` 메뉴 데이터 사용 (별도 모바일 전용 메뉴 트리 금지)

---

## 2. 테마 시스템 (Theme System)

### 현재 구현 (Active Implementation)
- **원본 (단일 활성 테마)**: `design/studio-default/design.md` (Single Source of Truth)
- **Python 빌드 산출물**:
  ```text
  design/studio-default/
  ├─ design.md
  ├─ tokens.json
  ├─ style.css
  └─ manifest.json
  ```
- **공개 배포 경로**: `dist/themes/studio-default/style.css`
- **공개 테마 레지스트리**: `dist/themes/themes.json` (빌드 시 자동 생성; `data/themes.json`은 현재 사용하지 않음)
- **라이트/다크 모드 전환**: 상단 헤더 우측 `.site-theme-toggle` 버튼이 `html[data-theme-mode]`(`light`/`dark`)와 `localStorage("als-theme-preference")`를 토글하며, 테마 ID는 `html[data-theme="studio-default"]` 단일 값을 유지합니다.

### 향후 확장 계획 (Roadmap)
- 다중 테마(Studio Warm, Studio Neutral 등) 도입 시 `design/<theme-name>/design.md` 추가, 테마 레지스트리 연동 및 전용 테마 선택기 UI(데스크톱 좌측 하단 / 모바일 설정 패널) 확장을 검토합니다.

### 테마 원칙
- `design.md`가 수정의 단일 원본(Single Source of Truth)입니다. 생성된 `tokens.json`, `style.css` 등을 직접 수정하지 않습니다.
- 테마는 **외형(CSS 시각 토큰)**만 변경하며, IA, 레이아웃 구조, 기능, 접근성을 변경해서는 안 됩니다.
- 지원 테마 스펙트럼: Studio Warm, Studio Neutral, Neutral Light/Dark (과도한 보라색 AI 그라데이션 금지).
- **모던 UI/UX 디자인 원칙 (`frontend-design`, `web-design-guidelines` 연계)**:
  - 뻔한 AI 템플릿 느낌을 지양하고, 절제된 타이포그래피(레터스페이싱, 폰트 두께 계층), 1px 미세 보더, 레이어드 섀도우를 적용합니다.
  - 마이크로 인터랙션(버튼 클릭/호버 시 스프링 피드백, 복사 상태 시각화)을 통해 인터페이스 반응성을 극대화합니다.
  - 다크 테마 적용 시 완전한 블랙 대신 징크/차콜 톤과 미세한 경계선을 사용하여 눈의 피로를 줄이고 프로페셔널한 느낌을 유지합니다.

---

## 3. 공통 컴포넌트 (Common Components)

### 페이지 렌더러 (승인된 5종)
- `landing`
- `static-prompt`
- `prompt-builder`
- `markdown-prompt`
- `practice-timeline`

### 공통 컴포넌트 목록
- `PromptDisplay`
- `CopyButton`
- `ExternalAiActions`
- `PromptField`
- `PromptResult`
- `PracticeStep`
- `ImageSlider`
- `EmptyResult`
- `ValidationMessage`

### 컴포넌트 개발 및 레이아웃 수정 규칙 (Side Effect Verification)
- 동일한 목적의 마크업과 동작을 페이지마다 중복 복제하지 않습니다.
- 새로 만들기 전에 기존 컴포넌트의 재사용 가능성을 확인합니다.
- 단순 wrapper 용도로 불필요한 컴포넌트를 만들지 않습니다.
- 컴포넌트는 명시적인 데이터를 입력받으며, 하드코딩하지 않습니다.
- 사용자 입력 및 편집 문구는 `textContent`를 우선 사용하여 XSS 방지 및 안전성을 확보합니다.
- **레이아웃 & 시각적 사이드 이펙트(Side Effect) 사전/사후 검증 필수**: CSS(마진, 패딩, gap, z-index 등) 및 레이아웃 구조를 변경할 때는 수정 대상 페이지 외에 다른 템플릿/페이지로 퍼질 수 있는 부작용(여백 벌어짐, 레이아웃 찌그러짐 등)을 브라우저 스크린샷 렌더링 검사로 반드시 사전/사후 교차 점검합니다.
