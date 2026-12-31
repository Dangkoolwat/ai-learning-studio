# 작업 진행 로그 (2026-12-31)

## 작업 개요
- **요청**: `프롬프트 한 스푼(prompt-snippets)`의 `⚖️ 의사결정 & 비즈니스 전략` (20개) 그룹을 목적별 2개 그룹(1안)으로 세분화
- **위험도**: 중간 위험 (Medium) — 라우트·URL·JSON 스키마·공통 템플릿/CSS 변경 없음
- **사전 승인**: 사용자 명시적 승인(`진행`) 확인 후 실행

## 변경 내역
1. `data/navigation.json`
   - `⚖️ 의사결정 & 비즈니스 전략` (20개) → 2개 그룹으로 분리 및 그룹별 연속 정렬 (총 10개 → 11개 그룹)
   - `⚖️ 의사결정 & 판단 기준` (11개): `compare-analyze`, `evaluate-tradeoff`, `second-order-effect`, `follow-incentives`, `occams-razor`, `outside-view-baserate`, `bayesian-expected-value`, `antifragile-barbell`, `hwajaeng-mediation`, `raft-simile`, `one-way-two-way-doors`
   - `♟️ 비즈니스 & 경쟁 전략` (9개): `gap-analysis`, `catch-up-strategy`, `tanker-bypass`, `dynamic-swot`, `porters-five-forces`, `value-chain-analysis`, `blue-ocean-errc`, `baduk-51-percent`, `sunzi-five-factors`
   - `id`, `label`, `description`, `route` 변경 없음
2. `pages/sections/prompt-snippets.md`
   - `목적별 프롬프트 가이드맵 (10개 분류)` → `(11개 분류)`로 갱신
   - 기존 1개 항목을 `⚖️ 의사결정 & 판단 기준` / `♟️ 비즈니스 & 경쟁 전략` 2개 항목으로 분리 (`humanize-korean` 기준 문장 점검)
   - 1차 독립 검증 피드백 반영: 47행 끝부분 조사 오타(`가 모여 있습니다.` → `이 모여 있습니다.`) 수정

## 검증 결과
- **상태**: PASS
- **검증 모드**: 독립 상위 검증 (Independent Higher-Tier, subagent `5eae4c2d-0138-483b-a1ba-5d020cec8e82`) + 로컬 빌드/테스트/감사 실행
- **기준 커밋 / 작업 트리**: `f8fd751` (기존 미커밋 항목 `agent-logs/2026-12-30-gpt-6/progress-log.md`, `_workspace/` 유지)
- **실행 검증 증적**:
  - `python3 scripts/build.py`: Exit 0 (Pages: 304, Assets: 235, Routes: 304, 수정 후 재빌드 포함)
  - `python3 -m unittest discover -s tests`: Exit 0 (`Ran 112 tests in 30.507s`, `OK (skipped=5)`)
  - `python3 scripts/audit_prompts.py`: Exit 0 (`Audited 304 markdown pages and 225 image assets`)
  - 산출물 점검: `dist/prompt-snippets/index.html`에 새 그룹명 2종과 `11개 분류` 반영, 구 그룹명(`의사결정 & 비즈니스 전략`) 잔존 0건 확인
- **독립 검증 결과**: 1차 FAIL(47행 조사 오타 1건) → 수정·재빌드 후 2차 재검증 최종 `PASS`

---

## 작업 2: 7코스 「동양의 사고법」 Phase 0 사전 조사 및 제작 기반 확정

### 작업 개요
- **요청**: 7코스 「동양의 사고법」 Phase 0 산출물 3종(`docs/plans/eastern-thinking/`) 작성 및 1차 원전·기존 저장소 대조 검증 (실제 서비스 페이지·JSON·이미지·커밋/푸시 미진행)
- **위험도**: 중간 위험 (Medium) — 내부 기획 문서 신규 생성, 서비스 파일 무변경
- **사전 승인**: 사용자 명시적 승인 및 산출물 저장 구조·Bastani 외(2025) 인용 방향 확정 후 실행

### 생성 산출물 (3개)
1. `docs/plans/eastern-thinking/blueprint.md` — 7코스 최종 기획·집필 기준, 3부 9강(10페이지) URL·`registry_id` 설계, 기존 1~6코스·`prompt-snippets` 35개 경로 실물 대조표, 대표 실습 A·B·C 및 06강 프롬프트, AI 없는 30초 질문, 신규 스니펫 5종 우선순위, 시각 자료 및 Phase 1~3 계획
2. `docs/plans/eastern-thinking/master-sheet.md` — 2주 공통 프로젝트 기본 설정, 4인 등장인물(관찰 행동 중심), 전체 시간선·정보 공개 매트릭스, 가상 실습 자료 7종 전문(자료 ④ 지은 메모에 `Bastani 외(2025), PNAS` 간결 인용 및 민수 가상 40% 수치 분리)
3. `docs/plans/eastern-thinking/sources.md` — 강의별 1차 원전·역사 사실·Masuda & Nisbett(2001) 검증표, 3층위 분리 원칙, Bastani 외(2025) PNAS 상세 서지·한계 및 3코스 07강 대조 기록

### 검증 결과
- **상태**: PASS
- **검증 모드**: 독립 상위 검증 (Independent Higher-Tier, subagent `a5079bfa-ecef-4015-8764-26153dffd98a`) + 로컬 빌드 무영향 확인
- **실행 검증 증적**:
  - `python3 scripts/build.py`: Exit 0 (Pages: 304, Assets: 235, Routes: 304 — 서비스 빌드 무영향)
  - `git status --short`: `pages/`, `data/`, `templates/`, `assets/` 변경 0건, 신규 `docs/plans/eastern-thinking/` 3개 파일만 생성 확인
  - 기존 경로 실물 대조: `data/page-registry.json` 기준 35개 기존 경로 일치, 신규 제안 경로 15종 충돌 없음 확인
  - 독립 검증 판정: `PASS` (Blocking 0건; Non-blocking 3건 `master-sheet.md` 02강 표기·표현 일치 및 `sources.md` `論語/先進第十一` URL 보완 완료)
  - 미수행 항목(투명 기재): AI 프롬프트 실제 모델 실행 테스트는 Phase 1 집필 단계로 예약(`미확인(Unverified)`)

---

## 작업 3: 7코스 「동양의 사고법」 Phase 1 (10페이지 집필 및 사이트 연동)

### 작업 개요
- **요청**: Phase 0 확정 문서(`docs/plans/eastern-thinking/`) 기준으로 7코스 「동양의 사고법」 10페이지(허브 + 3부 9강) 작성 및 사이트 데이터 연동
- **위험도**: 고위험 (High — 다중 페이지 신규 생성 및 `navigation.json` · `page-registry.json` 동시 연동)
- **사전 승인 및 Override**: 사용자 명시적 승인(Override 포함) 확인 후 실행 (`진행` → `1부터 차근차근 진행하라`)

### 생성·수정한 파일 (14개)
- **신규 생성 (10개, `pages/sections/thinking-with-ai/`)**:
  - `eastern-thinking.md` (허브)
  - `eastern-thinking-dependent-origination.md` (01강 연기)
  - `eastern-thinking-silsagusi.md` (02강 김정희 실사구시)
  - `eastern-thinking-zhuangzi-gourd.md` (03강 장자의 큰 박)
  - `eastern-thinking-reciprocity.md` (04강 공자의 서)
  - `eastern-thinking-harmony-in-diversity.md` (05강 화이부동 · 안영 비유)
  - `eastern-thinking-timely-mean.md` (06강 중용과 시중)
  - `eastern-thinking-wuwei.md` (07강 노자의 무위)
  - `eastern-thinking-momentum-timing.md` (08강 손자의 형세 · 주역의 때)
  - `eastern-thinking-practice.md` (09강 종합 실습 · 왕양명 지행합일)
- **연동 수정 (4개)**:
  - `data/navigation.json` (7코스 10개 항목 등록, 부록 문헌 수 75건 → 86건)
  - `data/page-registry.json` (7코스 10개 항목 등록 `order` 289~298, 부록 문헌 수 동기화)
  - `pages/sections/thinking-with-ai.md` (일곱 번째 학습 주제 섹션 추가, 문헌 수 86건 갱신)
  - `pages/sections/thinking-with-ai/references.md` (7코스 제작 과정 및 참고 문헌 `[76]`~`[86]` 추가)

### 검증 결과 및 수정 루프
- **상태**: PASS
- **검증 모드**: 독립 상위 검증 (Independent Higher-Tier, subagent `f5e77ef2-0f22-437b-a67b-8537f8052f02`) + 로컬 빌드·단위 테스트·프롬프트 감사
- **수정 루프 이력**:
  1. 1차 `unittest`에서 9개 강의 파일 `HEADING_LEVEL_SKIP` (`###` → `h4`) 경고 21건 검출 → 9개 강의 `###` → `##` 일괄 수정 및 재빌드 → `unittest` 112 tests 전체 통과 (`OK (skipped=5)`).
  2. 1차 독립 검증에서 `references.md` 62~70행 6코스/7코스 섹션 순서 오삽입(Blocking 1건) 및 09강 AI 코치 입력 필드(Non-blocking 1건) 지적 → 즉시 수정·재빌드 후 2차 재검증 최종 `PASS`.
- **실행 검증 증적**:
  - `python3 scripts/build.py`: Exit 0 (Pages: 314, Assets: 235, Routes: 314)
  - `python3 scripts/audit_prompts.py`: Exit 0 (Audited 314 markdown pages and 225 image assets, 경고 0건)
  - `python3 -m unittest discover -s tests`: Exit 0 (`Ran 112 tests in 36.203s`, `OK (skipped=5)` — 헤딩 수정 후 전체 통과; 이후 `references.md`·`eastern-thinking-practice.md` 2건 텍스트 수정 뒤 `build.py` 및 `audit_prompts.py` 재통과)
  - 독립 상위 검증: 2차 재검증 최종 `PASS` (Blocking 0건)
  - 미수행 항목(투명 기재): AI 프롬프트 실제 외부 AI 모델 실행 테스트는 `미확인(Unverified)` 상태이며, 사용자 전체 리뷰 및 Phase 2(신규 스니펫)·Phase 3(개념도 이미지)와 함께 점검 예정.

---

## 작업 4: 7코스 「동양의 사고법」 Phase 1 독립 검토 결과 반영 (P0 · P1 · P2)

### 작업 개요
- **요청**: 독립 검토 지시서의 P0(3건)·P1(7건 + AI 단정 표현 점검)·P2(연결 보강 및 Phase 0 문서 동기화) 반영
- **위험도**: 중간 위험 (Medium — 7코스 원고 및 내부 기준 문서 보완, 기존 1~6코스·기존 스니펫·JSON·CSS/템플릿 무변경)
- **사전 승인**: 원전(`SN 12.2`·`SN 12.61`, 『장자』 「소요유」·「제물론」) 대조 및 사전 보고 후 사용자 승인 확인

### 수정한 파일 (14개)
- **7코스 원고 및 부록 (11개)**: `eastern-thinking.md`, `01~09강` 중 9개 강의(`dependent-origination`, `silsagusi`, `zhuangzi-gourd`, `reciprocity`, `harmony-in-diversity`, `timely-mean`, `wuwei`, `momentum-timing`, `practice`), `references.md`
- **Phase 0 기준 문서 동기화 (3개)**: `docs/plans/eastern-thinking/blueprint.md`, `master-sheet.md`, `sources.md`

### 핵심 반영 내역
- **P0 (3건 완료)**:
  1. `SN 12.61`(조건성 공식)과 `SN 12.2`(12연기 해설) 분리 표기 (`01강`, 허브, `references.md` `[77]`, `sources.md` 동기화, 문헌 `86건` 유지)
  2. 03강 `성심(成心)` 삭제 및 이야기식 의역 정리 (`sources.md`에 「소요유」 봉지심 vs 「제물론」 성심 구분 기록)
  3. 02강·`master-sheet.md` 자료 ③에 수요일 정오 제출 현황 점검 기록 추가 및 월요일 문서 생성 vs 화요일 초안 작성 구분
- **P1 (7건 완료)**:
  4. 02강 실습 순서 재배치 (최초 판단 → 제한 정보 AI 프롬프트 → 원자료 대조 → 내 판단문 먼저 수정 + AI 검토 → 예시 답안 맨 뒤)
  5. 08강 실습 순서 재배치 (피드백 + 1주차 작업 기록 → 설계 질문 → 내 설계 검토 AI 프롬프트 → 설계 예시 맨 뒤)
  6. 03강 AI 단정 제거(두 반응 모두 학습 활용) 및 05강 비교 1·2 프롬프트 동일 배경정보 독립 제공 + 코스 전체 AI 단정 표현 완화
  7. 04~07강 목요일 08:20~08:40 일정 조율(오후 4시 반 합의) 연결
  8. 08강 자료 ⑥에 1주차 작업 기록 4줄 추가 및 원인 단정 표현 완화
  9. 09강 3문장 실천 과제에 결과 확인 시점 + 결과 판단 기준 보강
- **P2 (완료 / 후속 인계)**: 기존 코스 연결 보강(03강 2·5코스, 05강 격자 틀, 06강 베이즈, 08강 시간 지연·6코스), `blueprint.md` 신규 스니펫 5종 상세 기준·시각 자료 상세 기준·Phase 1 완료 상태 동기화

### 검증 결과
- **상태**: PASS
- **검증 모드**: 독립 상위 검증 (Independent Higher-Tier, subagent `3b9d9254-0037-45f6-984d-6e50b0d95fe9`) + 로컬 빌드·테스트·감사 실행
- **실행 검증 증적**:
  - `python3 scripts/build.py`: Exit 0 (Pages: 314, Assets: 235, Routes: 314)
  - `python3 scripts/audit_prompts.py`: Exit 0 (Audited 314 markdown pages and 225 image assets, 경고 0건)
  - `python3 -m unittest discover -s tests`: Exit 0 (`Ran 112 tests in 38.580s`, `OK (skipped=5)`)
  - 규칙 자동 스캔: 금지 문법(`> `, `**[`, em dash, `태도`, 3인칭 대명사, `### ` 스킵) 0건
  - 독립 상위 검증 판정: **`PASS`** (Blocking 0건)
  - 미수행 항목(투명 기재): 외부 AI 모델 실전 대화 실행 테스트 및 브라우저 렌더링 시각 점검은 `미확인(Unverified)` 상태.

---

## 작업 5: 7코스 「동양의 사고법」 Phase 1 잔여 보완 및 Phase 2 신규 스니펫 5종 제작

### 작업 개요
- **요청**: Phase 1 독립 재검토 잔여 사항 4건(유실된 한 줄 프롬프트 5종 복원, 허브 AI 단정 완화, 08강 병목 해설 이동, `blueprint.md` 동기화) 보완 + Phase 2 신규 「프롬프트 한 스푼」 5종 제작 및 7코스 상호 연결
- **위험도**: 고위험 (High — 신규 5개 페이지 생성, 7코스 6개 강의 연결, `navigation.json` · `page-registry.json` 동시 연동)
- **사전 승인 및 Override**: 사전 보고 후 사용자 명시적 승인(Override 포함) 확인 후 실행

