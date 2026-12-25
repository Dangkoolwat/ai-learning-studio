# 사고 모델 및 에디토리얼 인포그래픽 확장 체크리스트 (Track A~D)

> **작성일**: 2026-12-25  
> **참고 계기**: `@Ivybest666` X 게시물 *10个打破平庸的顶级思维模型* (2026-12-24, 10대 사고 모델 및 에디토리얼 지식 카드 인포그래픽 포맷)  
> **목표**: 기존 보유 콘텐츠(제1원리·역방향·2차적 사고·능력 범위·시스템 사고·메타인지)와 중복되지 않는 공백 영역을 메우고, 프롬프트 한 스푼 → 이미지 인포그래픽 → 통합 진단 허브 → 6코스 커리큘럼으로 단계 확장합니다.

---

## 0. 공통 작성 및 품질 원칙

- [ ] **1차 원전 기반 독자 작성**: X 게시물 문구나 구성을 번역·복제하지 않고, 원전(윌리엄 오컴, 나심 탈레브, 토머스 베이즈, 애니 듀크, 빌프레도 파레토, 크리스 앤더슨, 이고르 그로스만 등)을 근거로 한국어 입문자 눈높이 해설과 독자 프롬프트를 작성한다.
- [ ] **프롬프트 마크다운 규격 준수** (`docs/prompt-page-guidelines.md`):
  - 쉬운 일상어 우선 + 전문 용어 첫 등장 시 괄호 병기
  - 본문·목록·프롬프트 내부 불필요한 볼드(`**`) 금지, `- 옵션명: 설명` 단일 라인 통일
  - 자유 텍스트 입력 칩 양쪽 따옴표 필수(`"[여기에 입력]"`), 드롭다운 내 `"[자유 입력]"` 생성 금지
  - 구도/비율 1순위(`원본 사진 비율 유지` 등), `Source`는 카드 박스 바깥 독립 분리 유지
- [ ] **데이터 무결성 동기화** (`docs/content-guidelines.md`):
  - 모든 신규·수정 페이지는 `pages/` 마크다운, `data/navigation.json`, `data/page-registry.json`, 해당 섹션 허브(`.md`)의 제목·설명·경로(kebab-case + trailing slash)를 100% 일치시킨다.
- [ ] **사전 Git 선조사**: 기존 파일 수정 전 최근 3개 커밋(`git log -p -n 3`)을 확인해 사용자 커스텀 메타데이터를 보존한다.
- [ ] **신규 이미지 최적화**: 이미지 추가 시 `assets/images/<상위메뉴>/<페이지명>/` 배치 후 `python3 scripts/optimize_images.py --replace` 실행(WebP, 파일당 1MB 이하).

---

## Phase 1 · Track A: `prompt-snippets` 공백 사고 모델 5종 추가

> **유형**: `static-prompt`  
> **참고 패턴**: `pages/sections/prompt-snippets/janusian-thinking.md`, `hanlons-razor.md`, `margin-of-safety.md`

### A-1. 오컴의 면도날 (Occam's Razor)
- [x] **페이지 작성**: `pages/sections/prompt-snippets/occams-razor.md`
  - **경로 / ID**: `/prompt-snippets/occams-razor/` · `prompt-snippets-occams-razor`
  - **배치 그룹**: `🔍 검토 & 문제 찾기` (확정 반영)
  - **핵심 구성**:
    - 개념 유래 (윌리엄 오컴의 검약 원리, 불필요한 가정·절차·기능 덜어내기)
    - 바로 붙여 쓰는 한 줄 (가장 적은 가정으로 설명되는 핵심 원인·구조 추리기)
    - 대표 프롬프트: 복잡한 기획·문제 원인에서 군더더기 전제 덜어내기
    - 추가 프롬프트: 업무 절차·기능·문서 감산 점검 ("없애도 무너지지 않는 요소" vs "핵심 뼈대")
  - **원전 참고**: William of Ockham (14세기 검약 원리) 관련 1차/학술 참고 문헌 확인
  - **상호 링크**: `hanlons-razor` (두 면도날 시리즈), `audit-assumptions`, `pareto-priority`
