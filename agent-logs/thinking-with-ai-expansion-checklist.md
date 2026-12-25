# 「AI와 함께 생각하기」 확장 기획 및 체크리스트 (3코스 · 4코스)

> 작성일: 2026-12-25  
> 목적: 「AI와 함께 생각하기」(`/thinking-with-ai/`)의 3코스(메타인지)와 4코스(시스템 사고)를 세션이 바뀌거나 컨텍스트가 길어져도 일관된 기준으로 이어서 제작·검증하기 위한 마스터 작업 대장입니다.  
> 완료된 항목은 `[x]`로 갱신하며, 각 단계의 빌드·검증 증적은 날짜별 `agent-logs/YYYY-MM-DD-*/progress-log.md`에 기록합니다.

---

## 1. 전체 4코스 구조 및 섹션 역할 경계

### 「AI와 함께 생각하기」 4개 기둥

| 코스 | 상태 | 주제 | 출발 질문 | 핵심 역할 |
| :--- | :--- | :--- | :--- | :--- |
| **1코스** | 완료 | 제1원리 사고법 (5부 22강) | "반드시 이렇게 해야만 할까?" | 문제 재정의 · 본질 분해 |
| **2코스** | 완료 | 멘탈 모델 · 9가지 사고 틀 (3부 9강) | "지금 내 판단을 흔드는 함정은 없을까?" | 의사결정 · 치명적 오판 방지 |
| **3코스** | 본편 완료 | 메타인지 · 내 생각을 바라보는 힘 (3부 9강) | "AI가 알려 준 걸 내가 정말 알고 있을까?" | 이해의 착각 점검 · 사고 모니터링 |
| **4코스** | 예정 | 시스템 사고 · 얽힌 구조 읽기 (3부 9강) | "이 문제는 다른 일들과 어떻게 얽혀 있을까?" | 피드백 루프 · 구조적 해법 탐색 |

### 차세대 섹션 「AI와 함께 공부하기」와의 경계

[learning-with-ai-plan.md](learning-with-ai-plan.md)에 기획된 차세대 섹션(`AI와 함께 공부하기`)과 겹치지 않도록 역할을 분명히 나눕니다.

- **「AI와 함께 생각하기」 3코스 (메타인지)**: 공부 기술이 아니라 **내 이해의 착각(유창성 착각 · 설명 깊이 착각 · 과신 · AI 동조 편향)을 알아차리고 생각을 점검·조절하는 사고력**에 집중합니다.
- **「AI와 함께 공부하기」 (추후 독립 섹션)**: 실제 교재·강의록·기출문제 소스를 연결해 반복 훈련하는 **실전 학습 기법**(`SQ3R`, `인출 연습`, `간격 반복`, `교차 연습`, `비계 설정`, `오답 분석`)을 담당합니다.
- 두 영역이 맞닿는 지점(예: 유창성 착각 → 능동 회상 연결)은 본편 안에서 [1:1 Active Recall 학습 코치](/ai-assistant/active-recall-tutor/) 및 추후 공부하기 섹션으로 자연스럽게 연결합니다.

---

## 2. 공통 작성 · 윤문 · 인포그래픽 · 검증 원칙

- **작업 순서**: 한 코스씩 `[본편(허브 1 + 9강 + 개념도 10종 + 개요·참고문헌 갱신) 완성 → 검증] → [프롬프트 한 스푼 연계 페이지 확장 → 검증]` 순으로 진행합니다.
- **사전 승인 원칙**: 파일 쓰기·수정 전 작업 단위별 범위와 검증 계획을 공유하고 사용자 승인을 확인한 뒤 착수합니다.
- **1차 원전 기반 독자 작성**: SNS 개인 크리에이터의 2차 창작 프레임워크나 프롬프트 구성은 복제하지 않습니다. 확인된 1차 논문·저서·공개 강연을 근거로 한국 일상·업무 사례와 프롬프트를 처음부터 새로 설계합니다. 미확인 수치나 번역서 제목은 추측하지 않습니다.
- **쉬운 해설과 `humanize-korean` 운율 적용 (필수)**:
  - 입문자가 한 번에 읽히도록 쉬운 일상어로 먼저 설명하고, 전문 용어나 외래 개념은 첫 등장 시 괄호로 원어 또는 한자어를 병기합니다.
  - 모든 본문 원고는 `humanize-korean` 스킬 기준으로 AI 티 패턴(번역투, 연결어미 뒤 쉼표 C-11, 불필요한 `**` 볼드 남발, 기계적 병렬, 관용구, em dash)을 점검해 자연스러운 한국어 리듬으로 다듬습니다.
  - 프롬프트 블록 내부는 `docs/prompt-page-guidelines.md` 규격(자유 입력 따옴표 칩 `"[...]"`, `"[자유 입력]"` 금지, 단일 라인 목록, `Source` 독립 분리)을 준수합니다.