### 생성·수정한 파일 (총 17개)
- **Phase 1 잔여 보완 (3개 수정)**:
  - `docs/plans/eastern-thinking/blueprint.md` (확정 한 줄 프롬프트 5종 원문 복원, 4.2절 대표 실습 B·AI 실행 검증 상태 동기화, 7.1절 Phase 3 신규 스니펫 시각 자료 후보 정리)
  - `pages/sections/thinking-with-ai/eastern-thinking.md` (35행 AI 행동 단정 표현 완화)
  - `pages/sections/thinking-with-ai/eastern-thinking-momentum-timing.md` (45행 병목 해설 → 관찰 유도 질문, 기존 해설을 비교용 설계 예시 영역으로 이동)
- **Phase 2 신규 스니펫 5종 (5개 신규)**:
  1. `pages/sections/prompt-snippets/harmony-in-diversity.md` (`화이부동(和而不同) · 다름을 살리는 협력안`, `order` 299)
  2. `pages/sections/prompt-snippets/zhuangzi-gourd.md` (`장자의 큰 박 · 쓸모를 정하는 기준 바꾸기`, `order` 300)
  3. `pages/sections/prompt-snippets/wuwei-step-back.md` (`무위(無爲) · 상대가 스스로 할 여지 남기기`, `order` 301)
  4. `pages/sections/prompt-snippets/timely-mean.md` (`시중(時中) · 상황에 알맞은 대응 찾기`, `order` 302)
  5. `pages/sections/prompt-snippets/dependent-origination.md` (`연기(緣起) · 사람에게 붙인 평가에서 조건 찾기`, `order` 303)
- **7코스 상호 연결 및 사이트 연동 (9개 수정)**:
  - `pages/sections/thinking-with-ai/` 하위 `01강`, `03강`, `05강`, `06강`, `07강` (각 대응 신규 스니펫 연결) + `09강` (상황별 사고법 선택표 3열 프롬프트 링크 연결)
  - `data/navigation.json` (기존 2분할 그룹 보존, 5종 등록), `data/page-registry.json` (`order` 299~303 등록), `pages/sections/prompt-snippets.md` (가이드맵 3개 분류에 신규 5종 반영)

### 검증 결과
- **상태**: PASS
- **검증 모드**: 독립 상위 검증 (Independent Higher-Tier, subagent `30a5c20a-ccc4-4357-b976-f96d2ba8813a`) + 로컬 빌드·테스트·감사 실행
- **실행 검증 증적**:
  - `python3 scripts/build.py`: Exit 0 (Pages: 319, Assets: 235, Routes: 319)
  - `python3 scripts/audit_prompts.py`: Exit 0 (Audited 319 markdown pages and 225 image assets, 경고 0건)
  - `python3 -m unittest discover -s tests`: Exit 0 (`Ran 112 tests in 36.500s`, `OK (skipped=5)`)
  - 규칙 자동 스캔: 신규 5종 포함 금지 문법(`> `, `**[`, em dash, `태도`, 3인칭 대명사, `### ` 스킵, `[자유 입력]`) 0건, 확정 한 줄 프롬프트 5종 100% 원문 일치
  - 독립 상위 검증 판정: **`PASS`** (Blocking 0건)
  - 미수행 항목(투명 기재): 실제 브라우저 시각 렌더링(데스크톱·모바일·복사 버튼 동작) 및 외부 AI 모델 실전 대화 테스트는 `미확인(Unverified)`.

---

## 작업 6: Phase 2 최종 보완 및 Phase 3 필수 시각 자료 5종 제작·적용

### 작업 개요
- **요청**: Phase 2 독립 검토 잔여 사항 6개 파일 보완 + Phase 3 필수 이미지 5종(허브 · 장자의 큰 박 · 화이부동 · 중용과 시중 · 형세와 때) 생성·WebP 최적화·8개 페이지 적용 및 브라우저/독립 검증
- **위험도**: 고위험 (High — 5종 시각 에셋 신규 생성 및 8개 서비스 페이지 반영)
- **사전 승인 및 Override**: 사전 보고 후 사용자 명시적 승인(Override 포함) 확인 후 실행

### Phase 2 잔여 보완 (6개 수정 · 확정 한 줄 프롬프트 5종 원문 100% 보존)
- `dependent-origination.md`: 예제 1 확인되지 않은 ‘긴장’ 단정 제거, 예제 2 관찰 사실·해석 분리, 대표 프롬프트 조건 최대 3가지·부족 시 질문 보완
- `timely-mean.md`: 추가 프롬프트 `70~80%` 수치 제거, 대표 프롬프트 `3시간 뒤 보고`·`밤샘` 모순 수정
- `wuwei-step-back.md`: 예제 1 ‘두 가지 안’ 추가 부담 제거, 마감·검토 시각 앞부분 명시
- `zhuangzi-gourd.md`: 대표·추가 프롬프트 실제 단점·실패 이유 강제 개수 → 근거 확인 범위 최대 2가지
- `harmony-in-diversity.md`: 추가 프롬프트에 기존 합의안이 적절할 때 유지 설명·억지 문제 생성 금지 조건 추가
- `docs/plans/eastern-thinking/blueprint.md`: Phase 2·3 완료 상태 및 필수 이미지 5종 동기화

### Phase 3 신규 이미지 5종 (Pillow 개별 WebP 변환, `og-cover.png` 보존)
1. `assets/images/thinking-with-ai/eastern-thinking/concept.webp` (`1344x756`, `58.3 KB`) → 허브
2. `assets/images/thinking-with-ai/eastern-thinking-zhuangzi-gourd/concept.webp` (`1344x756`, `60.7 KB`) → 03강 + `zhuangzi-gourd.md` 공유
3. `assets/images/thinking-with-ai/eastern-thinking-harmony-in-diversity/concept.webp` (`1344x756`, `76.6 KB`) → 05강 + `harmony-in-diversity.md` 공유
4. `assets/images/thinking-with-ai/eastern-thinking-timely-mean/concept.webp` (`1344x756`, `63.5 KB`) → 06강 + `timely-mean.md` 공유
5. `assets/images/thinking-with-ai/eastern-thinking-momentum-timing/concept.webp` (`1344x756`, `68.3 KB`) → 08강 (학습자 직접 설계·AI 검토 이후 비교 예시 하단 배치)

### 검증 결과
- **상태**: PASS
- **검증 모드**: 독립 상위 검증 (Independent Higher-Tier, subagent `7eb44c3c-d9ea-434b-9cdc-a633590975a1`) + 브라우저 시각 검증 (subagent `3ad7d11f-9617-48b0-a3e9-fc82559bb780`) + 로컬 빌드·테스트·감사
- **실행 검증 증적**:
  - `python3 scripts/build.py`: Exit 0 (`Pages: 319`, `Assets: 240`, `Routes: 319`)
  - `python3 scripts/audit_prompts.py`: Exit 0 (`Audited 319 markdown pages and 230 image assets`, 경고 0건)
  - `python3 -m unittest discover -s tests`: Exit 0 (`Ran 112 tests in 35.055s`, `OK (skipped=5)`)
  - `og-cover.png`: `HEAD == 작업 트리 == dist` SHA-256 일치 보존 확인
  - 브라우저 검증 (`http://localhost:8765`, 9개 URL): 데스크톱(1280px)·모바일(390px) 가로 오버플로 0건, 8개 페이지 `concept.webp` 정상 로드(`1344x756`), 라이트·다크 모드 대비 이상 없음, 08강 이미지 위치(프롬프트 아래 비교 예시) 및 09강 3열 표 모바일 가독성 확인, 복사 버튼(`복사되었습니다!`) 및 인라인 드롭다운·텍스트 칩·실시간 미리보기 정상 동작 확인.
  - 브라우저 관찰 참고 (공통 JS 무수정 범위): 인라인 마크다운 이미지는 기존 사이트 구조상 `.image-wrapper.lightbox-enabled`가 없어 클릭 라이트박스가 열리지 않음(기존 4·6코스와 동일 동작). 경미한 표기 참고로 `*(...)*` 괄호 이탤릭이 평문 `*`로 노출되는 구간 1건 관찰.
  - 미수행 항목(투명 기재): 외부 AI 모델 실전 대화 실행 테스트는 `미확인(Unverified)`.


---

## Phase 3 추가 시각 자료 2종 (연기 · 무위) 제작 및 검증 완료

- **승인 범위**: 사용자 명시적 요청(`9. 추가 이미지 제작 필요성 검토 (연기 · 무위) < 이것도 작업하시오`) 및 실행 승인(`진행`)
- **생성 및 변환 결과 (Pillow 개별 변환, `max_w=1400`, `quality=88`, `method=6`)**:
  - `assets/images/thinking-with-ai/eastern-thinking-dependent-origination/concept.webp`: `1344x756`, `64.3 KB` (고해상도 육안 검수 통과, 한글·한자 `緣起` 정확)
  - `assets/images/thinking-with-ai/eastern-thinking-wuwei/concept.webp`: `1344x756`, `78.9 KB` (고해상도 육안 검수 통과, 한글·한자 `無爲` 정확)
  - `assets/images/og-cover.png`: 보존 확인 (`106027 bytes`, 미변경)
- **반영 파일 (5건)**:
  - `pages/sections/thinking-with-ai/eastern-thinking-dependent-origination.md` (01강)
  - `pages/sections/prompt-snippets/dependent-origination.md` (연기 스니펫)
  - `pages/sections/thinking-with-ai/eastern-thinking-wuwei.md` (07강)
  - `pages/sections/prompt-snippets/wuwei-step-back.md` (무위 스니펫)
  - `docs/plans/eastern-thinking/blueprint.md` (7종 제작 완료 상태 반영)
- **검증 결과**:
  - `python3 scripts/build.py`: Exit 0 (`Pages: 319`, `Assets: 242`, `Routes: 319`)
  - `python3 scripts/audit_prompts.py`: Exit 0 (`319 markdown pages, 232 image assets`, 경고 0건)
  - `python3 -m unittest discover -s tests`: Exit 0 (`Ran 112 tests, OK (skipped=5)`)
  - **브라우저 검증** (Chrome DevTools, 데스크톱 `1280x800` · 모바일 `390x844`, 라이트·다크 모드): 4개 페이지 모두 `concept.webp` HTTP 200 (`1344x756`), 가로 넘침 0건, 앱 JS 오류 0건, 프롬프트 복사 버튼 및 `.itc` 인라인 입력 정상 작동
  - **독립 상위 검증** (`research` subagent, `Model: "pro"`): `PASS` (차단 결함 0건, `dist/` 반영 및 `og-cover.png`·공통 파일 무결성 확인)
- **비차단 참고 메모 (범위 외 미수정)**: `dependent-origination.md`·`wuwei-step-back.md` 본문의 `*(...)*` 괄호 이탤릭 표기가 리터럴 `*`로 렌더링되는 기존 마크다운 현상 확인 (별도 승인 시 일괄 정리 가능).


---

## 7코스 · 신규 스니펫 `*(...)*` 리터럴 별표 표기 일괄 정리

- **승인 범위**: 사용자 명시적 요청 및 승인(`승인`), 7코스 5개 강의(9곳) + 신규 스니펫 4개(5곳) 총 9개 파일 14곳의 `*(...)*`를 일반 괄호 `(...)`로 정리
- **수정 파일 (9건)**:
  - `pages/sections/thinking-with-ai/eastern-thinking-zhuangzi-gourd.md` (2곳)
  - `pages/sections/thinking-with-ai/eastern-thinking-harmony-in-diversity.md` (1곳)
  - `pages/sections/thinking-with-ai/eastern-thinking-timely-mean.md` (2곳)
  - `pages/sections/thinking-with-ai/eastern-thinking-wuwei.md` (2곳)
  - `pages/sections/thinking-with-ai/eastern-thinking-practice.md` (2곳)
  - `pages/sections/prompt-snippets/harmony-in-diversity.md` (1곳)
  - `pages/sections/prompt-snippets/wuwei-step-back.md` (1곳)
  - `pages/sections/prompt-snippets/timely-mean.md` (2곳)
  - `pages/sections/prompt-snippets/dependent-origination.md` (1곳)
- **검증 결과**:
  - `python3 scripts/build.py`: Exit 0 (`Pages: 319`, `Assets: 242`, `Routes: 319`)
  - 7코스 + 신규 스니펫 15개 파일 정적 점검: `source *( hits=0, dist *( hits=0`
  - `python3 scripts/audit_prompts.py`: Exit 0 (`319 markdown pages, 232 image assets`, 경고 0건)
  - `python3 -m unittest discover -s tests`: Exit 0 (`Ran 112 tests, OK (skipped=5)`)


---

## 7코스 · 신규 스니펫 5종 왼쪽 메뉴 타이틀 개편 및 동기화

- **승인 범위**: 사용자 확정 타이틀 17개(코스 허브, 1~3부, 01·02·04·05·06·07·08·09강, 신규 스니펫 5종) 반영 및 전체 참조 동기화
- **수정 파일 (21건, 총 121건 치환)**:
  - `data/navigation.json`, `data/page-registry.json`
  - `pages/sections/thinking-with-ai/eastern-thinking*.md` (10개), `pages/sections/thinking-with-ai/references.md`, `pages/sections/thinking-with-ai.md`
  - `pages/sections/prompt-snippets/{dependent-origination,zhuangzi-gourd,harmony-in-diversity,timely-mean,wuwei-step-back}.md`, `pages/sections/prompt-snippets.md`
  - `docs/plans/eastern-thinking/blueprint.md`
- **검증 결과**:
  - `python3 scripts/build.py`: Exit 0 (`Pages: 319`, `Assets: 242`, `Routes: 319`)
  - 구 타이틀 잔여 검사 (`data/`, `pages/`, `docs/plans/eastern-thinking/`): `Stale title hits: 0`
  - `python3 scripts/audit_prompts.py`: Exit 0 (`319 markdown pages, 232 image assets`, 경고 0건)
  - `python3 -m unittest discover -s tests`: Exit 0 (`Ran 112 tests, OK (skipped=5)`)


---

## 연기(緣起) 스니펫 스토리텔링·교학 심화 및 제목 개편

- **승인 범위**: 제목을 `연기(緣起) · 악순환을 끊는 조건 하나 찾기`로 변경하고, `dependent-origination.md` 본문·5단계·프롬프트·예제에 우유·치즈 비유, 인(因)·연(緣) 구분, 유전연기·환멸연기 관점을 반영하며 관련 파일 동기화
- **수정 파일 (8건)**:
  - `pages/sections/prompt-snippets/dependent-origination.md`
  - `data/navigation.json`, `data/page-registry.json`, `pages/sections/prompt-snippets.md`
  - `pages/sections/thinking-with-ai/eastern-thinking-dependent-origination.md`, `pages/sections/thinking-with-ai/references.md`
  - `docs/plans/eastern-thinking/blueprint.md`, `docs/plans/eastern-thinking/sources.md`
