# 작업 진행 로그 (2026-12-23 · Gemini Neon)

## 작업 개요
- **요청**: 찰리 멍거의 멘탈 모델 자료를 바탕으로 Phase 1(트랙 A) `프롬프트 한 스푼` 신규 5종 추가, 추천 아이콘(`featured`) 설정, `humanize-korean` 기준 자연스러운 한국어 윤문.
- **위험도 및 Override 기록**:
  - 위험도: 높음 (신규 페이지 5종 생성 + `data/navigation.json`, `data/page-registry.json` 수정)
  - Override 사유: 사용자 명시적 승인("2번 트랙 에이부터 시작")에 따라 현재 모델(`Gemini Neon (Medium)`)로 구현 및 단일 세션 보상 검증(`Self Compensatory Verification`) 수행.

## 변경 내역
1. **신규 프롬프트 페이지 5종 작성** (`type: static-prompt`, 1차 원전 출처 표기, `humanize-korean` 적용)
   - `pages/sections/prompt-snippets/hammer-bias.md` — 내 직업·습관의 틀 깨기 · 망치를 든 사람 (`🧭 아이디어 & 판단`)
   - `pages/sections/prompt-snippets/circle-of-competence.md` — 내가 진짜 아는 범위 확인하기 · 능력 범위 (`🧭 아이디어 & 판단`, 추천)
   - `pages/sections/prompt-snippets/follow-incentives.md` — 사람 대신 보상 구조 보기 · 인센티브 분석 (`🧭 아이디어 & 판단`, 추천)
   - `pages/sections/prompt-snippets/margin-of-safety.md` — 계획의 안전마진 점검하기 · 안전마진 (`🔍 검토 & 문제 찾기`, 추천)
   - `pages/sections/prompt-snippets/lollapalooza-check.md` — 여러 편향이 겹쳤는지 멈춰 보기 · 롤라팔루자 점검 (`🧭 아이디어 & 판단`)
2. **메타데이터 및 허브 동기화**
   - `data/navigation.json`: 신규 5종 메뉴 등록 및 핵심 3종(`margin-of-safety`, `circle-of-competence`, `follow-incentives`) `"featured": true` 추천 아이콘 설정
   - `data/page-registry.json`: 신규 5종 페이지 등록 (`order` 126~130)
   - `pages/sections/prompt-snippets.md`: 목적별 가이드맵에 신규 5종 링크 반영

## 검증 결과 (단일 세션 보상 검증 · Self Compensatory)
- `python3 scripts/build.py`: Exit code 0 (Pages: 146, Routes: 146)
- `python3 scripts/audit_prompts.py`: Exit code 0 (146 markdown pages, 76 image assets 통과)
- `python3 -m unittest discover -s tests -v`: Exit code 0 (92 tests ran, OK, skipped=3 Playwright browser smoke tests)

## 후속 보강 (사용자 승인 반영)
- `pages/sections/prompt-snippets/lollapalooza-check.md`: `## '롤라팔루자'는 무슨 뜻인가요?` 독립 카드를 페이지 최상단으로 이동.
- `pages/sections/prompt-snippets/pareto-priority.md`: `## '파레토'는 누구인가요?` 최상단 독립 카드 배치, 바로 붙여 쓰는 한 줄·실전 예제 2건·인라인 칩 추가 프롬프트 보강, 하단 TIP 중복 제거.
- 신규 5개 페이지(`hammer-bias`, `circle-of-competence`, `follow-incentives`, `margin-of-safety`, `lollapalooza-check`): 찰리 멍거·워런 버핏·벤저민 그레이엄 첫 등장 시 원어 및 인물 소개 괄호 표기 통일.
- `pages/sections/prompt-snippets/lollapalooza-check.md`: `냉각 점검/브레이크/시간`, `전수 조사`, `3중첩` 등 딱딱한 표현을 쉬운 일상어로 교체.
- `docs/prompt-page-guidelines.md`: §4에 `쉬운 일상어 우선 및 전문 용어 괄호 병기 원칙`(영어 원어 기반 개념의 쉬운 한국어+괄호 병기 예시 포함) 추가.
- `프롬프트 한 스푼` 1순위 10개 페이지(`eisenhower-matrix`, `hanlons-razor`, `pasona-persuasion`, `scqa-framework`, `scamper`, `five-whys`, `thought-experiment`, `steelman`, `kpt-retrospective`, `sbi-feedback`): 최상단 인물·용어·약어 3줄 독립 소개 카드 추가.
- `프롬프트 한 스푼` 2순위 8개 페이지(`change-level`, `pre-mortem`, `listen-opposing`, `audit-assumptions`, `second-order-effect`, `detect-biases`, `decision-journal`, `reduce-hallucination`): 최상단 인물·용어·개념 3줄 독립 소개 카드 추가.
- `pages/sections/prompt-snippets/kpt-retrospective.md`: KPT 유래에 알리스테어 콕번(2001)과 아마노 마사루(2006)의 정립·보급 배경 보강.
- `프롬프트 한 스푼` 3순위 4개 페이지(`elevator-pitch`, `bab-storytelling`, `prep-framework`, `star-framework`): 최상단 용어·약어 3줄 독립 소개 카드 추가. (1·2·3순위 총 22개 + 파레토·롤라팔루자 = 24개 보강 완료)

