# 프롬프트 한 스푼: 한국·중국 유래 기법 추가 백로그

작성일: 2026-12-27
상태: 후보 선정 완료, 페이지 작성 전 (모든 항목 미착수)
관련 문서: [thinking-with-ai-eastern-ideas.md](thinking-with-ai-eastern-ideas.md) (AI와 함께 생각하기 동양 사고법 아이디어, 확장 후보와 출처 검증 메모)

## 배경

- `프롬프트 한 스푼`(`prompt-snippets`)에는 일본 유래 기법(PASONA, 5 Whys, 피시본, KJ법, Shoshin, 만다라트, KPT 등)이 여럿 있습니다.
- 한국 유래는 역사 원리형 3종만 있습니다: [사명대사 프레임 역전](../pages/sections/prompt-snippets/frame-reversal-reply.md), [정약용 안설](../pages/sections/prompt-snippets/anseol-research-analysis.md), [조선 사간원](../pages/sections/prompt-snippets/saganwon-red-teaming.md).
- 중국 유래는 0종입니다. (`data/navigation.json` 키워드 검색 기준)
- 이 문서는 추가 후보와 작업 체크리스트입니다. 한 항목은 한 사람(에이전트)이 한 번에 하나씩 맡습니다.

## 작업 규칙 (모든 항목 공통)

작업 전 반드시 읽을 것: `AGENTS.md`, `docs/prompt-page-guidelines.md`, `docs/content-guidelines.md`.

- [ ] 사용자에게 수정 범위와 검증 계획을 보고하고 명시적 승인(`진행해` 등)을 받은 뒤 파일을 수정한다.
- [ ] 페이지 유형은 `static-prompt`로 한다. 새 유형은 만들지 않는다.
- [ ] 같은 그룹의 기존 페이지 1개를 골라 구조(제목, 바로 붙여 쓰는 한 줄, 3단계 한눈에 보기, 상황별 예제 2개 이상, `source` 메타)를 그대로 따른다.
- [ ] 수정 전 `git log -p -n 3`으로 최근 변경과 사용자 커스텀 메타데이터를 확인한다.
- [ ] 출처(`source`)는 실제 문헌, 기관, 인물로 확인한 뒤 적는다. 확인 못 한 내용은 `확인 필요`로 표시하고 단정하지 않는다.
- [ ] 한글 본문, 제목, `description`은 `humanize-korean` 스킬로 다듬는다. 인물 소개에서 `그는`, `그의` 같은 3인칭 대명사를 쓰지 않는다.
- [ ] 페이지 파일: `pages/sections/prompt-snippets/<slug>.md`
- [ ] `data/navigation.json`의 `prompt-snippets` 섹션에 항목을 추가한다 (`id`, `label`, `description`, `route`, `group`). 기존 항목 형식을 참고한다.
- [ ] `data/page-registry.json`에 같은 제목과 설명으로 등록한다. 제목과 설명문은 navigation과 동기화한다 (`core/data_consistency.py`).
- [ ] 이미지를 추가했다면 `python3 scripts/optimize_images.py --replace`를 실행한다.
- [ ] `python3 scripts/build.py`로 빌드가 통과하는지 확인한다. `dist/`는 직접 수정하지 않는다.
- [ ] `python3 scripts/audit_prompts.py`로 프롬프트 적합성을 점검한다.
- [ ] 브라우저에서 새 페이지와 같은 그룹 목록 화면을 확인한다.
- [ ] `agent-logs/YYYY-MM-DD-모델이름/progress-log.md`에 작업 내용과 검증 결과를 기록한다.
- [ ] 아래 해당 항목의 체크박스를 완료로 바꾸고, 담당자와 날짜를 적는다.
- [ ] `git commit`, `git push`는 사용자가 따로 지시할 때만 한다.

## 후보 목록

우선순위 1~4는 먼저 도입을 권장하는 항목입니다.

### 한국 유래

- [x] **P1. 블루오션 ERRC 그리드** (김위찬·르네 마보안)
  - slug 제안: `blue-ocean-errc`
  - 그룹: `⚖️ 의사결정 & 비즈니스 전략`
  - 핵심: 업계 당연 요소를 제거(Eliminate), 감소(Reduce), 증가(Raise), 창조(Create) 4칸으로 재편해 차별화안을 만든다.
  - 중복 점검: SWOT, 포터 5요인, 가치사슬, BCG와 역할이 다름을 본문에 짧게 연결한다.
  - 담당/날짜: Gemini Helium / 2026-12-27 (페이지·개념도 WebP·빌드 완료)