- **검증 결과**:
  - `python3 scripts/build.py`: Exit 0 (`Pages: 319`, `Assets: 242`, `Routes: 319`)
  - 정적 규칙·구 타이틀 잔여 검사: `태도: 0`, `*( : 0`, `emdash: 0`, `###: 0`, `stale hits: 0`
  - `python3 scripts/audit_prompts.py`: Exit 0 (`319 markdown pages, 232 image assets`, 경고 0건)
  - `python3 -m unittest discover -s tests`: Exit 0 (`Ran 112 tests, OK (skipped=5)`)


---

## 연기 스니펫 최종 제목 및 설명 동기화

- **확정 제목**: `불교 연기(緣起) · 당연함을 조건으로 풀기`
- **확정 설명**: `당연하게 여긴 성격이나 반복되는 문제를 직접 원인(인, 因)과 주변 조건(연, 緣)으로 풀어 보고, 흐름을 바꾸는 조건 하나를 찾습니다. (초기불교 연기)` (1안 반영)
- **수정 파일 (6건)**:
  - `data/navigation.json`, `data/page-registry.json`
  - `pages/sections/prompt-snippets/dependent-origination.md`, `pages/sections/prompt-snippets.md`
  - `pages/sections/thinking-with-ai/eastern-thinking-dependent-origination.md`, `docs/plans/eastern-thinking/blueprint.md`
- **검증 결과**:
  - `python3 scripts/build.py`: Exit 0 (`Pages: 319`, `Assets: 242`, `Routes: 319`)
  - 구 타이틀 잔여 검사: `stale hits: 0`
  - `python3 scripts/audit_prompts.py`: Exit 0 (`319 markdown pages, 232 image assets`, 경고 0건)
  - `python3 -m unittest discover -s tests`: Exit 0 (`Ran 112 tests, OK (skipped=5)`)


---

## 연기 설명문 다듬기 및 한국어 경명·한역 대응 경전 병기

- **설명문 수정 (`dependent-origination.md`, `navigation.json`, `page-registry.json`)**: 모호한 `성격` 및 중복 `(초기불교 연기)` 제거 → `“원래 그래”라며 당연하게 넘긴 일이나 반복되는 문제를 직접 원인(인, 因)과 주변 조건(연, 緣)으로 풀어 보고, 흐름을 바꿀 조건 하나를 찾습니다.`
- **한국어 경명·국내 번역본 병기 (`dependent-origination.md`, `eastern-thinking-dependent-origination.md`, `references.md`, `sources.md`)**:
  - `SN 12.61` `〈배우지 못한 자 경〉`(한역 『잡아함경』 〈무문경〉)
  - `SN 12.2` `〈분석 경〉`(한역 『잡아함경』 〈법설의설경〉)
  - 각묵 스님 역 『상윳따 니까야』 제2권(초기불전연구원) 참고 안내 추가
- **검증 결과**:
  - `python3 scripts/build.py`: Exit 0 (`Pages: 319`, `Assets: 242`, `Routes: 319`)
  - `python3 scripts/audit_prompts.py`: Exit 0 (`319 markdown pages, 232 image assets`, 경고 0건)
  - `python3 -m unittest discover -s tests`: Exit 0 (`Ran 112 tests, OK (skipped=5)`)


---

## 프롬프트 원리·다중 AI 일관성 원칙 가이드라인 기재 및 연기 프롬프트 3종 보강

- **가이드라인 기재 (`docs/prompt-page-guidelines.md` 제4절)**:
  - `원리·개념 정합성 및 다중 AI 모델 출력 일관성 원칙 (의무)` 신설
  - 원리·개념 1:1 대응, 고정 출력 항목·표기 태그(`[가설]`), 정보 부족 시 멈춤 조건(Stop Gate), 입력 외 사실·예외 창작 금지, 과잉 긍정·책임 회피 방지 가드 명시
- **연기 스니펫 프롬프트 3종 보강 (`pages/sections/prompt-snippets/dependent-origination.md`, `docs/plans/eastern-thinking/blueprint.md`)**:
  - **한 줄**: 연기 한 문장 정의 + 예외 창작 금지 + 정보 부족 시 질문 우선 명시
  - **대표**: `2번` 정보 부족 시 `3·4번` 생략 후 질문 2개만 출력하는 Stop Gate 명시, `[가설]` 표기 고정
  - **추가**: 상대 쪽 조건과 내 쪽 조건(인·연 상호작용) 구분 추가, `[가설]` 표기 고정, 근거 없는 옹호·비난 금지 가드 추가
- **검증 결과**:
  - `python3 scripts/build.py`: Exit 0 (`Pages: 319`, `Assets: 242`, `Routes: 319`)
  - `python3 scripts/audit_prompts.py`: Exit 0 (`319 markdown pages, 232 image assets`, 경고 0건)
  - `python3 -m unittest discover -s tests`: Exit 0 (`Ran 112 tests, OK (skipped=5)`)

- 가이드라인 병기 원칙 예시 보완 (`docs/prompt-page-guidelines.md` 4절): 한자어 예시(`연기(緣起)`, `화이부동(和而不同)`) 추가


---

## 연기 스니펫 최종 확정 제목 반영

- **확정 제목**: `연기(緣起) · ‘원래 그래’를 조건으로 풀기 (불교)`
- **수정 파일 (6건)**:
  - `data/navigation.json`, `data/page-registry.json`
  - `pages/sections/prompt-snippets/dependent-origination.md`, `pages/sections/prompt-snippets.md`
  - `pages/sections/thinking-with-ai/eastern-thinking-dependent-origination.md`, `docs/plans/eastern-thinking/blueprint.md`
- **검증 결과**:
  - `python3 scripts/build.py`: Exit 0 (`Pages: 319`, `Assets: 242`, `Routes: 319`)
  - 구 타이틀 잔여 검사: `stale hits: 0`
  - `python3 scripts/audit_prompts.py`: Exit 0 (`319 markdown pages, 232 image assets`, 경고 0건)
  - `python3 -m unittest discover -s tests`: Exit 0 (`Ran 112 tests, OK (skipped=5)`)


---

## 연기 스니펫 타이틀 한 줄 길이 조정 (`25자`)

- **확정 제목**: `연기(緣起) · 당연함 속 조건 찾아보기 (불교)`
- **수정 파일 (6건)**:
  - `data/navigation.json`, `data/page-registry.json`
  - `pages/sections/prompt-snippets/dependent-origination.md`, `pages/sections/prompt-snippets.md`
  - `pages/sections/thinking-with-ai/eastern-thinking-dependent-origination.md`, `docs/plans/eastern-thinking/blueprint.md`
- **검증 결과**:
  - `python3 scripts/build.py`: Exit 0 (`Pages: 319`, `Assets: 242`, `Routes: 319`)
  - 구 타이틀 잔여 검사: `stale hits: 0`
  - `python3 scripts/audit_prompts.py`: Exit 0 (`319 markdown pages, 232 image assets`, 경고 0건)
  - `python3 -m unittest discover -s tests`: Exit 0 (`Ran 112 tests, OK (skipped=5)`)


---

## 장자의 큰 박 스니펫 개편 (`큰 박의 비유 · 단점을 쓸모로 뒤집기 (장자)`)

- **제목·설명 변경 (`24자`)**: `큰 박의 비유 · 단점을 쓸모로 뒤집기 (장자)` / `단점이나 실패로 여긴 대상의 숨은 평가 기준을 찾고, 목적과 환경이 달라졌을 때의 쓰임새(무용지용, 無用之用)와 남는 한계를 함께 살핍니다. (『장자』 「소요유」)`
- **스토리텔링·프롬프트 보강 (`pages/sections/prompt-snippets/zhuangzi-gourd.md`)**:
  - 도입 바위·주춧돌 비유 및 혜자(五石之瓠)·장자(大樽, 蓬之心) 일화 생생하게 보강
  - 한 줄·대표·추가 프롬프트 3종 모두 가이드라인 4절 원칙(원리 1:1 대응, `[가설]`/`[확인 필요]` 태그 고정, 정보 부족 시 Stop Gate, 입력 외 창작·억지 미화 금지 가드)에 맞게 보강
- **동기화 파일 (6건)**: `zhuangzi-gourd.md`, `data/navigation.json`, `data/page-registry.json`, `pages/sections/prompt-snippets.md`, `pages/sections/thinking-with-ai/eastern-thinking-zhuangzi-gourd.md`, `docs/plans/eastern-thinking/blueprint.md`
- **검증 결과**:
  - `python3 scripts/build.py`: Exit 0 (`Pages: 319`, `Assets: 242`, `Routes: 319`)
  - 구 타이틀 잔여 검사: `stale hits: 0`
  - `python3 scripts/audit_prompts.py`: Exit 0 (`319 markdown pages, 232 image assets`, 경고 0건)
  - `python3 -m unittest discover -s tests`: Exit 0 (`Ran 112 tests, OK (skipped=5)`)

- **추가 보강 (`zhuangzi-gourd.md`)**: `대호(大瓠)`, `혜시(惠施)`, `소지(小知)`·`대지(大知)` 대비, 시선·조건 강조, 불교 연기 스니펫 상호 연결 반영
- **재검증 결과**: `build.py` Exit 0 (`Pages: 319`, `Assets: 242`, `Routes: 319`), `audit_prompts.py` Exit 0 (`319 pages, 232 images`), `unittest` Exit 0 (`Ran 112 tests, OK (skipped=5)`)
- **예제 태그·참고사항 반영 (`zhuangzi-gourd.md`)**: 실전 예제 1·2에 `[가설]`, `[확인 필요]` 태그 반영, 하단 `참고 · 불교의 연기(緣起)와 맞닿는 지점` 섹션 추가
- **재검증 결과**: `build.py` Exit 0 (`Pages: 319`, `Assets: 242`, `Routes: 319`), `audit_prompts.py` Exit 0 (`319 pages, 232 images`), `unittest` Exit 0 (`Ran 112 tests, OK (skipped=5)`)


---

## [18:24] 프롬프트 한 스푼: `harmony-in-diversity.md` 스토리텔링 및 프롬프트 원리 정합성 보완

### 변경 파일
- `pages/sections/prompt-snippets/harmony-in-diversity.md`
  - **스토리텔링 및 원전 해설 보강**: 일상·직장·모임의 눈치 보기/진영 논리 맥락 추가, 『논어(論語)』 「자로(子路)」 13.23의 군자(和而不同 · 의義)·소인(同而不和 · 부화뇌동) 대비 보강, 주요 한자 병기(`경공(景公)`, `안영(晏嬰)`, `량구거(梁丘據)`, `공자(孔子)`, `군자(君子)`, `소인(小人)`, `의(義)`) 및 `humanize-korean` 문체 윤문.
  - **원리 정합성 및 다중 모델 일관성 보완 (`docs/prompt-page-guidelines.md` 4절)**: 한 줄·대표·추가 프롬프트 3종에 입력 부족 시 **Stop Gate**, 표준 상태 태그(`[가설]`, `[확인 필요]`), 사실 오류·안전·원칙(의, 義) 위반 시 억지 보완/자율 포장 금지 가드를 반영하고 예제 1·2를 동일 태그 기준으로 정렬.

### 검증 결과
- `python3 scripts/build.py` -> Exit 0 (`Pages: 319`, `Assets: 242`, `Routes: 319`)
- `python3 scripts/audit_prompts.py` -> Exit 0 (`Audited 319 markdown pages and 232 image assets`)
- `python3 -m unittest discover -s tests` -> Exit 0 (`Ran 112 tests in 34.173s, OK (skipped=5)`)


---

## [18:28] `harmony-in-diversity` 제목 출처 `(논어)` 동기화 및 첫 등장 한자·영문 병기 보강

### 변경 파일
- 제목 동기화 (`화이부동(和而不同) · 다름으로 빈틈 채우기` -> `화이부동(和而不同) · 다름으로 어울리기 (논어)`, 25자):
  - `pages/sections/prompt-snippets/harmony-in-diversity.md`
  - `data/navigation.json`
  - `data/page-registry.json`
  - `pages/sections/prompt-snippets.md`
  - `pages/sections/thinking-with-ai/eastern-thinking-harmony-in-diversity.md` (조사 `을` -> `를` 조정)
  - `docs/plans/eastern-thinking/blueprint.md`
- 첫 등장 원어·한자 추가 (`harmony-in-diversity.md`): `소공(昭公)`, `부화뇌동(附和雷同)`, `화이부동, 和而不同 · Harmony in Diversity`.

### 검증 결과
- `rg -n "화이부동\(和而不同\) · 다름으로 빈틈 채우기" data/ pages/ docs/` -> 0건
- `python3 scripts/build.py` -> Exit 0 (`Pages: 319`, `Assets: 242`, `Routes: 319`)
- `python3 scripts/audit_prompts.py` -> Exit 0 (`Audited 319 markdown pages and 232 image assets`)
- `python3 -m unittest discover -s tests` -> Exit 0 (`Ran 112 tests in 33.960s, OK (skipped=5)`)


---

## [18:29] `harmony-in-diversity` 최종 제목 확정 (`화이부동(和而不同) · 다름으로 채우기 (논어)`)

### 변경 파일
- `화이부동(和而不同) · 다름으로 어울리기 (논어)` -> `화이부동(和而不同) · 다름으로 채우기 (논어)` (24자) 6곳 동기화:
  - `pages/sections/prompt-snippets/harmony-in-diversity.md`
  - `data/navigation.json`
  - `data/page-registry.json`
  - `pages/sections/prompt-snippets.md`
  - `pages/sections/thinking-with-ai/eastern-thinking-harmony-in-diversity.md`
  - `docs/plans/eastern-thinking/blueprint.md`

### 검증 결과
- `rg -n "다름으로 어울리기" data/ pages/ docs/` -> 0건
- `python3 scripts/build.py` -> Exit 0 (`Pages: 319`, `Assets: 242`, `Routes: 319`)
- `python3 scripts/audit_prompts.py` -> Exit 0 (`Audited 319 markdown pages and 232 image assets`)
- `python3 -m unittest discover -s tests` -> Exit 0 (`Ran 112 tests in 33.353s, OK (skipped=5)`)


---

## [19:08] 렌더러 `EXCLUDED_HEADER_KEYWORDS`에 `"가설"`, `"추정"` 추가 (`[가설]` 위젯 오변환 방지)

### 변경 파일
- `core/renderers/static_prompt.py` (`EXCLUDED_HEADER_KEYWORDS`)
- `core/renderers/markdown_prompt.py` (`EXCLUDED_HEADER_KEYWORDS`)