- [x] **기존 페이지 상호 링크 보강**: `pages/sections/prompt-snippets/hanlons-razor.md`의 "함께 사용하면 좋은 프롬프트"에 `occams-razor` 추가 완료

### A-2. 안티프래질 & 바벨 전략 (Antifragility & Barbell Strategy)
- [x] **페이지 작성**: `pages/sections/prompt-snippets/antifragile-barbell.md`
  - **경로 / ID**: `/prompt-snippets/antifragile-barbell/` · `prompt-snippets-antifragile-barbell`
  - **배치 그룹**: `🧭 아이디어 & 판단` (확정 반영)
  - **핵심 구성**:
    - 개념 유래 (나심 니콜라스 탈레브 《안티프래질》: 취약 vs 강건 vs 안티프래질, 90/10 바벨 전략)
    - 바로 붙여 쓰는 한 줄 (단일 의존 취약점 찾고 작은 비대칭 실험으로 바꾸기)
    - 대표 프롬프트: 내 일·수입·학습의 취약 구조 진단 + 85~90% 안전판 & 10~15% 비대칭 실험 설계
    - 추가 프롬프트: 하방 제한·상방 무한(Asymmetric Payoff) 소규모 실험 아이디어 설계기
  - **원전 참고**: Nassim Nicholas Taleb (2012), *Antifragile: Things That Gain from Disorder*
  - **상호 링크**: `margin-of-safety` (방어적 완충지대 → 충격 활용 구조로 확장), `pre-mortem`, `evaluate-tradeoff`

### A-3. 베이즈 업데이트 & 기댓값 사고 (Bayesian Updating & Expected Value)
- [x] **페이지 작성**: `pages/sections/prompt-snippets/bayesian-expected-value.md`
  - **경로 / ID**: `/prompt-snippets/bayesian-expected-value/` · `prompt-snippets-bayesian-expected-value`
  - **배치 그룹**: `🔍 검토 & 문제 찾기` (확정 반영)
  - **핵심 구성**:
    - 개념 유래 (토머스 베이즈의 사후 확률 갱신, 기댓값 = 승률 × 손익비, 애니 듀크의 결과 편향 `Resulting`)
    - 바로 붙여 쓰는 한 줄 (흑백 확신 대신 초기 확률 적고 새 증거로 확률 조정하기)
    - 대표 프롬프트: 새 증거 반영 베이즈 확률 업데이트 + 기댓값(승률·손익비) 비교표 작성
    - 추가 프롬프트: 결과 편향(Resulting) 걷어내기 (운과 판단 과정 분리 회고)
  - **원전 참고**: Thomas Bayes (1763), Annie Duke (2018) *Thinking in Bets*
  - **상호 링크**: `outside-view-baserate`, `confidence-calibration`, `prediction-gap-review`, `decision-journal`

### A-4. 멱법칙 & 강점 집중 전략 (Power Law & Asymmetric Focus)
- [x] **페이지 작성**: `pages/sections/prompt-snippets/power-law-focus.md`
  - **경로 / ID**: `/prompt-snippets/power-law-focus/` · `prompt-snippets-power-law-focus`
  - **배치 그룹**: `🎯 목표 & 실행` (확정 반영)
  - **핵심 구성**:
    - 개념 유래 (정규분포 vs 멱법칙 분포, 소수의 극값이 전체 성과를 좌우하는 구조, 롱테일 탐색 후 집중)
    - 바로 붙여 쓰는 한 줄 (평균 경쟁 구간과 한 점 돌파 구간 구분하기)
    - 대표 프롬프트: 내 목표·커리어·콘텐츠의 분포 성격 판별 + 약점 보완 대신 뾰족한 강점(스파이크) 집중 계획
    - 추가 프롬프트: 저비용 다중 탐색 → 반응이 터진 1곳에 자원 집중(Explore-Exploit) 로드맵 설계
  - **원전 참고**: Vilfredo Pareto (1896), Chris Anderson (2006) *The Long Tail*, Nassim Taleb (Extremistan vs Mediocristan)
  - **상호 링크**: `pareto-priority` (단순 80/20 우선순위 정리에서 전략적 극값 집중으로 확장), `antifragile-barbell`, `experience-to-asset`

