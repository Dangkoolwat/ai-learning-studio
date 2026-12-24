# 외부 스킬 기반 신규 콘텐츠 제작 체크리스트

> `/Users/sanghyoukjin/IdeaProjects/AI_Problem_Solving_Project/.skills`에서 선별한 아이디어를 `AI Learning Studio`에 맞게 재가공·제작하기 위한 작업 대장입니다.  
> 완료된 항목은 `[x]`로 표시하며, 상세 빌드·검증 로그는 날짜별 `agent-logs/YYYY-MM-DD-*/progress-log.md`에 기록합니다.

## 기본 작성 및 검토 원칙 (합의 기준)
- **함께 검토 후 반영**: 항목마다 `[구성안·초안 공유 → 사용자 검토 및 수정 → 명시적 승인 → 파일 반영·검증]` 순서로 1개씩 독립 사이클 진행
- **웹 AI 복붙형 재가공**: 로컬 파일 경로(`source/`, `data/`, `outputs/`), 스크립트, 자동 호출 등 CLI 전용 절차는 제거하고, 일반 사용자가 ChatGPT·Gemini 웹 채팅에 바로 붙여 쓰는 형태로 재설계
- **문체·가드레일**: `humanize-korean` 스킬을 적용한 자연스러운 한국어 작성을 원칙으로 하며, 쉬운 설명과 친절한 안내 문장 톤을 유지 (불필요한 `**` 볼드·과장·번역투·연결어미 뒤 쉼표 C-11·em dash 제거, 원문에 없는 수치·일정·후기 생성 금지 및 `[확인 필요]` 명시)
- **전문 용어 병기 및 풀어쓰기**: 전문 용어는 첫 등장 시 쉬운 한국어 표현 뒤에 괄호로 원문 또는 한자어를 필수 병기하며, 직역이 어색하면 쉬운 일상어로 풀어씀. **타이틀·카드 헤딩·메뉴 라벨 원칙**: `WOOP·SMART·OKR·GROW`처럼 이미 영문 약어 자체가 제목에 쓰이고 본문에서 풀네임을 설명하는 경우에는 레이아웃을 위해 제목에서는 약어를 간결하게 유지하고, `실행 의도(實行 意圖 · If-Then)`, `학습 목표 (Learning Goal)`, `만다라트(Mandal-Art)`, `유혹 묶기 (Temptation Bundling)`처럼 한국어 번역이 여러 갈래이거나 낯선 용어가 제목·카드 헤딩에 들어갈 때는 짧은 원문·한자어를 필수 병기함
- **출처·독립 재작성**: 원전 논문·서적·공식 문서를 확인해 독립 재작성하며, 미확인 사실·번역서 제목 추측 금지
- **검증 및 동기화**: `data/navigation.json` · `data/page-registry.json` · 섹션 허브 `.md` 동기화 → `build.py` · `--check` · `audit_prompts.py --strict` · `unittest` · 독립 상위 검증 `PASS` 후 `[x]` 갱신

---

## 선결 작업 · 메뉴 구조 정리
- [x] **0-1.** `프롬프트 한 스푼`에 `🎯 목표 & 실행` 그룹 신설 및 기존 4종(`파레토 80/20` · `아이젠하워 매트릭스` · `마감에서 거꾸로 계획하기` · `만다라트`) 이동 (`data/navigation.json`, `pages/sections/prompt-snippets.md`, 2026-12-24 완료)

---

## 1그룹 · 목표 & 실행 핵심 (`goal-achievement-toolkit`, 6개)
- [x] **1-1.** `WOOP & 실행 의도 (If-Then)` : 바람·기대 결과·내적 장애물·상황별 대응 계획 (`pages/sections/prompt-snippets/woop-if-then.md`, 2026-12-24 완료)
- [x] **1-2.** `SMART 목표` : 막연한 다짐을 구체성·확인 기준·현실성·기한으로 점검 (`pages/sections/prompt-snippets/smart-goals.md`, 2026-12-24 완료)
- [x] **1-3.** `개인용 OKR` : 방향(Objective)과 확인 기준(Key Result)을 할 일과 구분해 설계 (`pages/sections/prompt-snippets/personal-okr.md`, 2026-12-24 완료)
- [x] **1-4.** `학습 목표 (Learning Goal)` : 처음 해 보는 일에서 성과 부담 대신 알아볼 점을 목표로 설정 (`pages/sections/prompt-snippets/learning-goal.md`, 2026-12-24 완료)
- [x] **1-5.** `습관 설계 3종 (해빗 스태킹 · 유혹 묶기 · 새 출발 효과)` : 시작 시점 고르기·기존 행동 연결·즐거움 붙이기 (`pages/sections/prompt-snippets/habit-design.md`, 2026-12-24 완료)
- [x] **1-6.** `GROW 코칭 대화` : 막막할 때 4단계 질문으로 방향과 첫 행동 정리 (`pages/sections/prompt-snippets/grow-coaching.md` + 프로젝트·스킬 지침서 `pages/sections/ai-assistant/grow-coach.md`, 2026-12-24 완료)

## 2그룹 · 자료 조사 & 팩트 대조 (`research-toolkit` + `evidence-check`, 2개)
- [x] **2-1.** `공식 자료 vs 외부 평가 분리 리서치 브리핑` : 출처·기준일·확인 범위·사실/해석을 나눠 정리 (`pages/sections/prompt-snippets/research-briefing.md`, 2026-12-24 완료)
- [x] **2-2.** `문서·표 주장과 수치 대조하기` : 여러 자료를 일치·차이 발견·확인 필요 3분류로 대조 (`pages/sections/prompt-snippets/cross-check-docs.md`, 2026-12-24 완료)

## 3그룹 · 실전 기획 & 협업 글쓰기 (`planning-toolkit` + `workplace-toolkit`, 2개)
- [x] **3-1.** `상황별 1장 기획서 작성 도우미` : 서비스·행사·제휴·업무 개선·지역 활동 5유형 초안 + `'확인 필요'` 가드레일 (`pages/sections/ready-to-use/one-page-planner.md`, 2026-12-24 완료)
- [x] **3-2.** `거절·일정 조율 공식 (확인-사유-대안)` : 관계 상하지 않게 부탁을 거절하거나 마감·범위 조율 (`pages/sections/prompt-snippets/positive-no.md`, 2026-12-24 완료)

## 4그룹 · 사고 정리 빈틈 보강 (`thinking-toolkit`, 2개)
- [x] **4-1.** `친화도법 (親和圖法 · Affinity Diagram)` : 머릿속 생각을 다 적은 뒤 비슷한 것끼리 묶어 핵심 추리기 (`pages/sections/prompt-snippets/affinity-diagram.md`, 2026-12-24 완료)
- [x] **4-2.** `갭 분석 (Gap Analysis)` : 바라는 모습을 먼저 그리고 현재와의 차이를 목록화 (`pages/sections/prompt-snippets/gap-analysis.md`, 2026-12-24 완료)

## 5그룹 · 보너스 성인 학습법 (`learning-toolkit`, 선택 2개)
- [ ] **5-1.** `간격 반복 & 섞어서 풀기 (Spaced Repetition · Interleaving)` : 잊기 전에 복습하고 여러 유형을 섞어 연습 (`프롬프트 한 스푼` 또는 `바로 써보기`)
- [ ] **5-2.** `오답 원인 분류 & 단계별 힌트 받기` : 틀린 이유 진단과 힌트 중심 풀이 연습 (`프롬프트 한 스푼` 또는 `바로 써보기`)