### 검증 결과
- `dist/prompt-snippets/harmony-in-diversity/index.html` 1992행: `사실은 [가설]과 [확인 필요]로 구분해 줘.` (인라인 입력 위젯 변환 없음 확인)
- `python3 scripts/build.py` -> Exit 0 (`Pages: 319`, `Assets: 242`, `Routes: 319`)
- `python3 scripts/audit_prompts.py` -> Exit 0 (`Audited 319 markdown pages and 232 image assets`)
- `python3 -m unittest discover -s tests` -> Exit 0 (`Ran 112 tests in 35.899s, OK (skipped=5)`)


---

## [19:13] 프롬프트 한 스푼: `timely-mean.md` 스토리텔링 및 프롬프트 원리 정합성 보완

### 변경 파일
- `pages/sections/prompt-snippets/timely-mean.md`
  - **스토리텔링·원전 보강**: 『예기(禮記)』 「중용(中庸)」 제2장 전문(`군자이시중` · `소인이무기탄`), `신독(愼獨)` vs `무기탄(無忌憚)` 대비, 계절(여름/겨울 옷)·상황(밥/소화제) 비유, 첫 등장 한자·영문(`Timely Mean`) 병기 및 `참고 · 앞선 동양 사상들과의 흐름`(연기 -> 큰 박 -> 화이부동 -> 시중) 추가.
  - **원리 정합성·일관성 보완**: 한 줄·대표·추가 프롬프트 3종에 Stop Gate, `[가설]`/`[확인 필요]` 태그, 기준 훼손·안전 위반 방지 가드를 반영하고 예제 1·2를 동일 기준으로 정렬. (제목은 추후 일괄 다듬기로 유지)

### 검증 결과
- `python3 scripts/build.py` -> Exit 0 (`Pages: 319`, `Assets: 242`, `Routes: 319`)
- `python3 scripts/audit_prompts.py` -> Exit 0 (`Audited 319 markdown pages and 232 image assets`)
- `python3 -m unittest discover -s tests` -> Exit 0 (`Ran 112 tests in 33.763s, OK (skipped=5)`)


---

## [19:17] `timely-mean` 제목 확정 (`시중(時中) · 최적의 균형 찾기 (중용)`)

### 변경 파일
- `시중(時中) · 원칙은 지키고 수위 조절` -> `시중(時中) · 최적의 균형 찾기 (중용)` (23자) 6곳 동기화:
  - `pages/sections/prompt-snippets/timely-mean.md`
  - `data/navigation.json`
  - `data/page-registry.json`
  - `pages/sections/prompt-snippets.md`
  - `pages/sections/thinking-with-ai/eastern-thinking-timely-mean.md`
  - `docs/plans/eastern-thinking/blueprint.md`

### 검증 결과
- `rg -n "시중\(時中\) · 원칙은 지키고 수위 조절" data/ pages/ docs/` -> 0건
- `python3 scripts/build.py` -> Exit 0 (`Pages: 319`, `Assets: 242`, `Routes: 319`)
- `python3 scripts/audit_prompts.py` -> Exit 0 (`Audited 319 markdown pages and 232 image assets`)
- `python3 -m unittest discover -s tests` -> Exit 0 (`Ran 112 tests in 34.702s, OK (skipped=5)`)


---

## [19:20] 프롬프트 한 스푼: `wuwei-step-back.md` 스토리텔링 및 프롬프트 원리 정합성 보완

### 변경 파일
- `pages/sections/prompt-snippets/wuwei-step-back.md`
  - **스토리텔링·원전 보강**: 노자(老子) 『도덕경(道德經)』의 `무위(無爲)`와 `자연(自然, 스스로 그러함)` 개념 구분, 제37장(`도상무위이무불위`)·제57장(`아무위이민자화`), 3대 비유(`상선약수` 8장, `유약승강강` 36장, `치대국 약팽소선` 60장) 추가, 첫 등장 한자·영문(`Wuwei & Spontaneity`) 병기, 하단 `참고 · 앞서 살펴본 동양 사상들과의 맥락`(불교 연기 -> 논어 화이부동·중용 시중 -> 도덕경 무위자연·장자 큰 박) 추가.
  - **원리 정합성·일관성 보완**: 한 줄·대표·추가 프롬프트 3종에 Stop Gate, `[가설]`/`[확인 필요]` 태그, 위기·안전 즉시 개입 및 방임 주의 가드를 반영하고 예제 1·2를 동일 기준으로 정렬. (제목은 추후 다듬기로 현행 유지)

### 검증 결과
- `python3 scripts/build.py` -> Exit 0 (`Pages: 319`, `Assets: 242`, `Routes: 319`)
- `python3 scripts/audit_prompts.py` -> Exit 0 (`Audited 319 markdown pages and 232 image assets`)
- `python3 -m unittest discover -s tests` -> Exit 0 (`Ran 112 tests in 33.164s, OK (skipped=5)`)


---

## [19:26] `wuwei-step-back` 쉬운 풀이·새 개념도·제목 확정 (`무위(無爲) · 좋은 뜻이 독 될 때 (노자)`)

### 변경 파일
- `pages/sections/prompt-snippets/wuwei-step-back.md`:
  - `비하인드 스토리`를 교과서투 제거 및 작은 생선 굽기·물·풀 비유 중심의 쉬운 입말로 재정비 (`(노자 사상 전체가 현대의 자율성 이론과 같다는 뜻은 아닙니다)` 반영).
  - 제목 `무위(無爲) · 좋은 뜻이 독 될 때 (노자)`(24자) 및 본문 H1 `# 선한 의도의 도움이 오히려 화가 될 때는 어떻게 해야 할까요?` 확정.
- `assets/images/thinking-with-ai/eastern-thinking-wuwei/concept.webp`:
  - 양쪽 모두 시각 일러스트(대신 펜 잡아 쓰며 생선을 뒤적여 부수는 쪽 vs 기준만 짚고 상대가 직접 쓰며 온전하게 익히는 쪽)가 대비되도록 재생성·WebP 변환.
- 제목 동기화 (`무위(無爲) · 과도한 개입 덜어내기` -> `무위(無爲) · 좋은 뜻이 독 될 때 (노자)`):
  - `data/navigation.json`, `data/page-registry.json`, `pages/sections/prompt-snippets.md`, `pages/sections/thinking-with-ai/eastern-thinking-wuwei.md`, `pages/sections/prompt-snippets/timely-mean.md`, `docs/plans/eastern-thinking/blueprint.md`

### 검증 결과
- `rg -n "무위\(無爲\) · 과도한 개입 덜어내기" data/ pages/ docs/` -> 0건
- `python3 scripts/build.py` -> Exit 0 (`Pages: 319`, `Assets: 242`, `Routes: 319`)
- `python3 scripts/audit_prompts.py` -> Exit 0 (`Audited 319 markdown pages and 232 image assets`)
- `python3 -m unittest discover -s tests` -> Exit 0 (`Ran 112 tests in 33.890s, OK (skipped=5)`)


---

## [19:27] 개념도 사진 설명(alt) 및 `wuwei-step-back` 4단계 요약 쉬운 말 다듬기

### 변경 파일
- `pages/sections/prompt-snippets/wuwei-step-back.md`: 이미지 alt 텍스트 및 4단계 한눈에 보기 문구를 쉬운 일상 말로 수정.
- `pages/sections/prompt-snippets/harmony-in-diversity.md`: 이미지 alt 텍스트 쉬운 말로 수정.
- `pages/sections/prompt-snippets/timely-mean.md`: 이미지 alt 텍스트 쉬운 말로 수정.

### 검증 결과
- `python3 scripts/build.py` -> Exit 0 (`Pages: 319`, `Assets: 242`, `Routes: 319`)
- `python3 scripts/audit_prompts.py` -> Exit 0 (`Audited 319 markdown pages and 232 image assets`)
- `python3 -m unittest discover -s tests` -> Exit 0 (`Ran 112 tests in 33.551s, OK (skipped=5)`)


---

## [19:30] `wuwei-step-back` 개념도 안 1 재생성 (`좋은 뜻이 독이 될 때 vs 믿고 맡길 때`)

### 변경 파일
- `assets/images/thinking-with-ai/eastern-thinking-wuwei/concept.webp`: 안 1(`무위(無爲) · 좋은 뜻이 독이 될 때 vs 믿고 맡길 때`) 문구와 생선·펜 대비 일러스트로 재생성·WebP 변환.
- `pages/sections/prompt-snippets/wuwei-step-back.md`: 이미지 alt 텍스트를 새 도식 내용에 맞춰 갱신.

### 검증 결과
- `python3 scripts/build.py` -> Exit 0 (`Pages: 319`, `Assets: 242`, `Routes: 319`)
- `python3 scripts/audit_prompts.py` -> Exit 0 (`Audited 319 markdown pages and 232 image assets`)
- `python3 -m unittest discover -s tests` -> Exit 0 (`Ran 112 tests in 40.220s, OK (skipped=5)`)


---

## [19:40] 7코스 코스명·허브 제목 변경 (`7코스 · 사람과 상황을 읽는 눈`) 및 허브 개념도 재생성

### 변경 파일
- 코스명 `7코스 · 동양의 사고법` -> `7코스 · 사람과 상황을 읽는 눈`, 허브 제목 `동양의 사고법 · 사람과 때를 읽는 눈` -> `동양 고전의 지혜 · 사람과 상황을 읽는 눈` 동기화:
  - `pages/sections/thinking-with-ai/eastern-thinking.md` (첫 등장 한자 병기, 수중 실험 풀이, 3부 9강 표 한자 보강, 이미지 alt 텍스트 업데이트 포함)
  - `data/navigation.json` (허브 및 01~09강 `course` 10건 + `label` 1건)
  - `data/page-registry.json`
  - `pages/sections/thinking-with-ai.md`
  - `pages/sections/thinking-with-ai/references.md`
  - `docs/plans/eastern-thinking/blueprint.md`
- `assets/images/thinking-with-ai/eastern-thinking/concept.webp`: 새 코스명(`사람과 상황을 읽는 눈 · 3부 9강 지도`) 및 최신 3부 명칭·01~09강 요약으로 재생성·WebP 변환.

### 검증 결과
- `rg -n "7코스 · 동양의 사고법|동양의 사고법 · 사람과 때를 읽는 눈" data/ pages/ docs/` -> 0건
- `python3 scripts/build.py` -> Exit 0 (`Pages: 319`, `Assets: 242`, `Routes: 319`)
- `python3 scripts/audit_prompts.py` -> Exit 0 (`Audited 319 markdown pages and 232 image assets`)
- `python3 -m unittest discover -s tests` -> Exit 0 (`Ran 112 tests in 34.005s, OK (skipped=5)`)


---

## [19:52] 7코스 3부 명칭 및 01~08강 제목 컨벤션 통일 (17개 파일 동기화)

### 확정 네이밍
- `1부 · 선입견 내려놓고 다시 보기`: `01. ‘원래 그런 사람’ 대신 조건 보기`, `02. 다들 맞다는데, 정말 사실일까요?`, `03. 쓸모없다는 건 누구의 기준일까요?`
- `2부 · 다름을 살려서 함께 풀기`: `04. 내 부탁이 상대에게 무리는 아닐까요?`, `05. 억지로 맞추면 왜 망할까요?`, `06. 모두에게 똑같이 대하는 게 공정일까요?`
- `3부 · 멈출 때를 알고 실행하기`: `07. 좋은 뜻이 독이 되지 않게 하기`, `08. 열심히 하는데도 왜 자꾸 막힐까요?`, `09. 내 고민을 끝까지 풀어 보는 한 장`

### 변경 파일 (17개)
- `data/navigation.json`, `data/page-registry.json`, `docs/plans/eastern-thinking/blueprint.md`
- `pages/sections/thinking-with-ai/eastern-thinking.md`, `eastern-thinking-dependent-origination.md`, `eastern-thinking-silsagusi.md`, `eastern-thinking-zhuangzi-gourd.md`, `eastern-thinking-reciprocity.md`, `eastern-thinking-harmony-in-diversity.md`, `eastern-thinking-timely-mean.md`, `eastern-thinking-wuwei.md`, `eastern-thinking-momentum-timing.md`, `eastern-thinking-practice.md`
- `pages/sections/prompt-snippets/dependent-origination.md`, `harmony-in-diversity.md`, `timely-mean.md`, `wuwei-step-back.md`

### 검증 결과
- 이전 제목·부 명칭 잔여 검색(`rg -n`) -> 0건
- `python3 scripts/build.py` -> Exit 0 (`Pages: 319`, `Assets: 242`, `Routes: 319`)
- `python3 scripts/audit_prompts.py` -> Exit 0 (`Audited 319 markdown pages and 232 image assets`)
- `python3 -m unittest discover -s tests` -> Exit 0 (`Ran 112 tests in 32.873s, OK (skipped=5)`)


---

## [19:56] 7코스 01강 (`eastern-thinking-dependent-origination.md`) 원전 풀이·프롬프트 일관성 보완

### 변경 파일
- `pages/sections/thinking-with-ai/eastern-thinking-dependent-origination.md`:
  - 경전 설명 문장을 2문장으로 나누고 `연기(緣起, Dependent Origination)`, `인(因)`·`연(緣)` 풀이 및 우유-치즈 비유 추가.
  - 프롬프트(`고정된 성격 평가에서 조건 찾아내기`)에 Stop Gate, `[가설]`/`[확인 필요]` 태그, 기본 책임 분리 가드 추가.

### 검증 결과
- `python3 scripts/build.py` -> Exit 0 (`Pages: 319`, `Assets: 242`, `Routes: 319`)
- `python3 scripts/audit_prompts.py` -> Exit 0 (`Audited 319 markdown pages and 232 image assets`)
- `python3 -m unittest discover -s tests` -> Exit 0 (`Ran 112 tests in 34.258s, OK (skipped=5)`)


---

## [19:59] 7코스 01강 한국 불교 원전 해설 병기 및 프롬프트 `[핵심 원리]` 보강

### 변경 파일
- `pages/sections/thinking-with-ai/eastern-thinking-dependent-origination.md`:
  - `source` 및 본문에 국내 불교 원전·해설 출처(`각묵 스님 역 『상윳따 니까야』 제2권`, `동국대 불교학술원 불교기록문화유산 아카이브 『잡아함경』`, `한국민족문화대백과사전 「연기」`)와 `유전연기(流轉緣起)`·`환멸연기(還滅緣起)` 해설 추가.
  - 프롬프트(`고정된 성격 평가에서 조건 찾아내기`)에 `[핵심 원리]` 블록, 2단계 `인(因)·연(緣)` 구분, 타인 속마음·악의 단정 금지 가드 추가.

### 검증 결과
- `python3 scripts/build.py` -> Exit 0 (`Pages: 319`, `Assets: 242`, `Routes: 319`)
- `python3 scripts/audit_prompts.py` -> Exit 0 (`Audited 319 markdown pages and 232 image assets`)
- `python3 -m unittest discover -s tests` -> Exit 0 (`Ran 112 tests in 33.528s, OK (skipped=5)`)