### A-5. 솔로몬의 역설 · 자기 거리두기 (Self-Distancing)
- [x] **페이지 작성**: `pages/sections/prompt-snippets/self-distancing.md`
  - **경로 / ID**: `/prompt-snippets/self-distancing/` · `prompt-snippets-self-distancing`
  - **배치 그룹**: `🧭 아이디어 & 판단` (확정 반영)
  - **핵심 구성**:
    - 개념 유래 (이고르 그로스만·이선 크로스 연구: 남의 고민에는 현명하지만 내 고민에는 흔들리는 '솔로몬의 역설'과 3인칭 자기 거리두기)
    - 바로 붙여 쓰는 한 줄 ("가장 친한 친구가 같은 상황이라면?" 시선 전환)
    - 대표 프롬프트: 내 고민을 친구 사례로 치환해 감정·매몰비용·체면 걷어내고 객관적 조언 뽑기
    - 추가 프롬프트: 10분·10개월·10년 시간 거리두기(10-10-10)와 결합한 판단 점검
  - **원전 참고**: Igor Grossmann & Ethan Kross (2014), *Exploring Solomon's Paradox*, Psychological Science
  - **상호 링크**: `change-perspective`, `janusian-thinking`, `decision-journal`, `detect-biases`

### Phase 1 통합 동기화 및 검증
- [x] `data/navigation.json`에 5개 항목 등록 (그룹·순서·설명 동기화)
- [x] `data/page-registry.json`에 5개 항목 등록
- [x] `pages/sections/prompt-snippets.md` 허브 요약·카운트 갱신 여부 확인 및 반영
- [x] `python3 scripts/audit_prompts.py` 통과
- [x] `python3 scripts/build.py` 및 `pytest` 통과
- [x] 브라우저로 신규 페이지 및 사이드바 아코디언 렌더링 교차 점검

---

## Phase 2 · Track B: `image-ai` 에디토리얼 지식 인포그래픽 프롬프트 추가

> **유형**: `prompt-builder` (또는 인라인 콤보박스 `static-prompt` 확정)  
> **참고 패턴**: `pages/sections/image-ai/recipe-infographic.md`, `palmistry-infographic.md`

### B-1. 페이지 및 프롬프트 설계
- [x] **페이지 유형 확정**: `static-prompt` (인라인 스마트 콤보박스 칩 방식) 확정
- [x] **페이지 작성**: `pages/sections/image-ai/knowledge-card-infographic.md`
  - **경로 / ID**: `/image-ai/knowledge-card-infographic/` · `image-ai-knowledge-card-infographic`
  - **배치 그룹**: `📊 인포그래픽·타이포·콜라주`
  - **입력/선택 옵션 설계**:
    - 주제·개념명 (예: 제1원리 사고법, 회의 잘하는 5가지 원칙, 독서 핵심 요약)
    - 핵심 내용 입력 (자동 정리 모드 또는 3~5개 포인트 직접 입력)
    - 컬러 팔레트 선택 (`에디토리얼 네이비·테라코타` / `모던 차콜·세이지 그린` / `따뜻한 크림·버건디` / `클린 화이트·코발트 블루`)
    - 화면 비율 선택 (`3:4 (세로 포스터·블로그 저장용)` / `9:16 (모바일·카드뉴스)` / `4:5 (인스타그램 피드)` / `1:1 (정방형 피드)`)
  - **레이아웃 프롬프트 핵심**:
    - 원작자 고유 브랜드 요소(`by@Ivy`, `IVY 10` 등) 완전 배제, 범용 잡지형 에디토리얼 지식 포스터 원리로 재설계
    - 상단 제목·부제 배너 → 핵심 요약 스트립 + 키워드 3~4개 → 5개 핵심 원칙(2×2 그리드 + 하단 와이드 블록) + 각 블록별 맞춤 미니 도식(막대 비교, 깔때기, 체크리스트, 2×2 매트릭스, 순환도) 자동 배치
    - 한글 타이포그래피 가독성 및 오탈자 방지 지침 포함