- **인포그래픽 개념도 필수 제작 (필수)**:
  - 허브 페이지와 각 강의마다 핵심 개념을 한눈에 보여 주는 한국어 개념도 1장을 제작합니다.
  - 기존 [first-principles/concept.webp](../assets/images/thinking-with-ai/first-principles/concept.webp)의 시각 톤(밝은 배경, 다크 네이비 `#0F172A`, 에메랄드 포인트 `#047857`, 부드러운 라운드 카드, 선명한 한글 타이포그래피)을 통일 유지합니다.
  - 저장 경로: `assets/images/thinking-with-ai/<페이지-슬러그>/concept.webp`
  - 생성 후 반드시 `python3 scripts/optimize_images.py --replace`를 실행해 WebP 변환 및 파일당 1MB 이하를 검증합니다.
- **데이터 동기화 및 완료 검증**:
  - `data/navigation.json`, `data/page-registry.json`, `pages/sections/thinking-with-ai.md`, `pages/sections/thinking-with-ai/references.md`의 제목·설명·경로를 완전히 일치시킵니다.
  - 매 마일스톤 완료 시 `python3 scripts/build.py`, `python3 scripts/audit_prompts.py`, 테스트(`pytest` 또는 `unittest`), 브라우저 렌더링 스크린샷 확인을 통과한 뒤 `[x]`로 표시합니다.

---

## 3. 사용자 참고 자료 · 북마크 보강 슬롯

사용자님이 별도로 찾으시는 참고 자료나 북마크가 생기면 아래에 추가한 뒤 해당 강의에 반영합니다.

- **3코스 (메타인지) 추가 참고 자료**:
  - *(대기 중: 사용자님 메타인지 북마크 추가 예정)*
- **4코스 (시스템 사고) 추가 참고 자료**:
  - *(대기 중: 필요 시 추가)*

---

## 4. 3코스 체크리스트 · 메타인지 · 내 생각을 바라보는 힘

### 4-A. 3코스 본편 (허브 1 + 9강 + 개념도 10종)

- [x] **3-0. 코스 허브** `pages/sections/thinking-with-ai/metacognition.md` (`/thinking-with-ai/metacognition/`, 2026-12-25 완료)
  - 구성: 메타인지 소개, 1·2코스와 역할 비교표, 3부 9강 목차, 핵심 원칙("AI가 매끄럽게 답할수록, 내가 진짜 이해했는지 한 번 더 확인하세요")
  - 개념도: `assets/images/thinking-with-ai/metacognition/concept.webp` (1~3부 메타인지 순환 지도)
  - 윤문: `humanize-korean` 적용 확인

#### 1부 · 안다는 착각 깨기 (01~03)

- [x] **3-1. `01. 내 생각을 밖에서 바라보기`** (`metacognition-overview.md`, 2026-12-25 완료)
  - 핵심 원전: John H. Flavell (1979), *Metacognition and Cognitive Monitoring*
  - 내용: 메타인지의 두 축(생각을 살피는 모니터링 · 방향을 고치는 조절), 일상 사례, AI 점검 프롬프트
  - 개념도: `assets/images/thinking-with-ai/metacognition-overview/concept.webp`
  - 윤문: `humanize-korean` 적용 확인

- [x] **3-2. `02. 쉽게 읽힌다고 다 아는 걸까요?`** (`metacognition-fluency.md`, 2026-12-25 완료)
  - 핵심 원전: Robert A. Bjork (1994), *Desirable Difficulties* / Koriat & Bjork (2005), *Illusions of Competence*
  - 내용: AI 요약이 매끄러울수록 "다 안다"고 착각하는 유창성 착각, 뇌가 약간 힘써야 기억에 남는 원리, 기존 [Active Recall 학습 코치](/ai-assistant/active-recall-tutor/) 연결
  - 개념도: `assets/images/thinking-with-ai/metacognition-fluency/concept.webp`
  - 윤문: `humanize-korean` 적용 확인