---

## [20:01] 7코스 01강 일상 적용 예시 3종 추가 및 다중 AI 출력 라벨 고정

### 변경 파일
- `pages/sections/thinking-with-ai/eastern-thinking-dependent-origination.md`:
  - 프롬프트 입력 예시 확장(`가족·지인 관계` 추가) 및 `[작성 규칙]` 1~4번 출력 라벨 고정.
  - `상황별 적용 예시` 3종(학습·생활 습관, 직장·팀 협업, 가족·지인 대화) 추가.

### 검증 결과
- `python3 scripts/build.py` -> Exit 0 (`Pages: 319`, `Assets: 242`, `Routes: 319`)
- `python3 scripts/audit_prompts.py` -> Exit 0 (`Audited 319 markdown pages and 232 image assets`)
- `python3 -m unittest discover -s tests` -> Exit 0 (`Ran 112 tests in 33.191s, OK (skipped=5)`)


---

## [20:05] 7코스 01강 복사용 예시 프롬프트 3종 추가 및 제목 계층 정리

### 변경 파일
- `pages/sections/thinking-with-ai/eastern-thinking-dependent-origination.md`:
  - `상황별 적용 예시` 3가지(학습·생활 습관, 직장·팀 협업, 가족·지인 대화) 각각에 `[핵심 원리]`, Stop Gate, `인(因)·연(緣)` 비교, `[가설]`/`[확인 필요]` 태그, 기본 책임·속마음 단정 금지 가드를 갖춘 복사용 `prompt` 블록 3종 추가.
  - `# 📌 상황별 적용 예시` / `## 예시 1~3` 계층으로 정리해 `HEADING_LEVEL_SKIP` 해소.

### 검증 결과
- `python3 scripts/build.py` -> Exit 0 (`Pages: 319`, `Assets: 242`, `Routes: 319`)
- `python3 scripts/audit_prompts.py` -> Exit 0 (`Audited 319 markdown pages and 232 image assets`, 경고 0건)
- `python3 -m unittest discover -s tests` -> Exit 0 (`Ran 112 tests in 34.617s, OK (skipped=5)`)


---

## [20:10] 7코스 02강 (`eastern-thinking-silsagusi.md`) 김정희 순수비 스토리·프롬프트 일관성·일상 예시 3종 보강

### 변경 파일
- `pages/sections/thinking-with-ai/eastern-thinking-silsagusi.md`:
  - 도입부에 몰자비(沒字碑)·무학대사 왕심비(枉尋碑), 비봉(560m) 이끼·탁본 판독, 옆면 명문, 『예당금석과안록(禮堂金石過眼錄)』, 국립중앙박물관 진품 보존 및 비봉 정상 2006년 복제비 내용 반영.
  - 2차 실습 프롬프트에 `[핵심 원리]`, Stop Gate, `[가설]`/`[확인 필요]` 태그, 과잉 칭찬·허위 보충 방지 가드 추가.
  - `# 📌 일상에서 바로 써 보는 실사구시 예시 프롬프트` 3종(단톡방·SNS 소문 대조 / 보고서 주장·실제 수치 대조 / 후기 홍보·상세 안내 대조) 추가.

### 검증 결과
- `python3 scripts/build.py` -> Exit 0 (`Pages: 319`, `Assets: 242`, `Routes: 319`)
- `python3 scripts/audit_prompts.py` -> Exit 0 (`Audited 319 markdown pages and 232 image assets`, 경고 0건)
- `python3 -m unittest discover -s tests` -> Exit 0 (`Ran 112 tests in 33.289s, OK (skipped=5)`)


---

## [20:13] 7코스 02강 실사구시 철학·실천·비교표 보강

### 변경 파일
- `pages/sections/thinking-with-ai/eastern-thinking-silsagusi.md`:
  - 옹방강·완원 교류, 『실사구시설(實事求是說)』, 한송절충론(漢宋折衷論), 하학상달(下學上達)·박학독행(博學篤行), 평심정기(平心靜氣), 박제가·이상적·조희룡 등 신분 초월 태도, 추사체(秋史體) 및 기존 관념적 학풍 vs 김정희 실사구시 비교표 추가.

### 검증 결과
- `python3 scripts/build.py` -> Exit 0 (`Pages: 319`, `Assets: 242`, `Routes: 319`)
- `python3 scripts/audit_prompts.py` -> Exit 0 (`Audited 319 markdown pages and 232 image assets`, 경고 0건)
- `python3 -m unittest discover -s tests` -> Exit 0 (`Ran 112 tests in 34.101s, OK (skipped=5)`)


---

## [20:15] 가이드라인 딱딱한 한자어 금지 규칙 명문화 및 02강 쉬운 입말 윤문

### 변경 파일
- `docs/prompt-page-guidelines.md`: 4절 `쉬운 일상어 우선, 딱딱한 한자어 금지 및 괄호 병기 원칙 (의무)`으로 강화(본문·제목·안내 문구에서 딱딱한 한자어·학술투 사용 금지, 단 인물·원리·원칙·고유 개념의 첫 등장 괄호 병행 표기는 허용).
- `pages/sections/thinking-with-ai/eastern-thinking-silsagusi.md`: `확증`·`체계화`·`공리공론`·`관념적` 등 딱딱한 표현을 `분명히 밝혀냈습니다`, `글로 정리했습니다`, `빈 이론`, `기존 이론 중심 학풍` 등 쉬운 우리말로 수정.

### 검증 결과
- `python3 scripts/build.py` -> Exit 0 (`Pages: 319`, `Assets: 242`, `Routes: 319`)
- `python3 scripts/audit_prompts.py` -> Exit 0 (`Audited 319 markdown pages and 232 image assets`, 경고 0건)
- `python3 -m unittest discover -s tests` -> Exit 0 (`Ran 112 tests in 35.113s, OK (skipped=5)`)


---

## [20:19] `태도` 표현 일괄 제거 및 가이드라인 금지 예시 추가

### 변경 파일
- `pages/sections/thinking-with-ai/eastern-thinking-silsagusi.md`: 3곳(`태도` -> `점` / `공부하는 자세` / `직원의 성실성`) 교체.
- `pages/sections/prompt-snippets/harmony-in-diversity.md`: `주체적 태도` -> `방식` 교체.
- `pages/sections/prompt-snippets/wuwei-step-back.md`: `돕는 태도` -> `돕는 모습` 교체.
- `docs/prompt-page-guidelines.md`: 4절 금지 예시에 `태도` 추가 (`모습·자세·방식` 권장).

### 검증 결과
- 검토 페이지 내 `태도` 검색(`rg -n`) -> 0건
- `python3 scripts/build.py` -> Exit 0 (`Pages: 319`, `Assets: 242`, `Routes: 319`)
- `python3 scripts/audit_prompts.py` -> Exit 0 (`Audited 319 markdown pages and 232 image assets`, 경고 0건)
- `python3 -m unittest discover -s tests` -> Exit 0 (`Ran 112 tests in 34.433s, OK (skipped=5)`)


---

## [20:20] `원자료` -> `원래 자료` 일괄 교체

### 변경 파일
- `pages/sections/thinking-with-ai/eastern-thinking-silsagusi.md` (21곳)
- `pages/sections/thinking-with-ai/eastern-thinking.md` (1곳)
- `pages/sections/thinking-with-ai/eastern-thinking-practice.md` (3곳)
- `data/navigation.json` (1곳)
- `data/page-registry.json` (1곳)

### 검증 결과
- `python3 scripts/build.py` -> Exit 0 (`Pages: 319`, `Assets: 242`, `Routes: 319`)
- `python3 scripts/audit_prompts.py` -> Exit 0 (`Audited 319 markdown pages and 232 image assets`, 경고 0건)
- `python3 -m unittest discover -s tests` -> Exit 0 (`Ran 112 tests in 34.625s, OK (skipped=5)`)



---

## [20:27] 7코스 03강(`eastern-thinking-zhuangzi-gourd.md`) 스토리텔링 보강, 프롬프트 개선 및 일상 예시 4종 추가

### 변경 파일
- `pages/sections/thinking-with-ai/eastern-thinking-zhuangzi-gourd.md`
  - **스토리텔링 보강**: 『장자(莊子)』 「소요유(逍遙遊)」 큰 박(대호, 大瓠) 일화(위나라 재상 혜시·惠施, 다섯 섬/오석지호·약 900리터, 허리에 매는 큰 부표 대준·大樽/요주·腰舟), 핵심 의미 3가지(무용지용·無用之用, 고정관념 벗어나기, 큰 쓰임·대용·大用의 조건), 혜자 vs 장자 비교표(`바라보는 기준`, `큰 박을 보는 눈`, `행동과 결과`), 01·02강 연결 흐름 반영.
  - **실습 프롬프트 보강**: `두 번째 질문` 프롬프트에 `[핵심 원리]`, `[작성 규칙]`, Stop Gate, `[가설]`/`[확인 필요]` 태그, 근거 없는 미화·창작 금지 가드 반영.
  - **일상 예시 프롬프트 4종 추가** (`# 📌 일상에서 바로 써 보는 큰 박(기준 전환) 예시 프롬프트` + `## 예시 1~4`): 느린 학습·업무 속도, 반응 적은 글·기획, 무관해 보이는 경험·취미, 말수 적은 소통 방식.
  - **문체 윤문 (`humanize-korean`)**: `태도`, `원출처`, `수용`, `포착`, `타파`, `유유자적`, `무용지물` 등 딱딱한 표현 및 금지어 0건 확인.
- `data/navigation.json`, `data/page-registry.json`: 03강 `description` 동기화.

### 검증 결과
- 금지어(`태도|원자료|원출처|확증|...`) 및 마크다운 서식 위반 검색 -> 0건
- 렌더링 결과(`dist/thinking-with-ai/eastern-thinking-zhuangzi-gourd/index.html`) 내 `[가설]`·`[확인 필요]` 평문 출력 확인
- `python3 scripts/build.py` -> Exit 0 (`Pages: 319`, `Assets: 242`, `Routes: 319`)
- `python3 scripts/audit_prompts.py` -> Exit 0 (`Audited 319 markdown pages and 232 image assets`, 경고 0건)
- `python3 -m unittest discover -s tests` -> Exit 0 (`Ran 112 tests in 36.309s, OK (skipped=5)`)


---

## [20:31] 03강 및 장자 스니펫 `혜자(惠子·혜시, 惠施)` 한자 병기 보완

### 변경 파일
- `pages/sections/thinking-with-ai/eastern-thinking-zhuangzi-gourd.md`: 19줄 `**혜자(惠子·본명 혜시, 惠施)**`, 30줄 비교표 헤더 `| 구분 | 혜자(惠子·혜시, 惠施) | 장자(莊子) |`.
- `pages/sections/prompt-snippets/zhuangzi-gourd.md`: 17줄 `혜자(惠子·본명 혜시, 惠施)`.

### 검증 결과
- 빌드 HTML(`dist/thinking-with-ai/eastern-thinking-zhuangzi-gourd/index.html`, `dist/prompt-snippets/zhuangzi-gourd/index.html`) 반영 확인
- `python3 scripts/build.py` -> Exit 0 (`Pages: 319`, `Assets: 242`, `Routes: 319`)
- `python3 scripts/audit_prompts.py` -> Exit 0 (`Audited 319 markdown pages and 232 image assets`, 경고 0건)
- `python3 -m unittest discover -s tests` -> Exit 0 (`Ran 112 tests in 35.715s, OK (skipped=5)`)


---

## [20:34] 03강 에디터 덮어쓰기 복구 및 재동기화

- **원인**: `20:31:20` 에디터 저장으로 `eastern-thinking-zhuangzi-gourd.md` 19줄·30줄 한자 병기 2곳이 되돌아감.
- **조치**: 19줄 `**혜자(惠子·본명 혜시, 惠施)**`, 30줄 `| 구분 | 혜자(惠子·혜시, 惠施) | 장자(莊子) |` 재반영 후 전체 재빌드·검증.
- **검증 결과**:
  - `python3 scripts/build.py` -> Exit 0 (`Pages: 319`, `Assets: 242`, `Routes: 319`)
  - `python3 scripts/audit_prompts.py` -> Exit 0 (경고 0건)
  - `python3 -m unittest discover -s tests` -> Exit 0 (`Ran 112 tests in 35.351s, OK (skipped=5)`)


---

## [20:38] 7코스 04강(`eastern-thinking-reciprocity.md`) 스토리텔링·한자 병기 보강 및 일상 예시 4종 추가

### 변경 파일
- `pages/sections/thinking-with-ai/eastern-thinking-reciprocity.md`
  - **스토리텔링·원리·한자 병기 보강**: `공자(孔子)`, `『논어(論語)』`, `「위령공(衛靈公)」`, `자공(子貢)`, `서(恕, 남의 마음을 헤아림 · Reciprocity)`, `여심(如心: 같을 여 如 + 마음 심 心)`, `추기급인(推己及人)`, `역지사지(易地思之)`, `기소불욕 물시어인(己所不欲 勿施於人)`, 부정형 표현의 지혜(좋은 뜻의 강요 방지), `「이인(里仁)」`, `증자(曾子)`, `일이관지(一以貫之)`, `충서(忠恕)`, `인(仁)`, `충(忠)` vs `서(恕)` 비교표(`진기지위충`, `체(體)`/`용(用)`).
  - **실습 프롬프트 보강**: `[핵심 원리]`, `[작성 규칙]`, Stop Gate, `[가설]`·`[확인 필요]` 태그, 감정 추측·사실 창작 금지 가드 반영.
  - **일상 예시 프롬프트 4종 추가** (`# 📌 일상에서 바로 써 보는 서(恕) 예시 프롬프트` + `## 예시 1~4`): 급한 업무 수정 부탁, 좋은 뜻의 조언 강요 점검, 약속 변경·갑작스러운 부탁, 아쉬운 피드백 존중 있게 고쳐 쓰기.
  - **문체 윤문 (`humanize-korean`)**: `태도`, `자각`, `덕목`, `수양`, `선호`, `수신자`, `요청자`, `~와 관련해` 등 딱딱한 표현·금지어 0건 확인.
- `data/navigation.json`, `data/page-registry.json`: 04강 `description` 동기화.

### 검증 결과
- 금지어(`태도` 등) 및 마크다운 서식 위반 검색 -> 0건
- 빌드 HTML(`dist/thinking-with-ai/eastern-thinking-reciprocity/index.html`) 내 `.itc` 인라인 칩 의도된 3개만 생성, `[가설]`·`[확인 필요]` 평문 출력 확인
- `python3 scripts/build.py` -> Exit 0 (`Pages: 319`, `Assets: 242`, `Routes: 319`)
- `python3 scripts/audit_prompts.py` -> Exit 0 (`Audited 319 markdown pages and 232 image assets`, 경고 0건)
- `python3 -m unittest discover -s tests` -> Exit 0 (`Ran 112 tests in 34.908s, OK (skipped=5)`)