- [x] **P4a. 원효대사 화쟁(和諍) 중재 분석**
  - slug 제안: `hwajaeng-mediation`
  - 그룹: `⚖️ 의사결정 & 비즈니스 전략`
  - 핵심: 대립 주장 각각이 참이 되는 조건, 숨은 기준 차이, 상위 통합안을 도출한다.
  - 중복 점검: 강철인간 논증(반론 강화), 야누스 사고(양립 해법)와 구분한다.
  - 담당/날짜: Gemini Helium / 2026-12-27 (원효대사 존칭·스토리텔링 보강 + 개념도 WebP·빌드 완료)
- [x] **류성룡 징비록(懲毖錄) 실패 회고** (P4a와 택일 가능, 둘 다 해도 됨)
  - slug 제안: `jingbirok-postmortem`
  - 그룹: `🪞 회고 & 경험 자산화`
  - 핵심: 사실 기록, 나의 판단과 구조적 허점(懲), 재발 방지 장치(毖) 3단계.
  - 중복 점검: KPT(가벼운 회고), 사전 부검(실패 전 가정)과 구분한다.
  - 담당/날짜: Gemini Helium / 2026-12-27 (출처 검증 + 개념도 WebP·빌드 완료)
- [x] 추격·도약 전략 3대 경로 (이근, Catch-up Cycle)
  - slug 제안: `catch-up-strategy`
  - 그룹: `⚖️ 의사결정 & 비즈니스 전략`
  - 핵심: 경로추종, 경로생략, 경로창출 중 후발주자의 선택.
  - 주의: 이론 용어와 출처 확인 완료 (이근 교수 직함·저서·AI 시대 기고 논조 반영).
  - 담당/날짜: Gemini Helium / 2026-12-28 (페이지 보강·프롬프트 6종·카드 정비·featured 등록·푸시 완료 `2836ac6`)
- [x] 박지원 법고창신(法古創新) 리뉴얼 분석
  - slug 제안: `beopgo-changsin`
  - 그룹: `💡 발상 전환 & 아이디어`
  - 핵심: 지켜야 할 본질과 관성 형식을 분리하고 본질을 살린 새 버전을 설계한다.
  - 참고: [연암 박지원 글쓰기 편](/writing-masters/park-jiwon-observation/)은 상투어와 관찰을 다루며, 이 페이지는 기존 방식의 개선과 시험을 다룬다.
  - 담당/날짜: Codex / 2026-12-29 ([페이지](../pages/sections/prompt-snippets/beopgo-changsin.md) 작성)
- [ ] 세종 공법(貢法) 여론조사·시범 검증
  - slug 제안: `gongbeop-pilot-check`
  - 그룹: `🛡️ 반론 검증 & 아첨 차단`
  - 핵심: 이해관계자별 찬반 시뮬레이션과 소규모 파일럿 조건 설계.
  - 주의: 역사 수치(예: 여론조사 규모)는 실록 등 1차 출처로 확인 후 기재.
  - 담당/날짜:
- [x] 51%와 두터움 · 우위 누적 전략 (이창호) 프레임 전환 (한국 바둑)
  - slug 제안: `baduk-51-percent`
  - 그룹: `⚖️ 의사결정 & 비즈니스 전략`
  - 핵심: 100:0 난전(대박·완벽주의)을 반집 승부(51% 우위 누적)로 재정의하고 실패 타격이 적은 두터운 수를 고른다.
  - 중복 점검: 프레임 역전 응수(협상 말싸움), 안전마진(그레이엄)과 구분한다.
  - 주의: 《이창호의 부득탐승(不得貪勝)》(라이프맵, 2011) 및 2005년 상하이 대첩 기록 검증 완료.
  - 담당/날짜: Gemini Helium / 2026-12-27 (스토리텔링 + 개념도 WebP·빌드 완료)
- [ ] 바둑 사석(捨石) 작전 · 일부러 내주고 선수 잡기
  - slug 제안: `baduk-sacrifice-stone`
  - 그룹: `⚖️ 의사결정 & 비즈니스 전략` 또는 `📣 말하기 · 설득 · 응수`
  - 핵심: 지킬 핵심 1개와 기꺼이 내줄 사석 2개를 설계해 시간·예산·주도권(선수)을 확보한다.
  - 중복 점검: 트레이드오프(포기할 것 확인)와 구분해 능동적 주도권 설계에 초점.
  - 담당/날짜:

### 중국 유래

- [ ] **P2. 복판(复盘) 4단계 회고**
  - slug 제안: `fupan-retrospective`
  - 그룹: `🪞 회고 & 경험 자산화`
  - 핵심: 목표 회고, 결과 대조, 주관·객관 원인 분리, 재사용할 규율 도출.
  - 중복 점검: KPT, 예측 차이 회고, 의사결정 일지와 구분한다.
  - 주의: 레노버 체계화, 알리바바 등 활용 사례 서술은 출처 확인 후 기재.
  - 담당/날짜:
- [x] **P3. 오사칠계(五事七計) · 승산 진단 (손자병법)**
  - slug 제안: `sunzi-five-factors`
  - 그룹: `⚖️ 의사결정 & 비즈니스 전략`
  - 핵심: 도, 천, 지, 장, 법 5축으로 시작 전 승산을 점검한다.
  - 주의: 원문 해석은 『손자병법』 시계편 기준으로 확인한다.
  - 담당/날짜: Gemini Helium / 2026-12-30 (초안 작성 + 시계편·군형편·모공편 검증 + 개념도·요약 배너 WebP 2장 반영)
- [x] 기승전결(起承轉結) 4단 구성
  - slug 제안: `gi-seung-jeon-gyeol`
  - 그룹: `📣 말하기 · 설득 · 응수`
  - 핵심: 글과 발표에서 '전(轉)'을 의도적으로 설계한다.
  - 중복 점검: PREP, SCQA, 피라미드와 용도 차이를 밝힌다.
  - 담당/날짜: Gemini Helium / 2026-12-27 (당나라 절구·맹호연 《춘효》 유래 + 개념도 WebP·빌드 완료)
- [ ] 한비자 형명참동(形名參同) 약속·실적 대조
  - slug 제안: `hanfei-xingming`
  - 그룹: `🔎 사실 확인 & 자료 리서치` 또는 `🛡️ 반론 검증 & 아첨 차단`
  - 핵심: 내세운 명분과 실제 근거, 실행 조건을 대조한다.
  - 중복 점검: 문서·표 주장 대조(`cross-check-docs`)와 구분한다.
  - 담당/날짜:
- [ ] 주역 물극필반(物極必反) 강점 임계점 점검
  - slug 제안: `wuji-bifan`
  - 그룹: `🧩 원인 분석 & 구조 분해`
  - 핵심: 성공 방식이 과해졌을 때의 부작용과 균형점을 점검한다.
  - 중복 점검: 응급처치 역설, 피드백 루프와 구분한다.
  - 담당/날짜:
- [ ] 대학 본말선후(本末先後) 순서 재정렬
  - slug 제안: `benmo-xianhou`
  - 그룹: `🎯 목표 설정 & 실행 관리`
  - 핵심: 근본과 지엽, 선행과 후속을 갈라 힘 쓸 곳을 정한다.
  - 중복 점검: 파레토, 아이젠하워, 역방향 계획과 구분한다.
  - 담당/날짜:

## 미확인 사항 (착수 전 확인)

- 각 기법의 출처, 인명, 연도, 수치는 이 문서 작성 시점에 웹 검증을 하지 않았다. `미확인(Unverified)`.
- 그룹 배치는 제안일 뿐이다. 기존 그룹 안에서 중복 여부를 담당자가 다시 점검한다.
- 후보 중 일부가 이미 비슷한 페이지로 존재하는지는 `data/navigation.json`의 `prompt-snippets` 섹션에서 다시 확인한다.

## 진행 현황

| 항목 | 담당 | 상태 | 비고 |
| :--- | :--- | :--- | :--- |
| P1 ERRC | Gemini Helium | 완료 | [blue-ocean-errc.md](../pages/sections/prompt-snippets/blue-ocean-errc.md) + 개념도 WebP 반영 |
| P2 복판 |  | 대기 |  |
| P3 오사칠계 | Gemini Helium | 완료 | [sunzi-five-factors.md](../pages/sections/prompt-snippets/sunzi-five-factors.md) + 개념도·요약 배너 WebP 2장 반영 |
| P4 화쟁/징비록 | Gemini Helium | 모두 완료 | [hwajaeng-mediation.md](../pages/sections/prompt-snippets/hwajaeng-mediation.md) · [jingbirok-postmortem.md](../pages/sections/prompt-snippets/jingbirok-postmortem.md) |