- [x] **3-3. `03. 모를수록 더 자신만만한 이유`** (`metacognition-dunning-kruger.md`, 2026-12-25 완료)
  - 핵심 원전: Justin Kruger & David Dunning (1999), *Unskilled and Unaware of It*
  - 내용: 초입 단계의 과신과 "모르는 것을 아는" 전환점, 새 분야 시작 시 AI로 내 위치 가늠하기
  - 개념도: `assets/images/thinking-with-ai/metacognition-dunning-kruger/concept.webp`
  - 윤문: `humanize-korean` 적용 확인

#### 2부 · 내 이해의 빈틈 찾기 (04~06)

- [x] **3-4. `04. 설명해 보기 전엔 모릅니다`** (`metacognition-explanatory-depth.md`, 2026-12-25 완료)
  - 핵심 원전: Leonid Rozenblit & Frank Keil (2002), *The Misunderstood Limits of Folk Science: An Illusion of Explanatory Depth*
  - 내용: 지퍼·자전거처럼 익숙해서 안다고 믿지만 설명하면 막히는 '설명 깊이의 착각', AI 앞에서 단계별로 설명해 빈틈 찾기, 기존 [설명 수준 바꾸기](/prompt-snippets/change-level/) 연결
  - 개념도: `assets/images/thinking-with-ai/metacognition-explanatory-depth/concept.webp`
  - 윤문: `humanize-korean` 적용 확인

- [x] **3-5. `05. 잎사귀보다 줄기부터 세우기`** (`metacognition-semantic-tree.md`, 2026-12-25 완료)
  - 핵심 원전: David P. Ausubel (1968), *Educational Psychology: A Cognitive View* (유의미 학습 · 선행 조직자) / Elon Musk (2015), Reddit AMA (의미 나무 · Semantic Tree 3요소 원전)
  - 내용: 세부 정보(잎사귀)를 외우기 전에 핵심 원리(줄기)와 큰 분류(가지) 뼈대를 먼저 세우는 법, 내 메모를 큰 줄기에 연결하는 AI 프롬프트
  - 개념도: `assets/images/thinking-with-ai/metacognition-semantic-tree/concept.webp`
  - 윤문: `humanize-korean` 적용 확인

- [x] **3-6. `06. 내 확신은 몇 점짜리일까요?`** (`metacognition-calibration.md`, 2026-12-25 완료)
  - 핵심 원전: Sarah Lichtenstein, Baruch Fischhoff & Lawrence D. Phillips (1977/1982), *Calibration of Probabilities*
  - 내용: "90% 확실하다"는 내 느낌이 실제로 얼마나 맞는지 점검하는 확신도 보정, 기존 [의사결정 일지](/prompt-snippets/decision-journal/) 연결
  - 개념도: `assets/images/thinking-with-ai/metacognition-calibration/concept.webp`
  - 윤문: `humanize-korean` 적용 확인

#### 3부 · AI와 함께 생각을 점검하는 루틴 (07~09)

- [x] **3-7. `07. AI가 내 편만 들 때 경계하기`** (`metacognition-sycophancy.md`, 2026-12-25 완료)
  - 핵심 원전: Mrinank Sharma et al. (2023/ICLR 2024), *Towards Understanding Sycophancy in Language Models*
  - 내용: AI의 과도한 동조(Sycophancy)와 생각을 통째로 맡기는 인지 위임(Cognitive Offloading)의 위험, 내 생각을 먼저 적고 반론을 묻는 대화 습관
  - 개념도: `assets/images/thinking-with-ai/metacognition-sycophancy/concept.webp`
  - 윤문: `humanize-korean` 적용 확인

- [x] **3-8. `08. 계획하고, 멈춰 보고, 돌아보기`** (`metacognition-self-regulation.md`, 2026-12-25 완료)
  - 핵심 원전: Barry J. Zimmerman (2002), *Becoming a Self-Regulated Learner* / Gregory Schraw & David Moshman (1995), *Metacognitive Theories*
  - 내용: 작업 전(계획) → 작업 중(중간 점검) → 작업 후(회고·조정) 3단계 자기조절 사이클과 각 시점에 AI에게 던질 질문 1개씩
  - 개념도: `assets/images/thinking-with-ai/metacognition-self-regulation/concept.webp`
  - 윤문: `humanize-korean` 적용 확인