---

## [20:43] 7코스 누락 개념 도안 3종(02강·04강·09강) 생성·보정·WebP 변환 및 삽입

### 생성 이미지 (WebP, 1344x756)
- `assets/images/thinking-with-ai/eastern-thinking-silsagusi/concept.webp` (76.3 KB): 02강 실사구시(實事求是) 도안
- `assets/images/thinking-with-ai/eastern-thinking-reciprocity/concept.webp` (79.5 KB): 04강 충서(忠恕) 도안 (초기 생성본 `怒` 오자를 `NotoSansKR-Bold.ttf`로 2곳 정밀 보정해 `恕`로 고해상도 검수 완료)
- `assets/images/thinking-with-ai/eastern-thinking-practice/concept.webp` (78.5 KB): 09강 지행합일(知行合一) 3단계 흐름도

### 수정 마크다운
- `pages/sections/thinking-with-ai/eastern-thinking-silsagusi.md`: 실사구시 개념도 삽입
- `pages/sections/thinking-with-ai/eastern-thinking-reciprocity.md`: 충서 개념도 삽입
- `pages/sections/thinking-with-ai/eastern-thinking-practice.md`: 지행합일 개념도 삽입
- 이로써 7코스 전체 10개 페이지(허브 + 01~09강) 모두 개념 도안 완비.

### 검증 결과
- `python3 scripts/build.py` -> Exit 0 (`Pages: 319`, `Assets: 245`, `Routes: 319`)
- `python3 scripts/audit_prompts.py` -> Exit 0 (`Audited 319 markdown pages and 235 image assets`, 경고 0건)
- `python3 -m unittest discover -s tests` -> Exit 0 (`Ran 112 tests in 34.654s, OK (skipped=5)`)


---

## [20:48] 7코스 05강(`eastern-thinking-harmony-in-diversity.md`) 스토리텔링·한자 병기 보강 및 일상 예시 4종 추가

### 변경 파일
- `pages/sections/thinking-with-ai/eastern-thinking-harmony-in-diversity.md`
  - **스토리텔링·비교표·한자 병기 보강**: `『논어(論語)』`, `「자로(子路)」`, `공자(孔子)`, `화이부동(和而不同, Harmony in Diversity)`, `동이불화(同而不和)`, `군자(君子)`, `소인(小人)`, `의(義)`, `부화뇌동(附和雷同)`, `『춘추좌씨전(春秋左氏傳)』`(`『좌전(左傳)』`), `소공(昭公)`, `제(齊)나라 경공(景公)`, `안영(晏嬰)`, `량구거(梁丘據·양구거)`, `화갱(和羹)`, `이수제수(以水濟水)`, `오음(五音)·육률(六律)`, `약금슬지전일(若琴瑟之專壹)`, `야누스 사고(Janusian Thinking)` 병기 및 `화(和) vs 동(同)` 비교표 추가.
  - **실습 프롬프트 보강**: `비교 2` 프롬프트에 `[핵심 원리]`, `[작성 규칙]`, Stop Gate, `[가설]`·`[확인 필요]` 태그, 원칙(`의, 義`) 보호 및 창작 금지 가드 반영.
  - **일상 예시 프롬프트 4종 추가** (`# 📌 일상에서 바로 써 보는 화이부동(和而不同) 예시 프롬프트` + `## 예시 1~4`): 일하는 방식이 다른 동료 협업, 회의에서 소신·빈틈 짚기, 여행 스타일 다른 동행 일정 나누기, 맞장구치는 AI를 빈틈 채우는 파트너로 바꾸기.
  - **문체 윤문 (`humanize-korean`)**: `태도`, `간언`, `획일화`, `쇠퇴`, `단조로운`, `~을 통해`, `~에 대한`, 줄표(`—`), `*(...)*` 등 0건 확인.
- `data/navigation.json`, `data/page-registry.json`: 05강 `description` 동기화.

### 검증 결과
- 금지어(`태도` 등) 및 마크다운 서식 위반 검색 -> 0건
- 빌드 HTML(`dist/thinking-with-ai/eastern-thinking-harmony-in-diversity/index.html`) 내 `.itc` 오변환 0건, `[가설]`·`[확인 필요]` 평문 출력 확인
- `python3 scripts/build.py` -> Exit 0 (`Pages: 319`, `Assets: 245`, `Routes: 319`)
- `python3 scripts/audit_prompts.py` -> Exit 0 (`Audited 319 markdown pages and 235 image assets`, 경고 0건)
- `python3 -m unittest discover -s tests` -> Exit 0 (`Ran 112 tests in 34.178s, OK (skipped=5)`)


---

## [20:57] 7코스 06강(`eastern-thinking-timely-mean.md`) 스토리텔링·실천 5법·한자 병기 보강, 도안 보정 및 일상 예시 4종 추가

### 변경 파일
- `pages/sections/thinking-with-ai/eastern-thinking-timely-mean.md`
  - **스토리텔링·실천법·한자 병기 보강**: `『예기(禮記)』`, `「중용(中庸)」`, `주희(朱熹)`, `『중용장구(中庸章句)』`, `시중(時中, Timely Mean)`, `중(中)`·`용(庸, 평상 平常)`, `과(過)`·`불급(不及)`, `군자(君子)`·`소인(小人)`, `반(反)`, `계신(戒愼)` vs `무기탄(無忌憚)` 비교표, `맹자(孟子)`, `공자(孔子)`, `성지시자(聖之時者)`, `중화(中和)`(`치중화 천지위언 만물육언`), `과유불급(過猶不及)`(`『논어(論語)』` `「선진(先進)」` `자장(子張)`·`자하(子夏)`), 일상 실천 5가지(`『대학(大學)』` `선후(先後)` · `경중(輕重)·본말(本末)·완급(緩急)` · `의(義)` · `권도(權道)` · `태종(太宗)`/`권근(權近)` · `정조(正祖)`/`칠정(七情)`), 결정 전 4질문(사실·원칙·피해·되돌림 가능성), 흔한 오해 3가지 반영.
  - **실습 프롬프트 보강**: `[핵심 원리]`, 결정 전 4질문, Stop Gate, `[가설]`·`[확인 필요]` 태그, 추상 조언·임의 점수·사실 창작 금지 가드 반영.
  - **일상 예시 프롬프트 4종 추가** (`# 📌 일상에서 바로 써 보는 시중(時中) 예시 프롬프트` + `## 예시 1~4`): 팀원별 지원 수위, 몰린 업무 경중·완급·선후와 권도 예외, 감정 격할 때 한 박자 멈추기(칠정), 컨디션 흔들릴 때 루틴 강도 조절.
  - **문체 윤문 (`humanize-korean`)**: `태도`, `원자료`, `에 대해`, `도덕률`, `임의 점수화`, 줄표(`—`), 볼드 뒤 괄호 붙여쓰기 등 0건 확인.
- `assets/images/thinking-with-ai/eastern-thinking-timely-mean/concept.webp`: 우측 하단 `원자료 검증·부족 시 보류` -> `원래 자료 검증·부족 시 보류` 정밀 보정 및 고해상도 검수 완료.
- `data/navigation.json`, `data/page-registry.json`: 06강 `description` 동기화.

### 검증 결과
- 금지어(`태도`·`원자료` 등) 및 마크다운 서식 위반 검색 -> 0건
- 빌드 HTML(`dist/thinking-with-ai/eastern-thinking-timely-mean/index.html`) 내 `.itc` 의도된 2개만 생성, `[가설]`·`[확인 필요]` 평문 출력 확인
- `python3 scripts/build.py` -> Exit 0 (`Pages: 319`, `Assets: 245`, `Routes: 319`)
- `python3 scripts/audit_prompts.py` -> Exit 0 (`Audited 319 markdown pages and 235 image assets`, 경고 0건)
- `python3 -m unittest discover -s tests` -> Exit 0 (`Ran 112 tests in 36.374s, OK (skipped=5)`)


---

## [21:01] 06강 제목 변경(`06. 적당히 반반 맞추는 게 중용일까요?`) 8개 파일 동기화 및 시중 정의 도입 보강

### 변경 파일 (8건)
- `pages/sections/thinking-with-ai/eastern-thinking-timely-mean.md`: 제목 변경 및 개념 도입부에 `원칙(의, 義)을 기준으로 지금 상황에 맞는 최선을 고르는 판단` 명시.
- `data/navigation.json`, `data/page-registry.json`
- `pages/sections/thinking-with-ai/eastern-thinking.md`, `eastern-thinking-harmony-in-diversity.md`, `eastern-thinking-wuwei.md`
- `pages/sections/prompt-snippets/timely-mean.md`, `docs/plans/eastern-thinking/blueprint.md`

### 검증 결과
- 구 제목(`모두에게 똑같이 대하는 게 공정일까요`) 잔여 검색 -> 0건
- `python3 scripts/build.py` -> Exit 0 (`Pages: 319`, `Assets: 245`, `Routes: 319`)
- `python3 scripts/audit_prompts.py` -> Exit 0 (경고 0건)
- `python3 -m unittest discover -s tests` -> Exit 0 (`Ran 112 tests in 35.415s, OK (skipped=5)`)


---

## [21:05] 06강 설명문(description) 쉬운 말로 동기화 (3-B 확정)

- **변경 내용**: `무조건 절반으로 나누지 않고, 지켜야 할 원칙을 세운 뒤 지금 상황에 가장 알맞은 행동을 고르는 법을 익힙니다. (시중, 時中)`
- **동기화 파일 (3건)**: `pages/sections/thinking-with-ai/eastern-thinking-timely-mean.md`, `data/navigation.json`, `data/page-registry.json`
- **검증 결과**: `build.py` Exit 0 (`Pages: 319`, `Assets: 245`), `audit_prompts.py` Exit 0 (경고 0건), `unittest` Exit 0 (`Ran 112 tests in 39.057s, OK (skipped=5)`)


---

## [21:10] `서(恕)` 한자 병기 보완 및 7코스 허브 도안 1~3부 제목·`04 서(恕)` 정밀 보정

### 변경 파일
- `assets/images/thinking-with-ai/eastern-thinking/concept.webp`: 원본 JPG 기반 `04 서(恕) · 내 요구 돌아보기` 및 1~3부 확정 제목(`1부 · 선입견 내려놓고 다시 보기`, `2부 · 다름을 살려서 함께 풀기`, `3부 · 멈출 때를 알고 실행하기`) 균일 폰트 크기로 보정 후 고해상도 검수 완료.
- `pages/sections/thinking-with-ai/eastern-thinking-reciprocity.md`: 25줄 `‘서(恕)’`, 62·107·181줄 `‘충(忠)’`·`‘서(恕)·기소불욕 물시어인’`.
- `pages/sections/thinking-with-ai/eastern-thinking-practice.md`: 43줄 `관계 (서, 恕)`, 60줄 `04강 서(恕)`.
- `pages/sections/thinking-with-ai/eastern-thinking.md`: 17줄 이미지 설명 `서(恕)·화이부동·시중`.

### 검증 결과
- `python3 scripts/build.py` -> Exit 0 (`Pages: 319`, `Assets: 245`, `Routes: 319`)
- `python3 scripts/audit_prompts.py` -> Exit 0 (경고 0건)
- `python3 -m unittest discover -s tests` -> Exit 0 (`Ran 112 tests in 35.963s, OK (skipped=5)`)


---

## [21:13] 가이드라인 원어 병기 필수화 및 기검토 6개 파일 한자 병기 일괄 보완

### 변경 파일 (7건)
- `docs/prompt-page-guidelines.md` (4절): 인물·책(경전·문헌)·원리·원칙·고유 개념 첫 등장 시 원어(한자·영문) 병기 **필수(의무)** 및 작업 완료 전 기계적 전수 점검 규칙 명문화.
- `pages/sections/thinking-with-ai/eastern-thinking.md`: 표·출처의 `김정희(金正喜)`, `장자(莊子)`, `큰 박(대호, 大瓠)`, `공자(孔子)`, `중용(中庸)`, `노자(老子)`, `손자(孫子)`, `주역(周易)`, `왕양명(王陽明)` 한자 병기.
- `pages/sections/thinking-with-ai/eastern-thinking-dependent-origination.md` & `pages/sections/prompt-snippets/dependent-origination.md`: `『잡아함경(雜阿含經)』`, `〈무문경(無聞經)〉`, `〈법설의설경(法說義說經)〉` 병기.
- `pages/sections/thinking-with-ai/eastern-thinking-silsagusi.md`: `무학대사(無學大師)`, `도선(道詵)`, `김경연(金敬淵)`, `조인영(趙寅永)`, `진흥왕(眞興王)`, `이상적(李尙迪)`, `조희룡(趙熙龍)` 병기.
- `pages/sections/prompt-snippets/timely-mean.md`: `공자(孔子)`, `자장(子張)`, `자하(子夏)` 병기.
- `pages/sections/prompt-snippets/wuwei-step-back.md`: `『논어(論語)』`, `『중용(中庸)』`, `『도덕경(道德經)』`, `『장자(莊子)』` 병기.

### 검증 결과
- 기검토 12개 파일(허브 + 01~06강 + 신규 스니펫 5종) 인물·책·개념 원어 병기 자동 스캔 -> 누락 **0건**
- `python3 scripts/build.py` -> Exit 0 (`Pages: 319`, `Assets: 245`, `Routes: 319`)
- `python3 scripts/audit_prompts.py` -> Exit 0 (경고 0건)
- `python3 -m unittest discover -s tests` -> Exit 0 (`Ran 112 tests in 35.279s, OK (skipped=5)`)


---

## [21:18] 7코스 07강(`eastern-thinking-wuwei.md`) 스토리텔링·원어 병기 보강 및 일상 예시 4종 추가

### 변경 파일
- `pages/sections/thinking-with-ai/eastern-thinking-wuwei.md`
  - **스토리텔링·비교표·원어 병기 보강**: `노자(老子)`, `『도덕경(道德經)』`, `무위(無爲, Wuwei)`, `무위자연(無爲自然, Wuwei & Spontaneity)`, `유위(有爲)`·`작위(作爲)`·`불위(不爲)` 3자 비교표, `위(爲)`/`위(僞)` 풀이, `자연(自然, 스스로 그러함)`, `상선약수(上善若水)`, `치대국 약팽소선(治大國 若烹小鮮)`, 대표 구절 5개(제2·3·37·43·57·64장)와 `최진석(崔珍碩)` 교수의 `무불위(無不爲)` 강조 해석, `『논어(論語)』` `「위령공(衛靈公)」` `공자(孔子)`·`순(舜)임금`·`주희(朱熹·주자)`의 정치·교육 무위 풀이 반영.
  - **실습 프롬프트 보강**: `1단계`, `2단계` 프롬프트에 `[핵심 원리]`, `[작성 규칙]`, Stop Gate, `[가설]`·`[확인 필요]` 태그, 안전·위기 즉시 개입 및 방임 금지 가드 반영.
  - **일상 예시 프롬프트 4종 추가** (`# 📌 일상에서 바로 써 보는 무위(無爲) 예시 프롬프트` + `## 예시 1~4`): 후배 초안 위임 점검, 자녀·학생 과제 과잉 간섭 덜어내기, 지인 고민에 대신 결론 내리지 않고 돕기, AI를 대필에서 힌트 코치로 바꾸기.
  - **문체 윤문 (`humanize-korean`)**: `태도`, `원자료`, `유유자적`, `배척`, `역동성`, `에 대해` 등 금지어·딱딱한 표현 0건 확인.