## Phase 2 · 트랙 B (`AI와 함께 생각하기` 두 번째 정규 코스)
- 신규 10페이지 작성: `mental-models.md`(찰리 멍거 인물 소개·멘탈 모델 해설·9강 목차 허브) + `mental-models-hammer`, `latticework`, `competence`, `invert`, `incentives`, `opportunity-cost`, `safety-margin`, `misjudgment`, `lollapalooza` (홈쇼핑·‘AI 딸깍’ 고가 강의 사례 및 주간 점검 루틴 포함)
- 연동 업데이트: `pages/sections/thinking-with-ai.md`(두 번째 학습 주제 추가), `pages/sections/thinking-with-ai/references.md`(1차 원전 `[12]`~`[16]` 추가), `data/navigation.json`(추천 아이콘 3건 포함), `data/page-registry.json`(`order` 131~140)
- 최종 검증 (단일 세션 보상 검증 · Self Compensatory):
  - `python3 scripts/build.py`: Exit code 0 (Pages: 156, Routes: 156)
  - `python3 scripts/audit_prompts.py`: Exit code 0 (156 markdown pages, 76 image assets 통과)
  - `python3 -m unittest discover -s tests`: Exit code 0 (92 tests ran, OK, skipped=3)
- 후속 수정 (사용자 피드백 반영):
  - `mental-models.md` 제목을 `멘탈 모델 · 9가지 사고 틀`(15자)로 단축해 사이드바 레이아웃 정돈 (`navigation.json`, `page-registry.json` 동기화)
  - `mental-models.md`, `mental-models-hammer.md`, `mental-models-latticework.md`의 미지원 `>` 인용구 및 표 `<br>` 이스케이프 제거
  - `pages/sections/thinking-with-ai/references.md`에 `## 두 번째 수업 ‘멘탈 모델 · 9가지 사고 틀’ 제작 과정` 간략 소개 추가
  - 다중 코스 사이드바 레이아웃 개선 (안 2, 사용자 승인): `data/navigation.json`(`코스 1 · 제1원리 사고법`, `코스 2 · 멘탈 모델`, `1부~3부` 대칭 정리), `assets/js/navigation.js`(`is-course-header` 클래스 부여), `assets/css/site.css`(`data-lesson-groups` 한정 코스 구분선·강조 색상 스타일 추가)
  - 브라우저 교차 검증 PASS (`1440x900` 데스크톱): `/thinking-with-ai/mental-models/` 코스 헤더 강조·실선 분리·1~3부 아코디언·단줄 배지·본문 표 정상 렌더링 확인, `/prompt-snippets/lollapalooza-check/` 타 섹션 사이드 이펙트 0건 확인.
  - JS 하위 모듈 캐시 우회 보강: `assets/css/site.css`에 `:not(:has(.lesson-group-toggle))` 순수 CSS 선택자 및 `var(--site-border-hover)` 구분선 대비 적용.
  - 사이드바 제목 최종 정돈: 상단 헤더에서 `코스` 제거(`제1원리 사고법`, `멘탈 모델`), 멘탈 모델 01~09강 제목을 12~21자 단줄(`07. 완충지대 만들기` 등)로 동기화.

