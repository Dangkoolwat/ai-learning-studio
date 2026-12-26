# AI Learning Studio

![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python&logoColor=white)
![Vercel](https://img.shields.io/badge/Vercel-Deployed-black?logo=vercel&logoColor=white)
![License: Custom](https://img.shields.io/badge/License-Custom-green)

> AI를 설명하는 데서 끝나지 않고, 사용자가 직접 해보고 결과물을 만들도록 돕는 한국어 AI 학습 웹사이트

AI Learning Studio는 AI 입문자와 기초 활용자를 위한 교육형 웹 프로젝트입니다.

완성된 프롬프트를 그대로 사용하는 것에서 시작해, 자신의 상황에 맞게 프롬프트를 수정하고, AI와 여러 번 대화하며 실제 결과물을 만드는 과정을 단계적으로 학습할 수 있도록 설계했습니다.

이 프로젝트는 **수강생이 강의를 쉽게 따라갈 수 있도록, 강사의 교육 철학과 설명 흐름을 자연스럽게 보조하는 실전형 학습 도구**를 목표로 합니다.

---

# 프로젝트가 지향하는 것

AI Learning Studio는 기능을 많이 보여주는 사이트보다, 학습자가 다음 행동을 쉽게 시작할 수 있는 사이트를 지향합니다.

- AI 활용 사례를 이해한다.
- 완성된 프롬프트를 바로 사용한다.
- 입력값을 바탕으로 자신의 목적에 맞는 프롬프트를 만든다.
- 단계별 실습을 따라 실제 결과물을 완성한다.
- AI의 답변을 그대로 믿지 않고 검토하고 수정한다.

---

# 주요 학습 영역

| 영역 | 설명 |
|------|------|
| 🧪 프롬프트 단계별 체험하기 | 짧은 요청이 하나의 완성된 프롬프트로 발전하는 과정을 직접 체험하는 단계형 실습 메뉴입니다. |
| 🧩 프롬프트 패턴 연습 | 23개 프롬프트 패턴을 전후 비교 실습과 안전 사례로 익히는 메뉴입니다. |
| 🥄 프롬프트 한 스푼 | 요약·비교·사실 확인부터 사고 모델과 컨설팅 분석 프레임워크까지, 답변 품질을 한 단계 높이는 한 줄 프롬프트 모음입니다. |
| ⚡ 바로 써보기 | 이메일·회의록·기획서·여행 계획 등 일상과 업무에 자주 쓰는 완성형 프롬프트를 내 조건에 맞게 고쳐 바로 활용해 보세요. |
| 🤖 나만의 AI 만들기 | ChatGPT·Claude 프로젝트와 Gemini 스킬(Skills)에 등록해 쓰는 학습 코치·업무 도우미·사고 파트너 지침서 모음입니다. |
| 🧠 AI와 함께 생각하기 | AI를 정답 자판기가 아닌 사고 파트너로 활용해, 문제의 본질을 찾고 논리적으로 해결하는 법을 배웁니다. |
| ✍️ 거장에게 배우는 글쓰기 원칙 | 국내외 작가들이 남긴 글쓰기 기준을 쉽게 배우고, 자연스러운 우리말로 다듬는 연습을 합니다. |
| 🎨 이미지 만들기 | 이미지 프롬프트의 특징을 이해하고 이미지를 더 정확하게 만들어 보세요. |

- 메뉴 깊이는 최대 2단계로 제한합니다.
- 데스크톱에서는 왼쪽 내비게이션과 오른쪽 작업 영역을 사용합니다.
- 모바일에서도 동일한 학습 흐름을 유지하도록 설계합니다.

---

# 설계 원칙

- **Component First** — 반복되는 UI와 동작은 공통 컴포넌트로 관리합니다.
- **Data First** — 메뉴, 페이지, 콘텐츠, 테마 정보를 데이터로 분리합니다.
- **Theme First** — 테마는 구조와 기능을 바꾸지 않고 외형만 변경합니다.
- **SEO First** — 검색에 필요한 핵심 내용은 초기 HTML에 포함합니다.
- **Accessibility First** — 키보드, 포커스, 시맨틱 구조, 반응형 화면을 기본 조건으로 봅니다.
- **Lazy by Default** — 초기 화면에 필요하지 않은 자원은 필요한 시점에 불러옵니다.
- **Minimal Change** — 확정된 구조와 관련 없는 변경을 최소화합니다.

---

# 기술 스택

- HTML5
- CSS3
- Vanilla JavaScript (ES Modules)
- Python
- Markdown
- JSON
- GitHub
- Vercel

사용하지 않는 기술

- React
- Vue
- Next.js
- TypeScript
- Node.js
- Backend Framework
- Database

---

# 시스템 아키텍처

```text
Markdown / JSON
        │
        ▼
Python Build Pipeline
        │
        ▼
Page Registry
        │
        ▼
Renderer
        │
        ▼
Component Engine
        │
        ▼
Template Engine
        │
        ▼
Static HTML (dist/)
        │
        ▼
Vercel
```

Python이 모든 페이지를 정적 HTML로 생성하며, JavaScript는 사용자 인터랙션만 담당합니다.

---

# 프로젝트 구조

```text
.
├── assets/             CSS, JavaScript, 이미지
├── components/         공통 HTML 컴포넌트
├── core/               빌드 엔진
├── data/               페이지 레지스트리 및 JSON 데이터
├── design/             테마 원본
├── dist/               빌드 결과물
├── docs/               개발 및 설계 가이드라인
├── pages/              Markdown 콘텐츠
├── scripts/            빌드 스크립트
├── templates/          HTML 템플릿
├── AGENTS.md           AI 코딩 에이전트 라우터
└── README.md
```

---

# 시작하기

저장소를 복제합니다.

```bash
git clone https://github.com/Dangkoolwat/ai-learning-studio.git
cd ai-learning-studio
```

정적 빌드 및 서버를 실행합니다.

```bash
# 빌드만 실행
python3 scripts/build.py

# 빌드 검증만 실행
python3 scripts/build.py --check

# 빌드 후 로컬 웹 서버(미리보기) 실행
python3 scripts/serve.py
```

> ⚠️ 빌드는 항상 Python을 통해 수행하며, 생성된 `dist/` 폴더 내의 결과물은 절대 직접 수정하지 않습니다.

---

# AI 코딩 에이전트

이 저장소는 AI 코딩 에이전트(Gemini 등)와 협업할 수 있도록 최적화되어 설계되었습니다.

작업 순서는 다음과 같습니다.

1. `AGENTS.md`를 읽습니다.
2. 작업 종류에 맞는 `docs/` 가이드라인을 레이지 로딩합니다.
3. 필요한 범위만 수정합니다.
4. 빌드 및 검증을 수행합니다.

세부 규칙은 `AGENTS.md`와 `docs/`에서 관리합니다.

PR 기준 검증과 배포 전 확인 절차는 `docs/deployment-guidelines.md`를 따릅니다.

---

# 현재 구현 상태

| Phase | 상태 |
|-------|------|
| Phase 1 — Bootstrap | ✅ |
| Phase 2 — Build Pipeline | ✅ |
| Phase 3 — Page Registry | ✅ |
| Phase 4 — Theme Generator | ✅ |
| Phase 5 — Template Engine | ✅ |
| Phase 6 — Page Renderers | ✅ |
| Phase 7 — Common Components | ✅ |
| Phase 8 — First Learning Page | ✅ |
| Phase 9 — Core Learning Pages | ✅ |
| Phase 10 — Production Ready | ✅ |

현재 저장소는 정적 빌드, 페이지 렌더링, 테마 생성, SEO 메타 출력, 기본 검증 흐름까지 동작합니다.

다만 학습 콘텐츠의 양과 깊이는 계속 확장 중이며, 일부 상위 섹션은 아직 하위 페이지를 더 채워 넣을 여지가 있습니다.

---



# 개발 및 테스트 가이드

### 1. 개발 환경 설정
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
```

### 2. 코드 린트 및 포맷 검사
```bash
ruff check core scripts tests
```

### 3. 프롬프트 감사, 정적 빌드 및 자동화 테스트
```bash
# 프롬프트 무결성 및 메타데이터 동기화 종합 감사
python3 scripts/audit_prompts.py --strict

# 정적 빌드 (브라우저 스모크 테스트 실행 전 dist/ 생성 필수)
python3 scripts/build.py

# 정적 빌드 검증
python3 scripts/build.py --check

# 전체 자동화 테스트 실행 (단위 테스트 및 브라우저 스모크 테스트)
pytest
```

---

# 배포

AI Learning Studio는 정적 사이트로 배포됩니다.

- Source Repository : GitHub
- Hosting : Vercel
- 검증: `python3 scripts/build.py`
- 사전 확인: `python3 scripts/build.py --check`

---

# 라이선스

본 프로젝트의 교육 콘텐츠와 프롬프트 예제 등을 참고하거나 활용하실 경우, 가급적 출처(AI Learning Studio)를 표기해 주시면 감사하겠습니다.

Copyright (c) 2026 daangcool.net