- [x] **3-9. `09. 나만의 주간 메타인지 점검표`** (`metacognition-routine.md`, 2026-12-25 완료)
  - 핵심 원전: 1~8강 종합 (Flavell · Bjork · Rozenblit & Keil · Zimmerman)
  - 내용: 일상·업무·AI 대화에서 1주일에 한 번 내 판단과 이해의 빈틈을 돌아보는 한 장 체크리스트와 주간 점검 프롬프트
  - 개념도: `assets/images/thinking-with-ai/metacognition-routine/concept.webp`
  - 윤문: `humanize-korean` 적용 확인

- [x] **3-10. 3코스 메타데이터 동기화 및 검증** (2026-12-25 완료)
  - `data/navigation.json`, `data/page-registry.json`, `pages/sections/thinking-with-ai.md`, `pages/sections/thinking-with-ai/references.md` 업데이트
  - `python3 scripts/optimize_images.py --replace` · `python3 scripts/build.py` · `python3 scripts/audit_prompts.py` · 테스트 · 브라우저 스크린샷 검증

### 4-B. 3코스 연계 `프롬프트 한 스푼` 확장 (본편 완료 후 진행)

기존 페이지 중 바로 상호 연결할 수 있는 페이지: `설명 수준 바꾸기`, `내가 진짜 아는 범위 확인하기(능력 범위)`, `AI 답변 검토하기`, `할루시네이션 줄이기`, `의사결정 일지`, `AI에게 비친 내 생각과 결정 패턴`

신규 추가 후보 (`pages/sections/prompt-snippets/`):
- [x] **3-S1.** `의미 나무 (Semantic Tree): 줄기부터 세우기` (`semantic-tree.md`, 2026-12-25 완료)
- [x] **3-S2.** `설명 깊이 점검: 내 말로 빈틈 찾기` (`explanatory-depth-check.md`, 2026-12-25 완료)
- [x] **3-S3.** `확신도 보정: 내 확신 점검하기` (`confidence-calibration.md`, 2026-12-25 완료)
- [x] **3-S4.** `AI 동조 경계: 내 편 드는 답 걷어내기` (`ai-sycophancy-check.md`, 2026-12-25 완료)
- [x] **3-S5.** `계획·점검·회고: 3단계 메타인지 체크` (`metacognitive-loop.md`, 2026-12-25 완료)

---

## 4.5 선결 마일스톤 · 왼쪽 사이드바 코스 아코디언 개편 (안 B, 4코스 진입 전 필수)

> 3코스 완결 직후, 4코스(시스템 사고) 착수 전에 별도 고위험 작업으로 사전 설계·승인을 거쳐 진행합니다.

- [x] **NAV-1. 코스 단위 접기 구조 설계 및 데이터 스키마 확장** (`core/navigation.py`, `core/template_engine.py`, `data/navigation.json`, 2026-12-25 완료)
  - 왼쪽 메뉴 기본 상태: `1코스 · 제1원리 사고법`, `2코스 · 멘탈 모델`, `3코스 · 메타인지`, `(4코스 · 시스템 사고)`, `부록 · 제작 안내 및 출처` 5줄만 단정하게 노출
  - 현재 보고 있는 코스만 자동 펼침, 그 안에서 `부(1부~3부)`와 `강` 탐색, 검색 시 접힌 코스·부 모두 자동 펼침 유지
  - 정적 HTML 링크 및 SEO 구조 100% 보존
- [x] **NAV-2. 인터랙션 및 스타일 구현** (`assets/js/navigation.js`, `assets/css/site.css`, 2026-12-25 완료)
  - 데스크톱/모바일 드로어 동일 동작, 키보드 접근성(`aria-expanded`, `aria-controls`), 스크롤 위치 유지
- [x] **NAV-3. UI 동작 및 전체 섹션 사이드 이펙트 교차 검증 (필수)** (2026-12-25 완료, 브라우저 + 독립 상위 검증 PASS)
  - `AI와 함께 생각하기`뿐 아니라 `프롬프트 단계별 체험하기`, `프롬프트 패턴 연습`, `프롬프트 한 스푼`, `바로 써보기`, `나만의 AI 만들기`, `이미지 만들기` 전 섹션에서 데스크톱(`1280×800`)·모바일(`390×844`) 사이드바 펼침·접힘·검색·포커스·레이아웃 사이드 이펙트 브라우저 실측 검증

---

## 5. 4코스 체크리스트 · 시스템 사고 · 얽힌 구조 읽기

### 5-A. 4코스 본편 (허브 1 + 9강 + 개념도 10종)