### B-2. 예시 이미지 및 동기화·검증
- [ ] *(후속 보류 - 2026-12-25 이미지 생성 모델 HTTP 503으로 추후 추가)* 샘플 인포그래픽 예시 이미지 1~2장 제작 후 `assets/images/image-ai/knowledge-card-infographic/` 저장
- [ ] *(후속 보류)* `python3 scripts/optimize_images.py --replace` 실행 (신규 파일만 WebP 변환, 파일당 1MB 이하 확인)
- [ ] *(후속 보류)* Frontmatter `preview:` 경로 연결 및 실존 확인
- [x] `data/navigation.json`, `data/page-registry.json` 동기화 (`pages/sections/image-ai.md`는 개요 허브로 무변경 확인)
- [x] `python3 scripts/audit_prompts.py`, `python3 scripts/build.py`, `pytest`, 브라우저 렌더링 점검 완료

---

## Phase 3 · Track D: 사고 모델 자동 추천 & 교차 진단 허브 추가

> **목적**: 사이트 내 수십 개 사고 모델(기존 1~5코스 + Phase 1 신규 5종) 중 사용자의 현재 고민에 가장 적합한 렌즈 2~3개를 AI가 골라 교차 진단하고, 관련 심화 페이지로 연결하는 허브 프롬프트 제공

### D-1. 배치 및 유형 확정
- [ ] **배치 섹션 결정**:
  - 옵션 1: `ai-assistant` (나만의 AI 만들기 · 프로젝트/스킬 지침서, `markdown-prompt` 또는 `static-prompt`)
  - 옵션 2: `ready-to-use` (바로 써보기 · 1회용 고민 진단기, `static-prompt` 또는 `prompt-builder`)
  - 옵션 3: `ready-to-use` 1회용 버전 + `ai-assistant` 상시 파트너 버전 2종 연계

### D-2. 콘텐츠 작성 및 동기화·검증
- [ ] **페이지 작성**: (확정 경로 예: `pages/sections/ai-assistant/mental-model-advisor.md` 또는 `pages/sections/ready-to-use/mental-model-diagnosis.md`)
  - **핵심 구성**:
    - 10대 핵심 사고 모델 라우팅 기준표 (상황 유형별 적합 렌즈 매핑: 제1원리, 역방향, 2차적 사고, 오컴의 면도날, 능력 범위, 시스템 사고, 베이즈·기댓값, 안티프래질·바벨, 메타인지·자기 거리두기, 멱법칙)
    - 1단계 상황 파악(역질문 2~3개) → 2단계 최적 렌즈 2~3개 선정 및 이유 설명 → 3단계 렌즈별 교차 진단 → 4단계 오늘 실행할 작은 검증 행동 1가지 제안
    - 환각 방지 및 AI 동조 경계 지침 포함
    - 사이트 내 관련 `prompt-snippets` 및 `thinking-with-ai` 페이지 링크 안내
- [ ] `data/navigation.json`, `data/page-registry.json`, 해당 섹션 허브(`.md`) 동기화
- [ ] `python3 scripts/audit_prompts.py`, `python3 scripts/build.py`, `pytest`, 브라우저 렌더링 점검

---

## Phase 4 · Track C: `thinking-with-ai` 6코스 신설 (허브 1 + 9강)

> **가칭**: `6코스 · 불확실성 시대의 판단과 전략`  
> **참고 패턴**: `thinking-with-ai` 2코스(`mental-models`), 4코스(`systems-thinking`), 5코스(`thinking-fast-slow`) 구조와 톤 통일