- `data/navigation.json`, `data/page-registry.json`: 07강 `description` 동기화.

### 검증 결과
- 원어(한자) 병기 자동 스캔 누락 -> **0건**
- 금지어(`태도`·`원자료` 등) 및 마크다운 서식 위반 검색 -> **0건**
- 빌드 HTML(`dist/thinking-with-ai/eastern-thinking-wuwei/index.html`) 내 `.itc` 의도된 3개만 생성, `[가설]`·`[확인 필요]` 평문 출력 확인
- `python3 scripts/build.py` -> Exit 0 (`Pages: 319`, `Assets: 245`, `Routes: 319`)
- `python3 scripts/audit_prompts.py` -> Exit 0 (`Audited 319 markdown pages and 235 image assets`, 경고 0건)
- `python3 -m unittest discover -s tests` -> Exit 0 (`Ran 112 tests in 35.090s, OK (skipped=5)`)


---

## [21:21] 07강 스토리텔링 자연스러운 산문 재구성, `노자(老子)` 병기 보완 및 06·07강 백틱 제거

### 변경 파일
- `pages/sections/thinking-with-ai/eastern-thinking-wuwei.md`: 불릿 사전식 서술을 프라이팬 작은 생선 굽기(치대국 약팽소선) → 무위·유위·불위 → 자연·상선약수 → 무불위(최진석 교수)·대표 구절 → 순임금·주희(정치·교육) → 3자 비교표·도안의 자연스러운 산문 스토리텔링으로 재구성; `source:`·64줄 `노자(老子)` 보완 및 21줄 백틱 제거.
- `pages/sections/prompt-snippets/wuwei-step-back.md` (+ `data/navigation.json`, `data/page-registry.json`): `description` 끝 `(노자(老子) 『도덕경(道德經)』)` 및 89줄 `노자(老子)` 보완.
- `pages/sections/thinking-with-ai/eastern-thinking-timely-mean.md`: 25·28·74줄 백틱을 작은따옴표(`‘...’`)로 정리.

### 검증 결과
- 금지어(`태도`·`원자료` 등)·백틱·서식 위반 검색 -> **0건**
- `python3 scripts/build.py` -> Exit 0 (`Pages: 319`, `Assets: 245`, `Routes: 319`)
- `python3 scripts/audit_prompts.py` -> Exit 0 (경고 0건)
- `python3 -m unittest discover -s tests` -> Exit 0 (`Ran 112 tests in 35.868s, OK (skipped=5)`)


---

## [21:23] 07강 핵심 철학 한자어 전면 병기 보완 (`도(道)`·`성인(聖人)`·`무위(無爲)` 등)

- **수정 파일**: `pages/sections/thinking-with-ai/eastern-thinking-wuwei.md` (17~29줄): `도(道)`, `성인(聖人)`, `무위(無爲)`, `방임(放任)`, `순리(順理)`, `인위(人爲)`, `선(善)`, `만물(萬物)`, `백성(百姓)`, `무위지치(無爲之治)`, `주희(朱熹 · 주자, 朱子)`까지 빠짐없이 한자 병기.
- **검증 결과**: `build.py` Exit 0 (`Pages: 319`, `Assets: 245`), `audit_prompts.py` Exit 0 (경고 0건), `unittest` Exit 0 (`Ran 112 tests in 35.513s, OK (skipped=5)`)


---

## [21:26] 07강 `오늘날의 일터·학습에 옮겨 본 무위(無爲)` 현대적 해석·실습 연결 문단 추가

- **수정 파일**: `pages/sections/thinking-with-ai/eastern-thinking-wuwei.md` (37~41줄): 무위(無爲)의 현대적 해석과 팀 이야기·3단계 실습·일상 예시 4종 연결 안내 추가.
- **검증 결과**: `build.py` Exit 0 (`Pages: 319`, `Assets: 245`), `audit_prompts.py` Exit 0 (경고 0건), `unittest` Exit 0 (`Ran 112 tests in 36.609s, OK (skipped=5)`)


---

## [21:32] 7코스 08강(`eastern-thinking-momentum-timing.md`) 스토리텔링·현대적 해석·원어 병기 보강 및 일상 예시 4종 추가

### 변경 파일
- `pages/sections/thinking-with-ai/eastern-thinking-momentum-timing.md`
  - **스토리텔링·비교표·현대적 해석·원어 병기 보강**: 천 길 산비탈 둥근 돌·계곡 물 비유 산문 스토리텔링으로 `손자(孫子)`, `『손자병법(孫子兵法)』`, `「시계(始計)」`·`「군형(軍形)」`·`「병세(兵勢)」`·`「허실(虛實)」`, `형(形)`·`세(勢)`·`형세(形勢, Momentum & Structure)`, `인리이제권(因利而制權)`, `구지어세 불책어인(求之於勢 不責於人)`, `택인이임세(擇人而任勢)`, `기정(奇正)`, `천(天)`(`음양(陰陽)·한서(寒暑)·시제(時制)`), `병무상세(兵無常勢)`, `사시무상위(四時無常位)`, `『주역(周易)』`, `때(시, 時 · Timing)`, `64괘(六十四卦)`, `건괘(乾卦)`, `길(吉)`·`흉(凶)`, `잠룡(潛龍 · 잠룡물용)`, `비룡(飛龍)`, `상구(上九 · 항룡유회)` 전면 병기.
  - `세(勢) vs 때(時)` 비교표(`다루는 방식` 등 금지어 `태도` 0건) 및 원전·현대 해석 경계 명시, **오늘날의 일과 일상에 옮겨 본 형세(形勢)와 때(時)** 현대적 해석·활용 연결 문단 추가.
  - **실습 프롬프트 보강**: `[핵심 원리]`, `[작성 규칙]`, Stop Gate, `[가설]`·`[확인 필요]` 태그, 성격 단정·창작·아첨 금지 가드 반영.
  - **일상 예시 프롬프트 4종 추가** (`# 📌 일상에서 바로 써 보는 형세(形勢)와 때(時) 예시 프롬프트` + `## 예시 1~4`): 마감 야근 반복 팀 순서 고치기, 의지력 대신 저절로 굴러가는 습관 환경, 지금 나설 때(비룡) vs 준비할 때(잠룡), 기세 과열 시 멈추고 재정비할 신호(항룡유회).
- `data/navigation.json`, `data/page-registry.json`: 08강 `description` 동기화.

### 검증 결과
- 원어 병기 자동 스캔 누락 -> **0건**
- 금지어(`태도`·`원자료` 등)·백틱·서식 위반 검색 -> **0건**
- 빌드 HTML(`dist/thinking-with-ai/eastern-thinking-momentum-timing/index.html`) 내 `.itc` 의도된 4개만 생성, `[가설]`·`[확인 필요]` 평문 출력 확인
- `python3 scripts/build.py` -> Exit 0 (`Pages: 319`, `Assets: 245`, `Routes: 319`)
- `python3 scripts/audit_prompts.py` -> Exit 0 (`Audited 319 markdown pages and 235 image assets`, 경고 0건)
- `python3 -m unittest discover -s tests` -> Exit 0 (`Ran 112 tests in 35.239s, OK (skipped=5)`)


---

## [21:40] 7코스 09강(`eastern-thinking-practice.md`) 스토리텔링·현재적 의미·활용 보강 및 종합 예시 3종 추가 (7코스 전 과정 완료)

### 변경 파일
- `pages/sections/thinking-with-ai/eastern-thinking-practice.md`
  - **스토리텔링·비교표·현재적 의미·원어 병기 보강**: 먹고자 하는 마음(`의, 意`)에서 출발하는 산문 스토리텔링으로 `왕양명(王陽明)`, `서애(徐愛)`, `『전습록(傳習錄)』`(`서애록, 徐愛錄`), `지행합일(知行合一, Unity of Knowledge and Action)`, `지(知)`·`행(行)`, `주지(主旨)`, `심즉리(心卽理)`, `주자학(朱子學)`의 `선지후행(先知後行)` 대비표(`주희(朱熹 · 주자, 朱子)`의 `지행병진(知行並進)` 구분), `양지(良知)`·`천리(天理)`·`격물치지(格物致知)`·`치양지(致良知)`(`양명학(陽明學)` 3강령), `소크라테스(Socrates)` 비교 및 일부 학계 비판(`선행후지(先行後知)`·`지행괴리설(知行乖離說)`) 반영.
  - **오늘날의 AI 학습·일상에서 지행합일(知行合一)의 현재적 의미와 활용** 문단 추가 및 활동 A·B·C 내 1~8강 개념 한자 전면 병기.
  - **코치 프롬프트 업그레이드 + 유형별 종합 예시 프롬프트 3종 추가** (`# 📌 내 고민 유형별 7코스 종합 예시 프롬프트` + `## 예시 1~3`): 팀 협업 갈등·마감 지연(`실사구시+화이부동+형세와 때`), 자기비하·완벽주의 돌파(`연기+장자의 큰 박+지행합일`), 부탁·과잉 도움 관계 정리(`서+시중+무위`).
- `data/navigation.json`, `data/page-registry.json`: 09강 `description` 동기화.

### 7코스 전체 15개 페이지 최종 검증 결과
- 원어(한자·영문) 병기 자동 스캔(허브 + 01~09강 + 신규 스니펫 5종): 실제 누락 **0건**
- 금지어(`태도`·`원자료` 등)·백틱·서식 위반 검색: **0건**
- 개념 도안 완비: 7코스 전체 10개 페이지(허브 + 01~09강) 모두 WebP 도안 완비
- 빌드 HTML(`dist/thinking-with-ai/eastern-thinking-practice/index.html`) 내 `.itc` 의도된 3개만 생성, `[가설]`·`[확인 필요]` 평문 출력 확인
- `python3 scripts/build.py` -> Exit 0 (`Pages: 319`, `Assets: 245`, `Routes: 319`)
- `python3 scripts/audit_prompts.py` -> Exit 0 (`Audited 319 markdown pages and 235 image assets`, 경고 0건)
- `python3 -m unittest discover -s tests` -> Exit 0 (`Ran 112 tests in 34.579s, OK (skipped=5)`)


---

## [21:51] 09강 개념 도안 재생성(v2: 선지후행의 함정 vs 지행합일 좌우 대비형) 교체 및 검증

- **교체 이미지**: `assets/images/thinking-with-ai/eastern-thinking-practice/concept.webp` (1344x756, 78.9 KB) — `지행합일(知行合一) · 아는 것과 행하는 것은 하나` (`읽고 미루기 · 선지후행의 함정` vs `판단 수정 · 바로 한 걸음 실행`), 고해상도 한글·한자 오타 0건 검수 완료.
- **수정 파일**: `pages/sections/thinking-with-ai/eastern-thinking-practice.md` 33줄 이미지 설명(`alt`) 동기화.
- **검증 결과**: `build.py` Exit 0 (`Pages: 319`, `Assets: 245`), `audit_prompts.py` Exit 0 (경고 0건), `unittest` Exit 0 (`Ran 112 tests in 36.004s, OK (skipped=5)`)


---

## [22:22] 7코스 「사람과 상황을 읽는 눈」 및 신규 동양 사고법 스니펫 5종 종합 편집·개선

### 작업 개요
- **요청**: 독립 검토 지시서(P0·P1·P2)를 바탕으로 1차 원전·역사 사실 재검증, 핵심 vs 심화(`조금 더 알아보기`) 위계 조정, 06강 시중 개념도 재생성·실습 뒤 이동, 01·07강 개념도 문구 정밀 보정, 실생활 프롬프트 정교화 및 선별 추가 3종(02·07·09강), 전 15페이지 `#lightbox` 확대 적용 및 출처·기획 문서 동기화
- **위험도**: 고위험 (High — 19개 마크다운·문서 및 3개 개념도 이미지 수정, 공통 템플릿·CSS·렌더러·JSON 스키마·`og-cover.png` 무변경)
- **사전 승인**: 모델 적합성 점검 및 사전 보고 후 사용자 명시적 승인(`1, 전체 수정하라`) 확인 후 실행

### 수정한 파일 (총 22개)
- **7코스 원고 및 연동 (12개)**:
  - `pages/sections/thinking-with-ai/eastern-thinking.md` (`#lightbox`)
  - `pages/sections/thinking-with-ai/eastern-thinking-dependent-origination.md` (씨앗·흙·물·햇빛 비유, 유전·환멸 원전 분리, 인·연 비고정화, `조금 더 알아보기`, 4.5 실험 보강, 선택형 안내, 02강 연결, `#lightbox`)
  - `pages/sections/thinking-with-ai/eastern-thinking-silsagusi.md` (국보 표기 현행화, 감정·단일 인과 추정 완화, 원래 자료 한계 명시, 학술 용어 `조금 더 알아보기` 이동, 신규 예시 1 `AI 요약과 원래 문서 대조`, 03강 연결, `#lightbox`)
  - `pages/sections/thinking-with-ai/eastern-thinking-zhuangzi-gourd.md` (`약 900리터` 삭제, 사마표 `요주` 주석·「인간세」 `무용지용` 분리, `소요유` 원전·응용 분리, 예시 2 버리기·작은 실험 보강, 04강 연결, `#lightbox`)
  - `pages/sections/thinking-with-ai/eastern-thinking-reciprocity.md` (`설문해자` 형성자 vs 기억 풀이 구분, 주희 『논어집주』 귀속, 3단계 연결, `조금 더 알아보기`, 예시 1 내가 먼저 감당할 몫 보강, 05강 연결, `#lightbox`)
  - `pages/sections/thinking-with-ai/eastern-thinking-harmony-in-diversity.md` (공자–안영 직접 기원 단정 완화, 합리적 동의 허용·억지 반대 금지, 비교 실습 한계 안내, 예시 2 보강, 06강 연결, `#lightbox`)
  - `pages/sections/thinking-with-ai/eastern-thinking-timely-mean.md` (시중 개념도 AI 비교 실습 뒤 이동, 최초 판단표 스포일러 제거, 판본·권근·정조·중화 등 `조금 더 알아보기` 이동, 07강 연결, `#lightbox`)
  - `pages/sections/thinking-with-ai/eastern-thinking-wuwei.md` (주방 비유 현대 풀이 구분, `불위(不爲)` → `방임`, 최진석·주희(`득인이임중직`)·유가/도가 무위 구분을 `조금 더 알아보기`로 이동, 신규 예시 1 `반복해서 대신 처리하는 일 줄이기`, 08강 연결, `#lightbox`)
  - `pages/sections/thinking-with-ai/eastern-thinking-momentum-timing.md` (`사시무상위` 편명 `「병세」` → `「허실」` 정정, 3질문 교육용 통합 분리, `주역` 점술 금지·예시 3 재판단 시점 보강, 09강 연결, `#lightbox`)
  - `pages/sections/thinking-with-ai/eastern-thinking-practice.md` (일상 질문 도입, 학술 심화 `조금 더 알아보기` 및 이주강(2012) 귀속, 신규 예시 1 `내가 알고 있다고 말한 것과 실제 행동 비교`, 후보 A·B·C 핵심을 예시 2~4에 통합, `#lightbox`)
  - `pages/sections/thinking-with-ai/references.md` (7코스 `[76]`~`[86]` 추가 원전·연구 출처 동기화, 총 86건 유지, 코스명 통일)
  - `pages/sections/thinking-with-ai.md` (270행 링크 텍스트 `사람과 상황을 읽는 눈` 통일)