- [x] **4-0. 코스 허브** `pages/sections/thinking-with-ai/systems-thinking.md` (`/thinking-with-ai/systems-thinking/`, 2026-12-25 완료)
  - 구성: 시스템 사고 소개, 1~3코스와 역할 비교표, 3부 9강 목차, 핵심 원칙("부분만 고쳐서는 전체가 바뀌지 않습니다. 연결과 흐름을 함께 보세요")
  - 개념도: `assets/images/thinking-with-ai/systems-thinking/concept.webp`
  - 윤문: `humanize-korean` 적용 확인

#### 1부 · 점 대신 연결 보기 (01~03)

- [x] **4-1. `01. 고친 줄 알았는데 왜 또 터질까요?`** (`systems-thinking-iceberg.md`, 2026-12-25 완료)
  - 핵심 원전: Peter M. Senge (1990), *The Fifth Discipline* · Michael Goodman (2002), *The Iceberg Model*
  - 내용: 눈에 보이는 사건만 덮다가 문제가 되풀이되는 이유, 사건 아래 패턴과 구조를 묻는 AI 질문
  - 개념도: `assets/images/thinking-with-ai/systems-thinking-iceberg/concept.webp`
  - 윤문: `humanize-korean` 적용 확인

- [x] **4-2. `02. 쌓이는 것과 흐르는 것`** (`systems-thinking-stocks-flows.md`, 2026-12-25 완료)
  - 핵심 원전: Donella H. Meadows (2008), *Thinking in Systems: A Primer*
  - 내용: 욕조 비유로 이해하는 저량(Stock · 쌓여 있는 양)과 유량(Flow · 들어오고 나가는 흐름), 체력·예산·업무 적체 사례
  - 개념도: `assets/images/thinking-with-ai/systems-thinking-stocks-flows/concept.webp`
  - 윤문: `humanize-korean` 적용 확인

- [x] **4-3. `03. 눈덩이와 온도조절기`** (`systems-thinking-feedback-loops.md`, 2026-12-25 완료)
  - 핵심 원전: Donella H. Meadows (2008), *Thinking in Systems*
  - 내용: 커질수록 더 커지는 강화 루프(선순환·악순환)와 목표치로 되돌리는 균형 루프 구분하기
  - 개념도: `assets/images/thinking-with-ai/systems-thinking-feedback-loops/concept.webp`
  - 윤문: `humanize-korean` 적용 확인

#### 2부 · 시스템이 우리를 속이는 이유 (04~06)

- [x] **4-4. `04. 오늘 한 일이 왜 석 달 뒤에 나타날까요?`** (`systems-thinking-delays.md`, 2026-12-25 완료)
  - 핵심 원전: Donella H. Meadows (2008), *Thinking in Systems* (샤워기 물 온도 지연 사례)
  - 내용: 원인과 결과 사이의 시간 지연(Delay)을 몰라서 성급하게 과잉 대응하는 실수 줄이기
  - 개념도: `assets/images/thinking-with-ai/systems-thinking-delays/concept.webp`
  - 윤문: `humanize-korean` 적용 확인

- [x] **4-5. `05. 임시방편이 병을 키우는 구조`** (`systems-thinking-archetypes.md`, 2026-12-25 완료)
  - 핵심 원전: Peter M. Senge (1990), *The Fifth Discipline* (Fixes that Fail · Shifting the Burden)
  - 내용: 당장 급한 불만 끄다가 근본 해결 능력을 잃는 '응급처치의 역설'과 '부담 전가' 구조 읽기
  - 개념도: `assets/images/thinking-with-ai/systems-thinking-archetypes/concept.webp`
  - 윤문: `humanize-korean` 적용 확인

- [x] **4-6. `06. 모두에게 합리적인데 다 같이 망하는 이유`** (`systems-thinking-traps.md`, 2026-12-25 완료)
  - 핵심 원전: Garrett Hardin (1968), *The Tragedy of the Commons* / Donella H. Meadows (2008), *Thinking in Systems*
  - 내용: 개인이나 부서의 부분 최적화가 전체를 망가뜨리는 구조(공유지의 비극 · 목표 침식), 기존 [인센티브 분석](/prompt-snippets/follow-incentives/) 연결
  - 개념도: `assets/images/thinking-with-ai/systems-thinking-traps/concept.webp`
  - 윤문: `humanize-korean` 적용 확인

#### 3부 · 구조를 바꾸는 지렛대 찾기 (07~09)