### C-1. 코스 설계 및 허브
- [ ] **코스 구조·슬러그·학습 흐름 확정**: 1~5코스와의 중복 최소화 및 연결 지도 설계
- [ ] **6코스 허브 작성**: `pages/sections/thinking-with-ai/uncertainty-strategy.md` (`/thinking-with-ai/uncertainty-strategy/`)
  - 코스 개요, 3부 로드맵 표, 1~5코스와의 차이, 각 강별 학습 목표 및 연계 한 스푼 매핑

### C-2. 1부 · 덜어내고 본질만 남기기 (01~02강)
- [ ] **01강**: `uncertainty-strategy-occams-razor.md` - 복잡한 계획이 무너지는 이유와 오컴의 면도날
- [ ] **02강**: `uncertainty-strategy-simple-causes.md` - 음모 대신 실수와 구조부터 보기 (한론의 면도날과 감산 점검)

### C-3. 2부 · 확률로 생각하고 증거로 고치기 (03~05강)
- [ ] **03강**: `uncertainty-strategy-probabilistic.md` - 된다·안 된다 대신 확률로 말하기
- [ ] **04강**: `uncertainty-strategy-bayesian.md` - 새 증거가 들어올 때 판단 고치기 (베이즈 업데이트)
- [ ] **05강**: `uncertainty-strategy-expected-value.md` - 승률×손익비(기댓값)와 운·과정 분리하기 (결과 편향)

### C-4. 3부 · 흔들림을 기회로 바꾸는 전략 (06~09강)
- [ ] **06강**: `uncertainty-strategy-antifragile.md` - 버티는 것(강건함)을 넘어 흔들릴수록 강해지기 (안티프래질)
- [ ] **07강**: `uncertainty-strategy-barbell.md` - 90/10 바벨 전략과 손실 제한·상방 무한 실험 설계
- [ ] **08강**: `uncertainty-strategy-power-law.md` - 평균의 세계 vs 멱법칙의 세계, 약점 보완 대신 강점 집중
- [ ] **09강**: `uncertainty-strategy-playbook.md` - 내 일·학습의 불확실성 전략 지도 한 장 완성 (종합 워크시트 + AI 코치)

### C-5. 부록·허브 동기화 및 전체 검증
- [ ] `pages/sections/thinking-with-ai/references.md`에 6코스 1차 참고 문헌 추가 및 총 건수 갱신
- [ ] `pages/sections/thinking-with-ai.md` 메인 섹션 허브에 6코스 카드·설명 추가
- [ ] `data/navigation.json`, `data/page-registry.json` 전체 10개 페이지 동기화
- [ ] `python3 scripts/audit_prompts.py`, `python3 scripts/build.py`, `pytest` 통과
- [ ] 브라우저로 6코스 허브·사이드바 코스 아코디언·표/카드 레이아웃 전수 점검

---

## 5. Phase별 완료 게이트 (Definition of Done)

각 Phase를 마칠 때마다 아래 5가지를 모두 확인한 뒤 완료 처리한다.

- [x] **Phase 1 완료 게이트**: `audit_prompts.py` + `build.py` + `pytest` + 브라우저 점검 + `progress-log.md` 기록
- [x] **Phase 2 완료 게이트 (페이지 완성·샘플 이미지 추후 추가)**: `audit_prompts.py` + `build.py` + `pytest` + 브라우저 점검 + `progress-log.md` 기록 *(샘플 WebP 이미지는 B-2 후속 항목으로 추적)*
- [ ] **Phase 3 완료 게이트**: `audit_prompts.py` + `build.py` + `pytest` + 브라우저 점검 + `progress-log.md` 기록
- [ ] **Phase 4 완료 게이트**: `audit_prompts.py` + `build.py` + `pytest` + 브라우저 점검 + `references.md` 갱신 + `progress-log.md` 기록