- **신규 스니펫 5종 (5개)**: `pages/sections/prompt-snippets/{dependent-origination,zhuangzi-gourd,harmony-in-diversity,timely-mean,wuwei-step-back}.md` (원전 정확성 동기화, 치즈·버터 가공 과정 구분, `웃으며` 삭제·제목 균형 안내, 한 줄 vs 대표 용도 구분, Stop Gate·최대 개수·`[가설]` 표기 정교화, 시중 추가 프롬프트 9.4 보강, 전 5종 `#lightbox`)
- **기획·출처 문서 (2개)**: `docs/plans/eastern-thinking/blueprint.md`, `docs/plans/eastern-thinking/sources.md`
- **개념 이미지 (3개, 1344x756 WebP, 1MB 이하, `og-cover.png` 보존)**:
  - `assets/images/thinking-with-ai/eastern-thinking-timely-mean/concept.webp` (v2 재생성: 3조건 통합 묶음 → 단일 분기선 → 3상황 분기, `68.5 KB`)
  - `assets/images/thinking-with-ai/eastern-thinking-wuwei/concept.webp` (문구 보정: `3. 도움이 필요한 신호에 다시 돕기`, 하단 결과 보장 표현 완화, `79.2 KB`)
  - `assets/images/thinking-with-ai/eastern-thinking-dependent-origination/concept.webp` (문구 보정: `관찰 사실 · 겪은 일 그대로 분리`, `62.2 KB`)

### 검증 결과
- **상태**: **PASS**
- **검증 모드**: 독립 상위 검증 (Independent Higher-Tier, `research` subagent `Model: "pro"`, `69a41aed-980a-41e9-b652-d8a047cfe2b0`) + 브라우저 실사 검증 (`browser` subagent `e69463fb-9eb0-400d-9cfa-165b59021d94`) + 로컬 빌드·감사·단위 테스트
- **실행 검증 증적**:
  - 정적 규칙 스캔 (17개 파일): 금지어·금지 문법·em dash·`###` 스킵·`[자유 입력]`·`#lightbox` 누락 **0건**
  - `python3 scripts/build.py`: Exit 0 (`Pages: 319`, `Assets: 245`, `Routes: 319`)
  - `python3 scripts/audit_prompts.py` (`--strict` 포함): Exit 0 (`Audited 319 markdown pages and 235 image assets`, 경고 0건)
  - `python3 -m unittest discover -s tests`: Exit 0 (`Ran 112 tests in 36.057s`, `OK (skipped=5)`)
  - 브라우저 검증 (`http://localhost:8766`, 8개 핵심 URL × `1280x800`·`390x844`·`320x640`, 라이트·다크 모드): 가로 넘침 **0건(24/24)**, `concept.webp` 전수 HTTP 200(`1344x756`), `#lightbox` 클릭·`Escape`·`Enter`·닫기 버튼·포커스 복원 모두 PASS, 06강 스포일러 제거 및 실습 뒤 배치(`4150 > 3985`)·08강 실습 뒤 배치(`5201 > 4658`) 확인, 복사 버튼·`.itc` 칩·실시간 미리보기 정상 및 사이트 JS 오류 0건
  - 독립 상위 검증: **PASS** (3대 이진 판정 전부 Yes, 차단 결함 0건, 공통 파일·`og-cover.png` 무변경 확인)
  - 미수행 항목(투명 기재): 외부 생성형 AI 모델 실전 대화 테스트는 `미확인(Unverified)` (외부 유료 API 호출 미수행)


---

## [22:34] 독립 재검토 후속 국소 보완 (6항목) 및 검증 완료

### 작업 개요
- **요청**: 독립 재검토 잔여 6개 국소 사항(시중 스니펫 소화제 사례 교체, 실사구시 이미지 하단 문구 보정, 09강 예시 1 입력값 미수정 시 질문 가드 보강, 연기 실험 현실 범위 통일, 02강 역사적 세부 근거 확인 및 사실·평가 분리, `blueprint.md` 6.2절 초기 한 줄 원문과 현재 강화본 차이 기록) 반영
- **사전 승인**: 모델 적합성 점검 및 사전 보고 후 사용자 명시적 승인(`승인`) 확인 후 실행

### 수정한 파일 (총 8개, 공통 템플릿·CSS·렌더러·JSON·`og-cover.png` 무변경)
1. `pages/sections/prompt-snippets/timely-mean.md`: 19행 소화제 사례 → 비의료 일상 사례(`처음 배우는 사람에게는 설명을 더하고 익숙한 사람에게는 필요한 핵심만 짧게 전하는 것`)로 교체
2. `assets/images/thinking-with-ai/eastern-thinking-silsagusi/concept.webp`: 하단 노란 띠 문구 `"설명의 근거를 확인하고, 원래 자료의 한계도 살펴보세요"`로 정밀 보정 (`1344x756`, `73.1 KB`, SHA-256 `276a355a...`)
3. `pages/sections/thinking-with-ai/eastern-thinking-silsagusi.md`: 이미지 `alt` 동기화(`#lightbox` 유지), 1816년 7월 내독(김경연) vs 1817년 6월 8일 68자 심정(조인영) 1차 측면 명문 기준 구분, 1809년 옹방강·완원 교류(사실)와 실증 학풍 수용(평가) 구분
4. `pages/sections/thinking-with-ai/eastern-thinking-practice.md`: 예시 프롬프트 1 `.itc` 입력 칩 3개 유지 + `[작성 규칙]`에 `‘예:’로 시작하는 예시 문장이 그대로 남아 있으면 예시를 분석하지 말고 실제 원칙·행동·조건을 먼저 질문` 가드 추가
5. `pages/sections/thinking-with-ai/eastern-thinking-dependent-origination.md` & `pages/sections/prompt-snippets/dependent-origination.md`: 01강(대표·예시 1)·연기 스니펫(대표) 모두 `"가능한 범위에서 다른 조건은 비슷하게 두고 한 가지만 바꿔 볼 작은 실험, 확인할 결과와 함께 달라진 조건을 간단히 기록할 방법"` 및 단일 경험 인과 단정 금지로 통일
6. `docs/plans/eastern-thinking/blueprint.md`: 6.2절에 초기 확정 짧은 원문(이력 보존)과 현재 서비스 페이지 강화본(다중 AI 일관성 원칙 반영)의 차이 및 `# ⚡ 바로 붙여 쓰는 한 줄` 명칭 검토 메모 기록
7. `docs/plans/eastern-thinking/sources.md`: 02강 항목에 1816·1817년 측면 명문 원문 2건과 `1차 금석문 확정 사실` vs `해설·연구 평가` 구분 기재

### 검증 결과
- **상태**: **PASS**
- **검증 모드**: 독립 상위 검증 (Independent Higher-Tier, `research` subagent `Model: "pro"`, `fd256d74-6e01-4366-87c9-6d2358bfe937`) + 브라우저 실사 검증 (`browser` subagent `e69463fb-9eb0-400d-9cfa-165b59021d94`) + 로컬 빌드·감사·단위 테스트
- **실행 검증 증적**:
  - 정적 규칙 스캔 (5개 서비스 파일): `소화제`·`다른 조건은 유지한 채`·`이끼를 걷어 내고 탁본`·금지어·금지 문법 **0건**
  - `python3 scripts/build.py`: Exit 0 (`Pages: 319`, `Assets: 245`, `Routes: 319`)
  - `python3 scripts/audit_prompts.py --strict`: Exit 0 (`Audited 319 markdown pages and 235 image assets`)
  - `python3 -m unittest discover -s tests`: Exit 0 (`Ran 112 tests in 35.198s`, `OK (skipped=5)`)
  - 브라우저 검증 (`http://localhost:8767`, 5개 핵심 페이지 × `1280x800`·`390x844`·`320x640`): 가로 넘침 **0건(15/15)**, 02강 실사구시 보정 이미지(`1344x756`, HTTP 200) 및 `#lightbox` 확대 문구 정상, 시중 스니펫 `"소화제"` 0건 및 교체 문구 확인, 09강 예시 1 `.itc` 3개 칩 편집·실시간 미리보기 동기화 및 `[작성 규칙]` 가드 확인, 연기 스니펫 현실 범위 반영 확인, 06강 스포일러 없음·실습 뒤 개념도 배치(`4150 > 3985`) 회귀 없음, 사이트 JS 오류 0건
  - 독립 상위 검증: **PASS** (3대 이진 판정 전부 Yes, 차단 결함 0건, `silsagusi/concept.webp` 소스==`dist` SHA-256 일치 및 `og-cover.png` 무변경 확인)
  - 미확인 항목: 외부 생성형 AI 모델 실전 대화 테스트 (`미확인(Unverified)`)


---

## [22:39] 프롬프트 한 스푼 전체 84개 페이지 공통 섹션 명칭 통일 (`⚡ 바로 붙여 쓰는 질문`)

### 작업 개요
- **요청**: `프롬프트 한 스푼` 전체 공통 섹션 명칭 `⚡ 바로 붙여 쓰는 한 줄`을 **`⚡ 바로 붙여 쓰는 질문`**으로 일괄 통일 (카드 `title:` 40건·직하단 안내 문장 31건·관련 문서 3종 포함)
- **사전 승인**: 사전 조사·모델 적합성 점검 후 사용자 명시적 선택·승인 확인 후 실행

### 변경 내역 (총 87개 파일, 공통 코드·템플릿·CSS·JSON·`AGENTS.md`·`docs/agent-policy/` 무변경)
- `pages/sections/prompt-snippets/*.md` (84개 파일):
  - 섹션 제목 84건 (`# ⚡ 바로 붙여 쓰는 질문` 56건, `## ⚡ 바로 붙여 쓰는 질문` 28건 — 기존 헤딩 레벨 보존)
  - 프롬프트 카드 `title:` 40건 (`바로 붙여 쓰는 한 줄` → `바로 붙여 쓰는 질문`)
  - 직하단 안내 문장 31건 (`아래 한 줄을` → `아래 질문을`, `이 한 줄을` → `이 질문을`, `아래 한 줄로` → `아래 질문으로`, `아래 한 줄과` → `아래 질문과`; 사용자 입력 메모용 `한 줄` 표현은 원형 보존)
- 관련 문서 (3개 파일): `docs/plans/eastern-thinking/blueprint.md`, `docs/prompt-writing-guide.md`, `docs/prompt-snippets-kr-cn-techniques.md`

### 검증 결과
- **상태**: **PASS**
- **검증 모드**: 독립 상위 검증 (Independent Higher-Tier, `research` subagent `Model: "pro"`, `44874fe0-6b1b-48e1-87f6-d97e6954b5ba`) + 로컬 빌드·감사·단위 테스트
- **실행 검증 증적**:
  - 잔여 문자열 및 조사 오타 점검 (`pages/sections/prompt-snippets/` 및 `dist/prompt-snippets/` 117개): `바로 붙여 쓰는 한 줄` **0건**, 조사 오타(`질문로`/`질문를` 등) **0건**, `⚡ 바로 붙여 쓰는 질문` **84/84**, 카드 `title:` **40/40**, 도입 문장 **31/31** 일치
  - `python3 scripts/build.py`: Exit 0 (`Pages: 319`, `Assets: 245`, `Routes: 319`)
  - `python3 scripts/audit_prompts.py --strict`: Exit 0 (`Audited 319 markdown pages and 235 image assets`)
  - `python3 -m unittest discover -s tests`: Exit 0 (`Ran 112 tests in 36.169s`, `OK (skipped=5)`)
  - 독립 상위 검증: **PASS** (3대 이진 판정 전부 Yes, 차단 결함 0건, 공통 파일·JSON 무변경 확인)


---

## [22:42] AI와 함께 생각하기 잔여 2개 강의 페이지 표현 통일 (`바로 붙여 쓰는 질문`)

### 작업 개요
- **요청**: 프롬프트 한 스푼 외 `바로 붙여 쓰는 한 줄` 표현이 남아 있던 강의 페이지 2종도 `바로 붙여 쓰는 질문`으로 함께 정리
- **사전 승인**: 사용자 명시적 지시(`진행하시오`) 확인 후 실행

### 변경 내역 (총 2개 파일, `+2 / -2`줄, 공통 코드·템플릿·CSS·JSON 무변경)
- `pages/sections/thinking-with-ai/first-principles-coach.md` (13행): `## 빠른 가정 점검 · 바로 붙여 쓰는 한 줄` -> `## 빠른 가정 점검 · 바로 붙여 쓰는 질문`
- `pages/sections/thinking-with-ai/thinking-fast-slow-substitution.md` (63행): `바로 붙여 쓰는 한 줄 점검은` -> `바로 붙여 쓰는 질문은`

### 검증 결과
- **상태**: **PASS**
- **검증 모드**: 독립 상위 검증 (Independent Higher-Tier, `research` subagent `Model: "pro"`, `308df1db-d770-48e1-9dd5-64fee525c04c`) + 로컬 빌드·감사·단위 테스트
- **실행 검증 증적**:
  - 잔여 문자열 검색 (`pages/`, `dist/`, `data/`, `templates/`, `scripts/`): `바로 붙여 쓰는 한 줄` **0건**
  - 빌드 결과물 확인: `dist/thinking-with-ai/first-principles-coach/index.html:1962` 및 `dist/thinking-with-ai/thinking-fast-slow-substitution/index.html:2018`에 `바로 붙여 쓰는 질문` 반영 확인
  - `python3 scripts/build.py`: Exit 0 (`Pages: 319`, `Assets: 245`, `Routes: 319`)
  - `python3 scripts/audit_prompts.py --strict`: Exit 0 (`Audited 319 markdown pages and 235 image assets`)
  - `python3 -m unittest discover -s tests`: Exit 0 (`Ran 112 tests in 35.680s`, `OK (skipped=5)`)
  - 독립 상위 검증: **PASS** (3대 이진 판정 전부 Yes, 차단 결함 0건)