- [x] **4-7. `07. 숫자만 고쳐서는 바뀌지 않습니다`** (`systems-thinking-leverage.md`, 2026-12-25 완료)
  - 핵심 원전: Donella H. Meadows (1999), *Leverage Points: Places to Intervene in a System*
  - 내용: 수치 조정(약한 지렛대)보다 정보 흐름·규칙·목표(강한 지렛대)를 바꾸는 관점 익히기
  - 개념도: `assets/images/thinking-with-ai/systems-thinking-leverage/concept.webp`
  - 윤문: `humanize-korean` 적용 확인

- [x] **4-8. `08. 2차·3차 파급효과와 정책 저항`** (`systems-thinking-unintended.md`, 2026-12-25 완료)
  - 핵심 원전: Donella H. Meadows (2008), *Thinking in Systems* (Policy Resistance)
  - 내용: 좋은 의도의 규칙이 왜 반발과 우회 행동을 부르는지 미리 짚어 보기, 기존 [그다음 영향까지 생각하기](/prompt-snippets/second-order-effect/) 연결
  - 개념도: `assets/images/thinking-with-ai/systems-thinking-unintended/concept.webp`
  - 윤문: `humanize-korean` 적용 확인

- [x] **4-9. `09. 내 문제의 시스템 지도 한 장 그리기`** (`systems-thinking-map.md`, 2026-12-25 완료)
  - 핵심 원전: 1~8강 종합 (Meadows · Senge)
  - 내용: 반복되는 업무·생활 고민 하나를 골라 저량·유량·루프·지연·지렛대를 한 장에 정리하고 AI와 작은 개입점을 고르는 실전 워크시트
  - 개념도: `assets/images/thinking-with-ai/systems-thinking-map/concept.webp`
  - 윤문: `humanize-korean` 적용 확인

- [x] **4-10. 4코스 메타데이터 동기화 및 검증** (2026-12-25 완료)
  - `data/navigation.json`, `data/page-registry.json`, `pages/sections/thinking-with-ai.md`, `pages/sections/thinking-with-ai/references.md` 업데이트
  - WebP 변환 · `python3 scripts/build.py` · `python3 scripts/audit_prompts.py` · 테스트 · 브라우저 스크린샷 · 독립 상위 검증 PASS

### 5-B. 4코스 연계 `프롬프트 한 스푼` 확장 (본편 완료 후 진행)

기존 페이지 중 바로 상호 연결할 수 있는 페이지: `그다음 영향까지 생각하기(2차적 사고)`, `사람 대신 보상 구조 보기(인센티브 분석)`, `5 Whys`, `어디에서 문제가 생겼는지 찾기`

신규 추가 후보 (`pages/sections/prompt-snippets/`):
- [x] **4-S1.** `빙산 모델: 사건 아래 구조 찾기` (`iceberg-model.md`, 2026-12-25 완료)
- [x] **4-S2.** `강화·균형 루프: 악순환 끊고 선순환 만들기` (`feedback-loops.md`, 2026-12-25 완료)
- [x] **4-S3.** `응급처치의 역설: 임시방편 부작용 점검` (`fixes-that-fail.md`, 2026-12-25 완료)
- [x] **4-S4.** `레버리지 포인트: 적은 힘으로 구조 바꾸기` (`leverage-points.md`, 2026-12-25 완료)

---

## 6. 세션 이어가기(핸드오프) 안내

새 대화나 컨텍스트 확장 후 작업을 이어갈 때는 아래 순서로 진행합니다.

1. 이 체크리스트에서 미완료(`[ ]`) 중 가장 앞선 마일스톤을 확인합니다.
2. 사용자님이 **3번(참고 자료 보강 슬롯)**에 추가한 북마크가 있으면 원고 설계에 먼저 반영합니다.
3. 권장 분할 단위:
   - **배치 1**: `3-0(허브)` + `3-1 ~ 3-3(1부)` + 개념도 4종
   - **배치 2**: `3-4 ~ 3-6(2부)` + 개념도 3종
   - **배치 3**: `3-7 ~ 3-9(3부)` + 개념도 3종 + `3-10(동기화·검증)`
   - **배치 4**: `3-S1 ~ 3-S5` (`프롬프트 한 스푼` 연계)
   - **배치 5~8**: 4코스(시스템 사고) 동일 리듬으로 순차 진행
4. 각 배치 시작 전 수정 파일 목록과 검증 계획을 보고하고 사용자 승인을 받은 뒤 작업합니다.
