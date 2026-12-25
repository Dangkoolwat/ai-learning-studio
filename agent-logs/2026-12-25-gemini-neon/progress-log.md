# 2026-12-25 작업 진행 로그 (Gemini Neon)

## 작업 · 제1원리 사고법 기존 페이지 2종 프롬프트 선택 보강
- **요청 배경**: X 게시물(`https://x.com/alex_prompter/status/2135797891063247241`, "How to use first principles with AI to solve any problem") 분석 결과, 핵심 개념과 사례(주간 보고서 포함)가 기존 「AI와 함께 생각하기 · 제1원리 사고법」 22편 및 「프롬프트 한 스푼」과 약 90% 이상 중복되어 신규 페이지 대신 차별화된 실전 프롬프트 장치 3가지만 기존 2개 페이지에 선별 보강.
- **위험도**: 중간 (Medium) - 공통 템플릿·CSS·`data/*.json` 무변경, 마크다운 2개 파일 본문 보강
- **승인 상태**: 사전 모델 적합성 점검, 수정 범위, 검증 계획 보고 후 사용자 명시적 승인("승인") 획득하여 실행 완료
- **변경 내역 (`2 files changed, 76 insertions(+)`)**:
  - `pages/sections/thinking-with-ai/first-principles-coach.md` (`+54 -0`):
    - `# ④ 한 번에 훑는 7단계 진단 · 후속 질문` 카드 추가 (모바일 390px 1줄 맞춤 반영)
    - `7단계 제1원리 사고 한 번에 진단하기` (인라인 자유 입력 따옴표 칩, 도구·양식·현재 방식 제외 진짜 목표 한 문장 조건 포함)
    - `답변을 받은 뒤 다시 묻는 후속 점검 질문 4가지` (일반 정적 프롬프트, 불필요한 미리보기 없음)
  - `pages/sections/prompt-snippets/audit-assumptions.md` (`+22 -0`):
    - `## 추가 프롬프트` 카드 추가 (`AI의 뻔한 기본 답변에서 숨은 가정 뽑아내기`, 인라인 자유 입력 따옴표 칩 및 `아직 새로운 해결책은 제안하지 마` 조건 포함)
    - `## 💡 AI 활용 TIP` 하단에 가정 분리 단계에서 해결책 요청을 미루는 팁 1줄 추가
- **검증 결과**: **PASS**
  - **빌드·감사·테스트**:
    - `python3 scripts/build.py`: Exit code `0` (`Pages: 177`, `Assets: 86`, `Routes: 177`)
    - `python3 scripts/build.py --check`: Exit code `0`
    - `python3 scripts/audit_prompts.py`: Exit code `0` (`Audited 177 markdown pages and 76 image assets`)
    - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 93 tests`, `OK (skipped=3)`)
  - **브라우저 시각/상호작용 검증** (`2417ced9-e12a-49d4-afc3-fe9e7eea3587`, `http://127.0.0.1:8766`, 검증 후 로컬 서버 종료):
    - 데스크톱(`1280×800`) 및 모바일(`390×844`)에서 두 페이지 모두 가로 오버플로 없음, 사이트 콘솔 오류 0건
    - 인라인 칩 편집 시 `.prompt-item__preview-code` 실시간 반영 확인, 정적 프롬프트(`후속 점검 질문 4가지`, `짧은 프롬프트`) 미리보기 미노출 확인
    - 두 페이지 모두 `.prompt-item__source`가 `.practice-step-card` 바깥 최하단 독립 띠 박스로 정상 분리됨 확인
    - 모바일(`390×844`) 1차 점검에서 발견된 `④` 제목 1글자 줄바꿈을 `④ 한 번에 훑는 7단계 진단 · 후속 질문`으로 축약 후 재검증 `PASS`
  - **독립 상위 사후 검증** (`a7e1a781-d9a0-47f1-b22e-f3c2e22b6610`, Independent Higher-Tier): **PASS** (요구사항 구현 `Yes`, 회귀/빌드 무결성 `Yes`, Scope Lock `Yes`, 차단 결함 0건)
- **차기 참고 메모 (비차단)**:
  - 추후 `first-principles-coach.md`의 `description`에 7단계 한 번에 진단 문구를 반영할 경우 `data/page-registry.json`·`data/navigation.json`과 3자 동기화로 별도 진행 권장.

---

## 후속 작업 · `first-principles-coach.md` 제목 원문자(`①`~`④`) 제거
- **요청**: `pages/sections/thinking-with-ai/first-principles-coach.md` 제목 4건에서 원문자(`①`, `②`, `③`, `④`) 제거
- **승인 상태**: 변경안 4줄 보고 후 사용자 명시적 승인("승인") 획득하여 반영 완료
- **변경 내역 (`+4 -4`)**:
  - `pages/sections/thinking-with-ai/first-principles-coach.md`:
    - `## 빠른 가정 점검 · 바로 붙여 쓰는 한 줄`
    - `# 제1원리 사고 코치 · 단계별 실습 프롬프트`
    - `# 반론 및 검증 코치`
    - `# 한 번에 훑는 7단계 진단 · 후속 질문`
- **검증 결과**: **PASS**
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 177`, `Assets: 86`, `Routes: 177`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 93 tests`, `OK (skipped=3)`)
  - 독립 상위 사후 검증 (`943c026f-3bf1-4541-a99f-d4842a81f833`): **PASS** (요구사항 `Yes`, 회귀/빌드 `Yes`, Scope Lock `Yes`, 잔여 원문자 0건 및 `dist/` 반영·출처 독립 박스 확인)


---

## 작업 · 「AI와 함께 생각하기」 3코스(메타인지) 배치 1 제작 (허브 + 1부 01~03강 + 개념도 4종)
- **요청 배경**: X 게시물 검토 후 2차 창작을 배제하고 1차 인지심리학 원전 기반으로 「AI와 함께 생각하기」 3코스(메타인지) 및 4코스(시스템 사고) 확장 마스터 체크리스트(`agent-logs/thinking-with-ai-expansion-checklist.md`)를 수립하고, 1단계로 3코스 배치 1(허브 + 1부 01~03강 + 한국어 개념도 4종)을 제작.
- **위험도**: 높음 (High) - 신규 페이지 4종, WebP 개념도 4종, `data/navigation.json` · `data/page-registry.json` · 섹션 허브 · 참고 문헌 동기화
- **승인 상태**: 사전 모델 적합성 점검, 수정 범위, 검증 계획 보고 후 사용자 명시적 승인("진행") 획득하여 실행 완료
- **변경 내역**:
  - 신규 마크다운 4종 (`humanize-korean` 윤문 및 `prompt-page-guidelines.md` 준수):
    - `pages/sections/thinking-with-ai/metacognition.md` (3코스 허브)
    - `pages/sections/thinking-with-ai/metacognition-overview.md` (`01. 내 생각을 밖에서 바라보기`)
    - `pages/sections/thinking-with-ai/metacognition-fluency.md` (`02. 쉽게 읽힌다고 다 아는 걸까요?`)
    - `pages/sections/thinking-with-ai/metacognition-dunning-kruger.md` (`03. 모를수록 더 자신만만한 이유`)
  - 신규 한국어 개념도 4종 (`1200×900`, WebP 48~56KB):
    - `assets/images/thinking-with-ai/metacognition/concept.webp`
    - `assets/images/thinking-with-ai/metacognition-overview/concept.webp`
    - `assets/images/thinking-with-ai/metacognition-fluency/concept.webp`
    - `assets/images/thinking-with-ai/metacognition-dunning-kruger/concept.webp`
  - 메타데이터·문서 동기화:
    - `data/navigation.json`, `data/page-registry.json` (신규 4페이지 등록 `order` 162~165 및 `references` 문헌 수 16건 → 20건 동기화)
    - `pages/sections/thinking-with-ai.md` (세 번째 학습 주제 블록 추가)
    - `pages/sections/thinking-with-ai/references.md` (3코스 1부 제작 과정 및 1차 문헌 `[17]`~`[20]` 추가)
    - `agent-logs/thinking-with-ai-expansion-checklist.md` (`3-0`~`3-3` 완료 `[x]` 갱신)
- **검증 결과**: **PASS**
  - **빌드·감사·테스트**:
    - `python3 scripts/build.py`: Exit code `0` (`Pages: 181`, `Assets: 90`, `Routes: 181`)
    - `python3 scripts/build.py --check`: Exit code `0`
    - `python3 scripts/audit_prompts.py`: Exit code `0` (`Audited 181 markdown pages and 80 image assets`)
    - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 93 tests`, `OK (skipped=3)`)
  - **브라우저 시각/상호작용 검증** (`9f953e79-8adc-4587-b399-50ee4214c531`, `http://127.0.0.1:8767`, 검증 후 로컬 서버 종료):
    - 6개 URL(`/thinking-with-ai/`, `metacognition/`, `metacognition-overview/`, `metacognition-fluency/`, `metacognition-dunning-kruger/`, `references/`) 데스크톱(`1280×800`)·모바일(`390×844`) 모두 가로 오버플로 0건, 페이지 콘솔 오류 0건
    - 개념도 WebP 5종 모두 `1200×900` 정상 로드, 인라인 칩 실시간 미리보기 반영 확인, `.prompt-item__source` 독립 띠 박스 분리 확인
    - 1차 점검에서 발견된 원문 마크업 표기 2건(`references.md` `[17]`~`[20]` 이탤릭 `*` 및 `03강` 하단 백틱) 수정 후 재빌드·재검증 `PASS`
  - **독립 상위 사후 검증** (`5ca466f3-8536-4055-b804-89fdbdf3539d`, Independent Higher-Tier): **PASS** (요구사항 구현 `Yes`, 회귀/빌드 무결성 `Yes`, Scope Lock `Yes`, 차단 결함 0건)
- **차기 참고 메모 (비차단)**:
  - `pages/sections/thinking-with-ai/references.md` 35행의 기존 백틱(`` `프롬프트 한 스푼` ``)은 배치 1 범위 밖이므로 미수정 유지. 추후 `references.md` 정비 시 정리 참고.


---

## 후속 작업 · `01강 (metacognition-overview.md)` 자기 객관화 비교 카드 추가
- **요청**: 메타인지와 일상어 ‘자기 객관화’의 차이를 [metacognition-overview.md](pages/sections/thinking-with-ai/metacognition-overview.md)에 독립 카드로 추가
- **승인 상태**: 위치·구성 제안 후 사용자 명시적 승인("승인") 획득하여 반영 완료
- **변경 내역 (`+19 -0`)**:
  - `pages/sections/thinking-with-ai/metacognition-overview.md`: `# 혹시 ‘자기 객관화’와 같은 말인가요?` 독립 카드 추가 (거울 vs 계기판·운전대 비유, 3행 비교표, 발표 준비 사례, 심리학 원어 `Self-objectification` 용어 보충, `humanize-korean` 운율 준수)
- **검증 결과**: **PASS**
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 181`, `Assets: 90`, `Routes: 181`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 93 tests`, `OK (skipped=3)`)
  - 독립 상위 사후 검증 (`4ab755dc-f031-4425-a145-a679cb3040e2`, Independent Higher-Tier): **PASS** (요구사항 `Yes`, 회귀/빌드 `Yes`, Scope Lock `Yes`, HTML 정적 렌더링 및 `humanize-korean` C-11/S1 0건 확인)


---

## 작업 · 「AI와 함께 생각하기」 3코스(메타인지) 배치 2 제작 (2부 04~06강 + 개념도 3종)
- **요청 배경**: [thinking-with-ai-expansion-checklist.md](thinking-with-ai-expansion-checklist.md)의 배치 2(2부 `이해의 빈틈 찾기`: 04~06강 + 한국어 개념도 3종 + 허브/03강/JSON/참고문헌 동기화) 진행.
- **위험도**: 높음 (High) - 신규 페이지 3종, WebP 개념도 3종, `data/navigation.json` · `data/page-registry.json` · 허브 · `03강` · 참고 문헌 동기화
- **승인 상태**: 사전 모델 적합성 점검, 수정 범위, 검증 계획 보고 후 사용자 명시적 승인("승인") 획득하여 실행 완료
- **변경 내역**:
  - 신규 마크다운 3종 (`humanize-korean` 윤문 및 `prompt-page-guidelines.md` 준수, SNS 2차 창작 배제):
    - `pages/sections/thinking-with-ai/metacognition-explanatory-depth.md` (`04. 설명해 보기 전엔 모릅니다`)
    - `pages/sections/thinking-with-ai/metacognition-semantic-tree.md` (`05. 잎사귀보다 줄기부터 세우기`)
    - `pages/sections/thinking-with-ai/metacognition-calibration.md` (`06. 내 확신은 몇 점짜리일까요?`)
  - 신규 한국어 개념도 3종 (`1200×900`, WebP 50~60KB, 신규 파일만 개별 WebP 변환하여 기존 이미지 무변경):
    - `assets/images/thinking-with-ai/metacognition-explanatory-depth/concept.webp` (59.8KB)
    - `assets/images/thinking-with-ai/metacognition-semantic-tree/concept.webp` (54.3KB)
    - `assets/images/thinking-with-ai/metacognition-calibration/concept.webp` (50.3KB)
  - 메타데이터·문서 동기화:
    - `pages/sections/thinking-with-ai/metacognition.md` (2부 04~06강 링크 활성화)
    - `pages/sections/thinking-with-ai/metacognition-dunning-kruger.md` (하단 `04강` 다음 링크 연결)
    - `data/navigation.json`, `data/page-registry.json` (`2부 · 이해의 빈틈 찾기` 3강 등록 `order` 166~168 및 `references` 문헌 수 20건 → 24건 동기화)
    - `pages/sections/thinking-with-ai.md`, `pages/sections/thinking-with-ai/references.md` (2부 1차 문헌 `[21]`~`[24]` 추가 및 `24건` 반영)
    - `agent-logs/thinking-with-ai-expansion-checklist.md` (`3-4`~`3-6` 완료 `[x]` 갱신)
- **검증 결과**: **PASS**
  - **빌드·감사·테스트**:
    - `python3 scripts/build.py`: Exit code `0` (`Pages: 184`, `Assets: 93`, `Routes: 184`)
    - `python3 scripts/build.py --check`: Exit code `0`
    - `python3 scripts/audit_prompts.py`: Exit code `0` (`Audited 184 markdown pages and 83 image assets`)
    - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 93 tests`, `OK (skipped=3)`)
  - **브라우저 시각/상호작용 검증** (`9f953e79-8adc-4587-b399-50ee4214c531`, `http://127.0.0.1:8768`, 검증 후 로컬 서버 종료):
    - 6개 URL(`metacognition/`, `metacognition-dunning-kruger/`, `metacognition-explanatory-depth/`, `metacognition-semantic-tree/`, `metacognition-calibration/`, `references/`) 데스크톱(`1280×800`)·모바일(`390×844`) 전 항목 1차 통과
    - 개념도 5종 `1200×900` 정상 로드, 가로 오버플로 0건, 모바일 H1 모두 1줄 깔끔 렌더링, `05강` 인라인 칩 실시간 미리보기 반영 확인, `.prompt-item__source` 독립 띠 박스 확인
    - 브라우저 참고 메모에 따라 `06강` 확신도 콤보 칩을 `[ 90% / 80% / 70% / 60% / 50% ]`로 다듬고 재빌드 완료
  - **독립 상위 사후 검증** (`ee123995-1587-4088-a580-6fdd4c8d7d35`, Independent Higher-Tier): **PASS** (요구사항 `Yes`, 회귀/빌드 `Yes`, Scope Lock `Yes`, `06강` 콤보 칩 파싱 및 `dist/` 정적 HTML·이미지 무결성 확인)


---

## 작업 · 「AI와 함께 생각하기」 3코스(메타인지) 배치 3 제작 및 3코스 본편 완결 (3부 07~09강 + 개념도 3종)
- **요청 배경**: [thinking-with-ai-expansion-checklist.md](thinking-with-ai-expansion-checklist.md)의 배치 3(3부 `점검 루틴 만들기`: 07~09강 + 한국어 개념도 3종 + 3코스 본편 전체 완결 동기화) 진행 및 4코스 진입 전 선결 마일스톤(`안 B` 왼쪽 사이드바 코스 아코디언 개편) 등록.
- **위험도**: 높음 (High) - 신규 페이지 3종, WebP 개념도 3종, `data/navigation.json` · `data/page-registry.json` · 허브 · `06강` · 참고 문헌 동기화
- **승인 상태**: 사전 모델 적합성 점검, 수정 범위, 검증 계획 보고 후 사용자 명시적 승인("진행") 획득하여 실행 완료
- **변경 내역**:
  - 신규 마크다운 3종 (`humanize-korean` 윤문 및 `prompt-page-guidelines.md` 준수):
    - `pages/sections/thinking-with-ai/metacognition-sycophancy.md` (`07. AI가 내 편만 들 때 경계하기`)
    - `pages/sections/thinking-with-ai/metacognition-self-regulation.md` (`08. 계획하고, 멈춰 보고, 돌아보기`)
    - `pages/sections/thinking-with-ai/metacognition-routine.md` (`09. 나만의 주간 메타인지 점검표`)
  - 신규 한국어 개념도 3종 (`1200×900`, WebP 52~65KB):
    - `assets/images/thinking-with-ai/metacognition-sycophancy/concept.webp` (52.0KB)
    - `assets/images/thinking-with-ai/metacognition-self-regulation/concept.webp` (56.2KB)
    - `assets/images/thinking-with-ai/metacognition-routine/concept.webp` (64.7KB)
  - 메타데이터·문서 완결 동기화:
    - `pages/sections/thinking-with-ai/metacognition.md` (3부 07~09강 링크 활성, 9강 전체 완결)
    - `pages/sections/thinking-with-ai/metacognition-calibration.md` (하단 `07강` 다음 링크 연결)
    - `data/navigation.json`, `data/page-registry.json` (`3부 · 점검 루틴 만들기` 3강 등록 `order` 169~171 및 `references` 문헌 수 24건 → 27건 동기화)
    - `pages/sections/thinking-with-ai.md`, `pages/sections/thinking-with-ai/references.md` (3부 1차 문헌 `[25]`~`[27]` 추가, Sharma et al. 2023은 `[10]` 교차 참조, `27건` 반영)
    - `agent-logs/thinking-with-ai-expansion-checklist.md` (`3-7`~`3-10` 완료 `[x]` 갱신 및 4.5절 `안 B` 왼쪽 사이드바 코스 아코디언 개편 마일스톤 등록)
- **검증 결과**: **PASS**
  - **빌드·감사·테스트**:
    - `python3 scripts/build.py`: Exit code `0` (`Pages: 187`, `Assets: 96`, `Routes: 187`)
    - `python3 scripts/build.py --check`: Exit code `0`
    - `python3 scripts/audit_prompts.py`: Exit code `0` (`Audited 187 markdown pages and 86 image assets`)
    - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 93 tests`, `OK (skipped=3)`)
  - **브라우저 시각/상호작용 검증** (`9f953e79-8adc-4587-b399-50ee4214c531`, `http://127.0.0.1:8769`, 검증 후 로컬 서버 종료):
    - 6개 URL(`metacognition/`, `metacognition-calibration/`, `metacognition-sycophancy/`, `metacognition-self-regulation/`, `metacognition-routine/`, `references/`) 데스크톱(`1280×800`)·모바일(`390×844`) 전 항목 1차 통과
    - 개념도 5종 `1200×900` 정상 로드, 가로 오버플로 0건, 모바일 H1 모두 1줄 렌더링, `08강` 콤보 칩 선택 시 실시간 미리보기 반영 확인, `.prompt-item__source` 독립 띠 박스 확인
  - **독립 상위 사후 검증** (`5b1e2969-d21a-4f1e-9839-bfaa995eca5c`, Independent Higher-Tier): **PASS** (요구사항 `Yes`, 회귀/빌드 `Yes`, Scope Lock `Yes`, `dist/` 정적 HTML·이미지 SHA-256 일치 확인)

---

### 2026-12-25 · 4.5절 선결 마일스톤: 안 B 왼쪽 사이드바 코스 아코디언 개편 (`NAV-1`~`NAV-3`)
- **위험도 및 승인**: 고위험(High) · `[모델 적합성 점검]` 선보고 후 사용자 명시적 승인(`진행`) 확인
- **변경 파일 (7개 코드/데이터/테스트 + 2개 로그)**:
  - `core/navigation.py`: `NavigationSubItem.course: str | None = None` 선택 필드 및 비어 있지 않은 문자열 검증 추가
  - `data/navigation.json`: `thinking-with-ai` 3개 코스(`1코스 · 제1원리 사고법`, `2코스 · 멘탈 모델`, `3코스 · 메타인지`) 43개 항목에 `course` 부여, 코스 허브 임시 `group` 제거, `부록` 단독 항목 유지 (타 6개 섹션 무변경)
  - `core/template_engine.py`: `has_courses` 분기 기반 중첩 `.sub-nav-course-item` / `.sub-nav-course-list` / `.is-course-active` / `.sub-nav-course-overview` / `.sub-nav-standalone-item` 정적 HTML 렌더링 (SEO 정적 링크 100% 보존, 비코스 6개 섹션 출력 바이트 단위 무변경)
  - `assets/js/navigation.js`: 코스 아코디언 토글(`.course-group-toggle`, `aria-expanded`, `aria-controls`), 활성 코스·부 자동 펼침, 재귀 `filterRows` 기반 실시간 검색 자동 전개·하이라이트·초기화 원복 구현
  - `assets/css/site.css`: 모든 신규 코스 아코디언 스타일을 `[data-lesson-groups]` 하위 스코프로 엄격 격리하여 3단 위계(`코스 > 부 > 강`) 적용
  - `tests/test_navigation.py`, `tests/test_template_engine.py`: `course` 스키마 및 중첩 렌더링/비코스 섹션 무변경 단위 테스트 3건 추가
  - `agent-logs/thinking-with-ai-expansion-checklist.md`: `NAV-1`~`NAV-3` 완료(`[x]`) 반영
- **검증 결과**: **PASS**
  - **빌드·감사·테스트**:
    - `python3 scripts/build.py`: Exit code `0` (`Pages: 187`, `Assets: 96`, `Routes: 187`)
    - `python3 scripts/build.py --check`: Exit code `0`
    - `python3 scripts/audit_prompts.py`: Exit code `0` (`Audited 187 markdown pages and 86 image assets`)
    - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 96 tests`, `OK (skipped=3)`)
  - **브라우저 UI 동작 및 전 섹션 사이드 이펙트 교차 검증** (`eee87f4d-7339-4a33-bb2b-86a7c0c8452c`, `http://127.0.0.1:4173`, 검증 후 서버 종료, 콘솔 오류 `0`건):
    - Desktop `1280×800` Part A (`thinking-with-ai` 5개 URL): 기본 접힘 4줄, 활성 코스·부 자동 펼침, 클릭·키보드(`Enter`/`Space`) 토글, 실시간 검색 6개 시나리오(`멘탈 모델`, `잎사귀`, `출처`, `손그림`, 0건, 초기화 원복) 전원 **PASS**
    - Desktop `1280×800` Part B (비코스 6개 섹션 전체: `ai-practice`, `prompt-patterns`, `prompt-snippets`, `ready-to-use`, `ai-assistant`, `image-ai`): `.sub-nav-course-item` 0건, 오버플로 0px, 그룹 헤더/활성 강조 정상 **PASS (6/6)**
    - Mobile `390×844` Part C.1 (`thinking-with-ai/metacognition-overview/`): 드로어 열기, 내부 코스 토글 시 드로어 유지, `"2부"` 검색/초기화, `Escape` 닫기 및 포커스 복원 **PASS** (`0px` 오버플로)
  - **독립 상위 사후 검증** (`8d139bc2-9eff-46e8-8ebc-15a51567e53d`, Independent Higher-Tier): **PASS** (요구사항 `Yes`, 회귀/빌드 `Yes`, Scope Lock `Yes`)
- **[차기 참고 메모] (비차단 · Scope Lock으로 이번 작업 미수정)**:
  - 브라우저 모바일 검증(`390×844`) 중 `/prompt-snippets/`에서 `.site-navigation`이 `.site-layout` CSS Grid 안에서 `min-width: auto` 기본값 때문에 긴 `nowrap` 메뉴 제목에 밀려 `9px` 가로 오버플로가 발생하는 **기존 이슈** 관찰 (이번 `안 B` 변경과 무관). 필요 시 별도 승인을 거쳐 `.site-navigation { min-width: 0; }` 1줄 수정으로 해소 가능.
  - `core/template_engine.py` 내부 `_render_sub_link`의 `sub_item` 타입 힌트는 추후 정리 시 `NavigationSubItem`으로 구체화 가능.

---

### 2026-12-25 · 3코스 허브 ‘자기 객관화’ 카드 승격 및 코스 허브 추천 배지 제거 (후속 반영)
- **위험도 및 승인**: 중간(Medium) · `[모델 적합성 점검]` 선보고 후 사용자 명시적 승인(`승인`) 확인
- **변경 파일 (3개 콘텐츠/데이터 + 1개 로그)**:
  - `pages/sections/thinking-with-ai/metacognition.md`: `# 메타인지란 무엇인가요?` 직후에 `# 혹시 ‘자기 객관화’와 같은 말인가요?` 카드 전진 배치
  - `pages/sections/thinking-with-ai/metacognition-overview.md`: 중복 카드 제거 후 첫 카드 말미에 `[3코스 안내 페이지](/thinking-with-ai/metacognition/)` 1줄 링크 배치
  - `data/navigation.json`: `thinking-with-ai` 1·2·3코스 최상단 허브 3건(`first-principles`, `mental-models`, `metacognition`)의 `"featured": true` 제거 (개별 강의 8건의 추천 배지는 유지, 타 6개 섹션 무변경)
- **검증 결과**: **PASS**
  - **빌드·감사·테스트**: `python3 scripts/build.py` (Exit `0`, `Pages: 187`, `Assets: 96`, `Routes: 187`), `python3 scripts/build.py --check` (Exit `0`), `python3 scripts/audit_prompts.py` (Exit `0`), `python3 -m unittest discover -s tests` (Exit `0`, `Ran 96 tests`, `OK (skipped=3)`)
  - **브라우저 시각/기능 검증** (`eee87f4d-7339-4a33-bb2b-86a7c0c8452c`, `http://127.0.0.1:4174`, 검증 후 서버 종료, 콘솔 오류 `0`건):
    - 1·2·3코스 허브 3건 모두 추천 배지 0건 및 1줄 표시(`Range.getClientRects().length === 1`), 개별 강의 추천 배지 8건 유지 확인
    - `metacognition/` 승격 카드 데스크톱(`1280×800`)·모바일(`390×844`) 0px 오버플로 및 리터럴 기호 0건 확인
    - `metacognition-overview/` 중복 카드 제거 및 `3코스 안내 페이지` 링크 정상 동작 확인
  - **독립 상위 사후 검증** (`0ea2c7e0-44f0-4499-ad11-4762cb5ae8b5`, Independent Higher-Tier): **PASS** (요구사항 `Yes`, 회귀/빌드 `Yes`, Scope Lock `Yes`)

---

### 2026-12-25 · 3코스 연계 `프롬프트 한 스푼` 확장 (`3-S1`~`3-S5`)
- **위험도 및 승인**: 중간(Medium) · `[모델 적합성 점검]` 선보고 후 사용자 명시적 승인(`승인`) 확인
- **변경 파일 (신규 5개 + 수정 10개)**:
  - 신규 `pages/sections/prompt-snippets/` 5종 (1차 원전 인용 · `humanize-korean` 윤문 · 정적 한 줄 + 인라인 칩 2종 · `source:` 독립 띠 박스):
    - `semantic-tree.md` (`✍️ 정리 & 표현`, Ausubel 1968 · Musk 2015 AMA)
    - `explanatory-depth-check.md` (`🔍 검토 & 문제 찾기`, Rozenblit & Keil 2002)
    - `confidence-calibration.md` (`🔍 검토 & 문제 찾기`, Lichtenstein, Fischhoff & Phillips 1977/1982)
    - `ai-sycophancy-check.md` (`🔍 검토 & 문제 찾기`, Sharma et al. 2023/ICLR 2024)
    - `metacognitive-loop.md` (`🪞 회고 & 자산화`, Zimmerman 2002 · Schraw & Moshman 1995)
  - 메타데이터·허브 3종: `data/navigation.json` (5건 등록), `data/page-registry.json` (`order` `172`~`176`), `pages/sections/prompt-snippets.md` (목적별 가이드맵 5건 링크 추가)
  - 3코스 양방향 상호 링크 5종: `metacognition-explanatory-depth.md`, `metacognition-semantic-tree.md`, `metacognition-calibration.md`, `metacognition-sycophancy.md`, `metacognition-self-regulation.md`
  - 체크리스트: `agent-logs/thinking-with-ai-expansion-checklist.md` (`3-S1`~`3-S5` 완료 `[x]` 반영)
- **검증 결과**: **PASS**
  - **빌드·감사·테스트**:
    - `python3 scripts/build.py`: Exit code `0` (`Pages: 192`, `Assets: 96`, `Routes: 192`)
    - `python3 scripts/build.py --check`: Exit code `0`
    - `python3 scripts/audit_prompts.py`: Exit code `0` (`Audited 192 markdown pages and 86 image assets`)
    - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 96 tests`, `OK (skipped=3)`)
  - **브라우저 시각/상호작용 검증** (`52ca1fa8-bf5d-4b7a-b337-7abeb41714f4`, `http://127.0.0.1:4175`, 검증 후 서버 종료, 콘솔 오류 `0`건):
    - 신규 5종 데스크톱(`1280×800`)·모바일(`390×844` 스팟 체크) 전원 **PASS** (`0px` 오버플로, 리터럴 `*`·백틱 `0`건, `.prompt-item__source` 카드 외부 독립 렌더링)
    - 1번 정적 한 줄 프롬프트(미리보기 없음) vs 2·3번 인라인 칩 프롬프트(콤보 선택 및 텍스트 적용 시 실시간 미리보기 즉시 갱신, `자유 입력` 프리셋 0건) 확인
    - `/prompt-snippets/` 허브·사이드바 및 3코스 본편 양방향 링크 HTTP `200` 확인
  - **독립 상위 사후 검증** (`de90a3f4-d52c-457a-a990-512e9779c9df`, Independent Higher-Tier): **PASS** (요구사항 `Yes`, 회귀/빌드 `Yes`, Scope Lock `Yes`)

---

### 2026-12-25 · 4코스(시스템 사고) 1차 배치 (`4-0` 허브 + `1부` 01~03강 + 개념도 4종)
- **위험도 및 승인**: 중간(Medium) · `[모델 적합성 점검]` 선보고 후 사용자 명시적 승인(`진행`) 확인
- **변경 파일 (신규 4개 마크다운 + 4개 WebP 개념도 + 수정 6개)**:
  - 신규 `pages/sections/thinking-with-ai/` 4종 (1차 원전 인용 · `humanize-korean` 윤문 · 인라인 칩 프롬프트 · `source:` 독립 띠 박스):
    - `systems-thinking.md` (`시스템 사고 · 얽힌 구조 읽기`, 4코스 허브)
    - `systems-thinking-iceberg.md` (`01. 고친 줄 알았는데 왜 또 터질까요?`, Senge 1990 · Goodman 2002)
    - `systems-thinking-stocks-flows.md` (`02. 쌓이는 것과 흐르는 것`, Meadows 2008)
    - `systems-thinking-feedback-loops.md` (`03. 눈덩이와 온도조절기`, Meadows 2008)
  - 신규 `1200×900` 한국어 개념도 WebP 4종 (각 56~61KB, 잔여 PNG 0건, `og-cover.png` 무결):
    - `assets/images/thinking-with-ai/{systems-thinking,systems-thinking-iceberg,systems-thinking-stocks-flows,systems-thinking-feedback-loops}/concept.webp`
  - 메타데이터·문서·테스트 동기화:
    - `data/navigation.json` (`4코스 · 시스템 사고` 4항목 등록, 허브 무배지, `references` 30건 동기화)
    - `data/page-registry.json` (`order` `177`~`180`, `references` 30건 동기화)
    - `pages/sections/thinking-with-ai.md` (`네 번째 학습 주제` 추가 및 `참고 문헌 30건 보기`)
    - `pages/sections/thinking-with-ai/references.md` (4코스 제작 과정 + `[28]` Meadows 2008, `[29]` Senge 1990, `[30]` Goodman 2002 추가 + 하단 4코스 목차 링크)
    - `tests/test_template_engine.py` (`4코스 · 시스템 사고` 검증 및 `nav_data` 기반 동적 코스 수 단언 반영)
    - `agent-logs/thinking-with-ai-expansion-checklist.md` (`4-0`~`4-3` 완료 `[x]` 반영)
- **검증 결과**: **PASS**
  - **빌드·감사·테스트**:
    - `python3 scripts/build.py`: Exit code `0` (`Pages: 196`, `Assets: 100`, `Routes: 196`)
    - `python3 scripts/build.py --check`: Exit code `0`
    - `python3 scripts/audit_prompts.py`: Exit code `0` (`Audited 196 markdown pages and 90 image assets`)
    - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 96 tests`, `OK (skipped=3)`)
  - **브라우저 시각/상호작용 검증** (`f3c076f7-2499-482f-9426-7e6b1e5a7381`, `http://127.0.0.1:4176`, 검증 후 서버 종료, 콘솔 오류 `0`건):
    - `/thinking-with-ai/` 사이드바 5줄 접힘(`1~4코스` + `부록`), `4코스` 자동 펼침 및 허브 1줄 무배지(`Range.getClientRects().length = 1`) 확인
    - 신규 4개 페이지 모두 `1200×900` WebP 정상 로드, 콤보 칩 실시간 미리보기 반영, `.prompt-item__source` 카드 외부 독립 렌더링, 데스크톱(`1280×800`)·모바일(`390×844`) `0px` 오버플로 확인
  - **독립 상위 사후 검증** (`525ebdb8-9d1f-4551-a4fe-a2ce0068066c`, Independent Higher-Tier): **PASS** (요구사항 `Yes`, 회귀/빌드 `Yes`, Scope Lock `Yes`)

---

### 2026-12-25 · 4코스(시스템 사고) 2차 배치 (`2부` 04~06강 + 개념도 3종)
- **위험도 및 승인**: 중간(Medium) · `[모델 적합성 점검]` 선보고 후 사용자 명시적 승인(`진행`) 확인
- **변경 파일 (신규 3개 마크다운 + 3개 WebP 개념도 + 수정 7개)**:
  - 신규 `pages/sections/thinking-with-ai/` 3종 (1차 원전 인용 · `humanize-korean` 윤문 · 인라인 칩 프롬프트 · `source:` 독립 띠 박스):
    - `systems-thinking-delays.md` (`04. 오늘 한 일이 왜 석 달 뒤에 나타날까요?`, Meadows 2008 Ch.2)
    - `systems-thinking-archetypes.md` (`05. 임시방편이 병을 키우는 구조`, Senge 1990 Ch.6 · Meadows 2008 Ch.5)
    - `systems-thinking-traps.md` (`06. 모두에게 합리적인데 다 같이 망하는 이유`, Hardin 1968 · Meadows 2008 Ch.5)
  - 신규 `1200×900` 한국어 개념도 WebP 3종 (각 63~71KB, 잔여 PNG 0건):
    - `assets/images/thinking-with-ai/{systems-thinking-delays,systems-thinking-archetypes,systems-thinking-traps}/concept.webp`
  - 메타데이터·문서 동기화:
    - `pages/sections/thinking-with-ai/systems-thinking.md` (2부 04~06강 링크 활성)
    - `pages/sections/thinking-with-ai/systems-thinking-feedback-loops.md` (하단 `04강` 다음 링크 추가)
    - `data/navigation.json`, `data/page-registry.json` (`2부 · 시스템이 우리를 속이는 이유` 3강 등록 `order` `181`~`183` 및 `references` 31건 동기화)
    - `pages/sections/thinking-with-ai.md`, `pages/sections/thinking-with-ai/references.md` (2부 제작 과정 반영 및 `[31]` Garrett Hardin 1968 추가, `31건` 반영)
    - `agent-logs/thinking-with-ai-expansion-checklist.md` (`4-4`~`4-6` 완료 `[x]` 반영)
- **검증 결과**: **PASS**
  - **빌드·감사·테스트**:
    - `python3 scripts/build.py`: Exit code `0` (`Pages: 199`, `Assets: 103`, `Routes: 199`)
    - `python3 scripts/build.py --check`: Exit code `0`
    - `python3 scripts/audit_prompts.py`: Exit code `0` (`Audited 199 markdown pages and 93 image assets`)
    - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 96 tests`, `OK (skipped=3)`)
  - **브라우저 시각/상호작용 검증** (`f3c076f7-2499-482f-9426-7e6b1e5a7381`, `http://127.0.0.1:4177`, 검증 후 서버 종료, 콘솔 오류 `0`건):
    - `4코스` + `2부` 자동 펼침, 3종 `1200×900` WebP 정상 로드, 콤보 칩 실시간 미리보기 반영, 외부 링크(`second-order-effect`, `follow-incentives`) HTTP 200, `.prompt-item__source` 카드 외부 독립 렌더링, 데스크톱(`1280×800`)·모바일(`390×844`) `0px` 오버플로 확인
  - **독립 상위 사후 검증** (`d1bbb3eb-7a14-4153-a44d-9acffe2013dd`, Independent Higher-Tier): **PASS** (요구사항 `Yes`, 회귀/빌드 `Yes`, Scope Lock `Yes`)
- **[차기 참고 메모] (비차단)**: Batch 3(3부 완결) 시점에 `references.md` 48행의 4코스 개념도 설명에 2·3부 대표 개념도 예시도 함께 통합 정리 권장.

---

### 2026-12-25 · 최종 배치: 4코스(시스템 사고) 3부 완결 (`07~09강` + 개념도 3종) 및 연계 `프롬프트 한 스푼` 4종 (`4-S1`~`4-S4`)
- **위험도 및 승인**: 중간(Medium) · `[모델 적합성 점검]` 선보고 후 사용자 명시적 승인(`진행`) 확인
- **변경 파일 (신규 7개 마크다운 + 3개 WebP 개념도 + 수정 11개)**:
  - 4코스 3부 신규 3종 (`pages/sections/thinking-with-ai/`):
    - `systems-thinking-leverage.md` (`07. 숫자만 고쳐서는 바뀌지 않습니다`, Meadows 1999 · 2008)
    - `systems-thinking-unintended.md` (`08. 2차·3차 파급효과와 정책 저항`, Meadows 2008)
    - `systems-thinking-map.md` (`09. 내 문제의 시스템 지도 한 장 그리기`, 1~8강 종합 워크시트 & AI 진단)
  - 신규 `1200×900` 한국어 개념도 WebP 3종 (53~64KB, 잔여 PNG 0건):
    - `assets/images/thinking-with-ai/{systems-thinking-leverage,systems-thinking-unintended,systems-thinking-map}/concept.webp`
  - 4코스 연계 `프롬프트 한 스푼` 신규 4종 (`pages/sections/prompt-snippets/`):
    - `iceberg-model.md` (`🔍 검토 & 문제 찾기`, 01강 양방향 연결)
    - `feedback-loops.md` (`🧭 아이디어 & 판단`, 03강 양방향 연결)
    - `fixes-that-fail.md` (`🔍 검토 & 문제 찾기`, 05강 양방향 연결)
    - `leverage-points.md` (`🧭 아이디어 & 판단`, 07강 양방향 연결)
  - 메타데이터·허브·양방향 링크·참고문헌 완결 동기화:
    - `pages/sections/thinking-with-ai/systems-thinking.md` (3부 07~09강 활성, `(예정)` 0건, 4코스 9강 완결)
    - `systems-thinking-traps.md` (`07강` 다음 링크), `systems-thinking-iceberg.md` / `systems-thinking-feedback-loops.md` / `systems-thinking-archetypes.md` (각 `4-S1`~`4-S3` 상호 링크)
    - `pages/sections/prompt-snippets.md` (가이드맵 4건 추가), `pages/sections/thinking-with-ai.md` (`참고 문헌 32건 보기`)
    - `pages/sections/thinking-with-ai/references.md` (4코스 1~3부 제작 과정·개념도 요약 통합 + `[32]` Donella H. Meadows 1999 추가, `32건`)
    - `data/navigation.json`, `data/page-registry.json` (`order` `184`~`190`, `references` `32건`)
    - `agent-logs/thinking-with-ai-expansion-checklist.md` (`4-7`~`4-10`, `4-S1`~`4-S4` 전 항목 완료 `[x]` 마감)
- **검증 결과**: **PASS**
  - **빌드·감사·테스트**:
    - `python3 scripts/build.py`: Exit code `0` (`Pages: 206`, `Assets: 106`, `Routes: 206`)
    - `python3 scripts/build.py --check`: Exit code `0`
    - `python3 scripts/audit_prompts.py`: Exit code `0` (`Audited 206 markdown pages and 96 image assets`)
    - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 96 tests`, `OK (skipped=3)`)
  - **브라우저 시각/상호작용 검증** (`f3c076f7-2499-482f-9426-7e6b1e5a7381`, `http://127.0.0.1:4178`, 검증 후 서버 종료, 콘솔 오류 `0`건):
    - 4코스 9/9강 활성, `3부` 아코디언 자동 펼침, 최종 3종 `1200×900` WebP 정상 로드, `09강` 워크시트 및 1~4코스 요약표 확인
    - 연계 스니펫 4종 정적 한 줄(미리보기 없음) vs 칩 프롬프트(실시간 미리보기) 분리, 콤보 칩 실시간 갱신, 양방향 링크 HTTP 200, `.prompt-item__source` 카드 외부 독립 렌더링, 데스크톱(`1280×800`)·모바일(`390×844`) `0px` 오버플로 확인
  - **독립 상위 사후 검증** (`e2947880-0269-4e12-a725-ed8abdcb2776`, Independent Higher-Tier): **PASS** (요구사항 `Yes`, 회귀/빌드 `Yes`, Scope Lock `Yes`)
- **Git 커밋 및 푸시**: `1907ef4` (`origin/main`, 62개 파일 반영, `.env*` 및 민감 정보 스캔 0건)

---

### 2026-12-25 · ‘자기 대상화(Self-objectification)’ 보강 및 모바일 `.site-navigation` `9px` 오버플로 보완
- **위험도 및 승인**: 높음(High — 공통 CSS `assets/css/site.css` 1줄 수정 포함) · `[모델 적합성 점검]` 선보고 후 사용자 명시적 승인 및 커밋·푸시 지시 확인
- **변경 파일 (6개 코드/콘텐츠/데이터 + 1개 로그)**:
  - `assets/css/site.css`: `.site-navigation`에 `min-width: 0;` 1줄 추가 (모바일 CSS Grid `1fr` 트랙에서 긴 `nowrap` 메뉴 항목이 유발하던 `9px` 가로 오버플로 해소)
  - `pages/sections/thinking-with-ai/metacognition.md`: `# 혹시 ‘자기 객관화’와 같은 말인가요?` 카드 하단에 `Self-objectification`(Fredrickson & Roberts 1997) vs `자기 거리 두기(Self-distancing, Kross et al. 2005)` · `자기 인식(Self-awareness)` · `메타인지 점검·조절` 구분 보강
  - `pages/sections/thinking-with-ai/references.md`, `thinking-with-ai.md`, `data/navigation.json`, `data/page-registry.json`: `[33]` Fredrickson & Roberts (1997), `[34]` Kross, Ayduk & Mischel (2005) 추가 및 `34건` 동기화
- **검증 결과**: **PASS**
  - **빌드·감사·테스트**: `python3 scripts/build.py` (Exit `0`, `Pages: 206`, `Assets: 106`, `Routes: 206`), `build.py --check` (Exit `0`), `audit_prompts.py` (Exit `0`), `unittest` (`Ran 96 tests`, `OK (skipped=3)`, Exit `0`)
  - **브라우저 검증** (`f3c076f7-2499-482f-9426-7e6b1e5a7381`, `http://127.0.0.1:4179`, 검증 후 서버 종료, 콘솔 오류 `0`건):
    - 모바일 `390×844` & `320×568` `/prompt-snippets/` 드로어 열림 `docOverflowX = 0` (`9px → 0px` 완전 해소, 말줄임표 정상), 데스크톱 `1280×800` 사이드바 `290px` 무회귀 확인
    - `metacognition/` 보강 문단 및 `references/` `[33]`·`[34]` (`34건`) 정상 렌더링 확인
  - **독립 상위 사후 검증** (`2b73a943-3dd8-49c8-aa5d-9e231bdfe9d4`, Independent Higher-Tier): **PASS** (요구사항 `Yes`, 회귀/빌드 `Yes`, Scope Lock `Yes`)
- **Git 커밋 및 푸시**: `118e713` (`origin/main`, 7개 파일 반영, `.env*` 및 민감 정보 스캔 0건)
- **후속 문장·헤딩 정돈 (미커밋)**: 사용자 승인 후 `pages/sections/thinking-with-ai/metacognition.md` 소제목 `###`→`##` 정돈 및 마무리 문장을 `메타인지 방식` 표현으로 다듬고 빌드·감사·테스트 통과 확인.


---

### 2026-12-25 · 메타인지 ‘실전 · 4주 훈련’ 페이지 및 연계 프롬프트 한 스푼 2종 추가 (방안 B)
- **위험도 및 승인**: 중간(Medium) · 수정 범위, 개념도 제작, 검증 계획 사전 보고 후 사용자 명시적 승인("1. 권장사항으로 굳이 넘버링 필요없음 / 2. 개념 사진은 당연히 있어야 함 / 3. 작업하시오") 확인 후 실행
- **신규 파일 (4개)**:
  - `pages/sections/thinking-with-ai/metacognition-training.md` (`실전 · 4주 메타인지 훈련`, `static-prompt`, 6가지 습관·4주 누적 훈련표·AI 주간 코치 프롬프트·연구 한계 명시)
  - `assets/images/thinking-with-ai/metacognition-training/concept.webp` (`1200×900`, 42.5KB, 4주 메타인지 훈련 계단 개념도, 신규 파일만 개별 WebP 변환하여 기존 이미지 무변경)
  - `pages/sections/prompt-snippets/effective-feedback.md` (`피드백 제대로 요청하기: 칭찬 대신 고칠 지점 받기`, `🔍 검토 & 문제 찾기`)
  - `pages/sections/prompt-snippets/prediction-gap-review.md` (`예측-결과 차이 회고: 3줄로 다음 행동 정하기`, `🪞 회고 & 자산화`)
- **수정 파일 (7개)**:
  - `data/navigation.json`, `data/page-registry.json` (`order` 191~193 등록, 3코스 `실전 훈련` 그룹을 `3부 · 점검 루틴 만들기` 바로 아래 배치, 참고 문헌 `34건 → 44건` 동기화)
  - `pages/sections/thinking-with-ai/metacognition.md` (한눈에 보는 표 및 3부 아래 `# 실전 훈련` 섹션 추가, 도입부 `3부 9강과 실전 4주 훈련` 반영)
  - `pages/sections/thinking-with-ai/metacognition-routine.md` (하단 `다음 · 실전 · 4주 메타인지 훈련` 링크 연결)
  - `pages/sections/thinking-with-ai/references.md`, `pages/sections/thinking-with-ai.md` (`[35]`~`[44]` 신규 1차 문헌 10건 추가 및 `44건` 동기화)
  - `pages/sections/prompt-snippets.md` (`🔍 검토 & 문제 찾기`, `🪞 회고 & 자산화` 가이드맵에 신규 스니펫 2종 링크 추가)
- **검증 결과**: **PASS**
  - **독립 콘텐츠 리뷰** (`86adf9d6-85d0-4102-ac68-32860577a1ac`): 1차 FAIL(저자명 `Benjamin → Benedikt Wisniewski` 3곳, Theobald 2021 `g=0.38` 전체 평균 vs `g=0.37` 학업 성과 구분 지적 + 권고 3건) → 5개 파일 수정 반영 → 2차 재검증 **PASS**
  - **브라우저 시각/상호작용 검증** (`be816245-b4ac-4330-ac95-2a11c2b94248`, `http://localhost:8771`, 검증 후 로컬 서버 종료):
    - 6개 URL(`metacognition-training/`, `metacognition/`, `effective-feedback/`, `prediction-gap-review/`, `metacognition-routine/`, `prompt-snippets/`) 데스크톱(`1280×800`)·모바일(`390×844`) 전 항목 PASS
    - 개념도 `1200×900` 정상 로드, 본문·표 가로 오버플로 `0px`, 콤보박스 칩 실시간 미리보기 갱신 확인, `.prompt-item__source` 독립 라운딩 띠 박스 확인, 데스크톱·모바일 사이드바 `실전 훈련` 그룹 및 한 스푼 2종 배치 확인
  - **최종 재빌드·감사·테스트**:
    - `python3 scripts/build.py`: Exit code `0` (`Pages: 209`, `Assets: 107`, `Routes: 209`)
    - `python3 scripts/audit_prompts.py --strict`: Exit code `0` (`Audited 209 markdown pages and 97 image assets`)
    - `python3 -m unittest discover -s tests` (`--check` 포함): Exit code `0` (`Ran 96 tests`, `OK (skipped=3)`)
- **Git 상태**: 미커밋 (명시적 커밋·푸시 지시 대기)


---

### 2026-12-25 · 메타인지 ‘4부 · 메타인지 실전 훈련’ 3편(10~12강) 분할 및 개념도 2종 추가
- **위험도 및 승인**: 중간(Medium) · 152줄 단일 페이지를 01~09강 호흡에 맞춰 3편(`10~12강`, 각 78~83줄)으로 분할하는 수정 범위, 제목 표기(`10~12` 권장안), 검증 계획 사전 보고 후 사용자 명시적 승인("승인") 확인 후 실행
- **신규 파일 (4개)**:
  - `pages/sections/thinking-with-ai/metacognition-practice-reflect.md` (`10. 예측하고 글로 돌아보기`, 83줄)
  - `pages/sections/thinking-with-ai/metacognition-practice-feedback.md` (`11. 구체적 피드백과 중간 점검`, 81줄)
  - `assets/images/thinking-with-ai/metacognition-practice-reflect/concept.webp` (`1200×900`, 61.4KB, 예측·전략 질문·3줄 회고 순환 개념도)
  - `assets/images/thinking-with-ai/metacognition-practice-feedback/concept.webp` (`1200×900`, 56.3KB, 피드백 4수준·목표 기록·주의 되돌리기 개념도)
- **수정 파일 (8개)**:
  - `pages/sections/thinking-with-ai/metacognition-training.md` (`12. 4주 메타인지 훈련표와 AI 코치`, 152줄 → 78줄 정돈, 기존 4주 계단 개념도 재사용)
  - `data/navigation.json`, `data/page-registry.json` (`4부 · 메타인지 실전 훈련` 그룹에 10~12강 등록 및 `order` 191~195 순차 정렬)
  - `pages/sections/thinking-with-ai/metacognition.md` (`# 한눈에 보는 4부 12강` 요약표 및 `# 4부 · 메타인지 실전 훈련` 3편 링크 반영)
  - `pages/sections/thinking-with-ai/metacognition-routine.md` (`다음 · 10. 예측하고 글로 돌아보기` 연결 및 중간 강의 기준 하단 링크 정리)
  - `pages/sections/thinking-with-ai/references.md` (3코스 제작 과정 `4부 12강` 및 `4부 · 실전 훈련` 소제목 동기화, 문헌 44건 유지)
  - `pages/sections/prompt-snippets/effective-feedback.md`, `prediction-gap-review.md` (각 11강·10강 및 12강 4주 훈련표로 연계 링크 정밀 연결)
- **검증 결과**: **PASS**
  - **독립 리뷰** (`de6df24b-49f5-42fa-8ce1-0a095c30f284`): **PASS** (차단 결함 0건; 비차단 제안 3건인 12강 문구 다듬기, 09강 하단 링크 정리, `page-registry.json` `order` 순차 정렬까지 추가 반영)
  - **브라우저 시각/상호작용 검증** (`be816245-b4ac-4330-ac95-2a11c2b94248`, `http://localhost:8772`, 검증 후 서버 종료):
    - 5개 URL(`metacognition/`, `metacognition-practice-reflect/`, `metacognition-practice-feedback/`, `metacognition-training/`, `metacognition-routine/`) 데스크톱(`1280×800`)·모바일(`390×844`) 전 항목 PASS
    - 개념도 3종 `1200×900` 정상 로드, 본문·표 가로 오버플로 `0px`, 10~12강 콤보박스 칩 실시간 미리보기 갱신 확인, `.prompt-item__source` 독립 띠 박스, 데스크톱·모바일 사이드바 `4부 · 메타인지 실전 훈련`(10~12강) 및 순차 이전·다음 링크 확인
  - **최종 재빌드·감사·테스트**:
    - `python3 scripts/build.py`: Exit code `0` (`Pages: 211`, `Assets: 109`, `Routes: 211`)
    - `python3 scripts/audit_prompts.py --strict`: Exit code `0` (`Audited 211 markdown pages and 99 image assets`)
    - `python3 -m unittest discover -s tests` (`--check` 포함): Exit code `0` (`Ran 96 tests`, `OK (skipped=3)`)
- **Git 상태**: 미커밋 (명시적 커밋·푸시 지시 대기)

- **Git 커밋 및 푸시**: `6ec31ca` (`origin/main`, 16개 파일 반영, `.env*` 및 민감 정보 스캔 0건)
- **후속 보강 (미커밋)**: 사용자 승인("진행") 후 `pages/sections/thinking-with-ai/metacognition-training.md`에 `# 여섯 가지 습관 한눈에 보기` 요약 표(`10강`·`11강` 연결 열 포함)를 추가하고 `build.py`(Exit `0`, 211p), `audit_prompts.py --strict`(Exit `0`), `unittest`(`Ran 96 tests`, `OK (skipped=3)`) 통과 확인.


---

### 2026-12-25 · 「AI와 함께 생각하기」 5코스(빠른 생각, 느린 생각 · 3부 10강) + 개념도 11종 + 연계 프롬프트 한 스푼 4종 추가
- **요청 배경**: X 게시물(`@RayFromZero`, 대니얼 카너먼 《Thinking, Fast and Slow》 14개 핵심 정리) 검토 후 2차 이미지·영문 전재를 배제하고 카너먼·트버스키 등 1차 문헌 기반으로 「AI와 함께 생각하기」 5번째 정규 코스(3부 10강 + 한국어 개념도 11종)와 연계 「프롬프트 한 스푼」 4종을 일괄 구축.
- **위험도 및 승인**: 중간(Medium) · 사용자 명시적 일괄 진행 지시("안 1(정규 코스 9~10강 + 프롬프트 한 스푼 연계) < 이걸로 승인이나 허락없이 일괄 진행하시오") 확인 후 실행.
- **신규 파일 (26개 = 마크다운 15개 + WebP 개념도 11개)**:
  - 5코스 허브 + 3부 10강 (`pages/sections/thinking-with-ai/`):
    - `thinking-fast-slow.md` (5코스 허브 · `빠른 생각, 느린 생각 · 판단의 두 얼굴`)
    - 1부 (`빠른 생각의 작동 원리`): `thinking-fast-slow-two-systems.md` (01강), `thinking-fast-slow-wysiati.md` (02강), `thinking-fast-slow-substitution.md` (03강)
    - 2부 (`숫자·확률·계획의 착시`): `thinking-fast-slow-anchoring.md` (04강), `thinking-fast-slow-availability-baserate.md` (05강), `thinking-fast-slow-regression-hindsight.md` (06강), `thinking-fast-slow-planning-fallacy.md` (07강)
    - 3부 (`선택과 기억을 흔드는 틀`): `thinking-fast-slow-loss-aversion.md` (08강), `thinking-fast-slow-framing.md` (09강), `thinking-fast-slow-memory-focus.md` (10강)
  - 한국어 개념도 11종 (`assets/images/thinking-with-ai/thinking-fast-slow*/concept.webp`, 모두 `1200×900` WebP, 52~70KB, 잔여 PNG 0건, 기존 `og-cover.png` 무변경)
  - 연계 「프롬프트 한 스푼」 4종 (`pages/sections/prompt-snippets/`):
    - `question-substitution.md` (`🧭 아이디어 & 판단`, 03강 양방향 연계)
    - `anchoring-reset.md` (`🧭 아이디어 & 판단`, 04강 양방향 연계)
    - `outside-view-baserate.md` (`🔍 검토 & 문제 찾기`, 05강·07강 양방향 연계)
    - `framing-flip.md` (`🧭 아이디어 & 판단`, 09강 양방향 연계)
- **수정 파일 (6개)**:
  - `data/navigation.json`, `data/page-registry.json` (`5코스 · 빠른 생각, 느린 생각` 11건 + 연계 한 스푼 4건 등록 `order` `196`~`210`, 참고 문헌 `44건 → 60건` 동기화)
  - `pages/sections/thinking-with-ai.md` (`다섯 번째 학습 주제` 추가, 연계 질문 1줄 보강, `참고 문헌 60건 보기`)
  - `pages/sections/thinking-with-ai/references.md` (5코스 제작 과정 + 1차 문헌 `[45]`~`[60]` 16건 추가 + 하단 5코스 목차 링크)
  - `pages/sections/prompt-snippets.md` (`🔍 검토 & 문제 찾기`·`🧭 아이디어 & 판단` 가이드맵에 신규 4종 링크 추가)
  - `tests/test_template_engine.py` (`5코스 · 빠른 생각, 느린 생각` 사이드바 렌더링 단언 추가)
- **검증 결과**: **PASS (Independent Higher-Tier PASS)**
  - **빌드·감사·테스트**:
    - `python3 scripts/build.py`: Exit code `0` (`Pages: 226`, `Assets: 120`, `Routes: 226`)
    - `python3 scripts/build.py --check`: Exit code `0`
    - `python3 scripts/audit_prompts.py --strict`: Exit code `0` (`Audited 226 markdown pages and 110 image assets`)
    - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 96 tests`, `OK (skipped=3)`)
  - **브라우저 시각/상호작용 검증** (`f6efcfd5-2736-4c12-bbd9-5f134b374aa3`, `http://127.0.0.1:8775`, 검증 후 로컬 서버 종료, 콘솔 오류 `0`건):
    - 데스크톱(`1280×800`, 11개 URL) 및 모바일(`390×844`, 4개 URL) 모두 가로 오버플로 `0px`, 개념도 `1200×900` 정상 로드, 5코스 허브 1줄 무배지 및 사이드바 5코스 자동 펼침 확인
    - 연계 스니펫 4종 정적 1줄(미리보기 없음) vs 인라인 칩 프롬프트(실시간 미리보기 갱신, `자유 입력` 프리셋 0건), `.prompt-item__source` 카드 외부 독립 띠 박스 확인
  - **독립 상위 사후 검증** (`a611e833-3f01-4570-8653-580bf1fd016a`, Independent Higher-Tier):
    - 1차 FAIL(`06강` 본문 리터럴 백틱 `` `0.01` `` 및 `[55]` 닉슨 방문 실험 원전 `Fischhoff & Beyth (1975)` 매핑 정정) → 2건 수술적 수정 및 개념도·`dist/` 재빌드 → 2차 재검증 **PASS** (요구사항 `Yes`, 회귀/빌드 `Yes`, Scope Lock `Yes`, 차단 결함 0건)
- **Git 상태**: 미커밋 (명시적 커밋·푸시 지시 대기)


---

### 2026-12-25 · `metacognition-training.md` 여섯 가지 습관 표 연결 열에 강의 타이틀 병기
- **요청 및 승인**: `pages/sections/thinking-with-ai/metacognition-training.md`의 `# 여섯 가지 습관 한눈에 보기` 표 `연결` 열에 강의 타이틀까지 함께 링크 반영 요청 → 추천안(안 A: 열 제목 `연결 강의` + `[10강 · 예측하고 글로 돌아보기]` / `[11강 · 구체적 피드백과 중간 점검]`) 보고 후 사용자 승인("추천 안으로 진행") 확인.
- **변경 파일**: `pages/sections/thinking-with-ai/metacognition-training.md` (`+7 -7`, 표 헤더 1줄 + 6개 행 링크 텍스트 수정)
- **검증 결과**: **PASS (단일 세션 보상 검증 + 브라우저 데스크톱·모바일 교차 검증)**
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 226`, `Assets: 120`, `Routes: 226`)
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0` (`Audited 226 markdown pages and 110 image assets`)
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 96 tests`, `OK (skipped=3)`)
  - 브라우저 검증 (`f6efcfd5-2736-4c12-bbd9-5f134b374aa3`, `http://127.0.0.1:8776`, 검증 후 서버 종료): 데스크톱(`1280×800`)·모바일(`390×844`) 모두 콘솔 오류 `0`건, 가로 오버플로 `0px`, 두 연결 강의 URL HTTP `200` 확인. (참고: 4열 균등 고정폭 표 특성상 데스크톱 `196px` 열에서 10강 링크 2줄째 `기` 1글자 줄바꿈, 모바일 `81px` 열에서 3~4줄 줄바꿈 발생 — 잘림·오버플로 없음)
- **Git 상태**: 미커밋 (명시적 커밋·푸시 지시 대기)


---

### 2026-12-25 · 4코스·5코스 전체 18편 설명 보강 및 서사 호흡 윤문 (안 1)
- **요청 및 승인**: 5코스 허브 도입부(`대니얼 카너먼은 왜 ‘빠른 생각’을 파고들었을까요?`) 보강 및 최근 작성한 4·5코스 전체 점검 후, 안 1(5코스 11편 전체 + 4코스 7편) 일괄 윤문 승인("1안으로 가고 향후에도 뭔가 내용을 설명할때는 쉬운 설명 매끄러운 문장 연결, 학자 혹은 이론은 이렇다고 한다 예를 들어 이런식의 전개가 좋아") 확인 후 실행.
- **변경 파일 (`18 files changed, +108 -76`, frontmatter 및 프롬프트 블록 무변경)**:
  - **5코스 11편 전체 (`pages/sections/thinking-with-ai/thinking-fast-slow*.md`)**:
    - `thinking-fast-slow.md` (허브): 합리적 인간 가정 → 카너먼·트버스키 노벨상 배경 → 시스템 1·2 일상 비유 → 게으른 시스템 2 → AI 대화 연결까지 6문단 서사형 도입부로 전면 보강
    - `01~04강`, `07~09강`: “학자·이론 설명 → 예를 들어 …” 흐름과 일상·금액 예시 보강 (04강 중고차 앵커링, 07강 내부 관점 보고서 변수, 08강 50만 원 vs 100만 원 전망 이론 대비, 09강 600명 전염병 문제·생활 사례)
    - `05강`, `06강`, `10강`: `---` 구분선으로 2개 핵심 주제를 독립 카드로 분리해 숨통을 틔우고 공통 주제 다리 문장 보강
  - **4코스 7편 (`pages/sections/thinking-with-ai/systems-thinking*.md`)**:
    - `systems-thinking.md` (허브): 교차로 신호등·몸 컨디션 비유 + 메도스·센게 배경 보강, 비교표에 5코스 열 추가
    - `01강(iceberg)`, `04강(delays)`, `05강(archetypes)`, `07강(leverage)`, `08강(unintended)`: 불릿 끊김을 자연스러운 산문 연결로 풀고, 응급처치→부담 전가 흐름·네덜란드 계량기 일화·정책 저항 보완 사례 보강
    - `09강(map)`: 하단 코스 요약표에 5코스 행 추가
- **검증 결과**: **PASS (Independent Higher-Tier PASS + 브라우저 데스크톱·모바일 교차 검증)**
  - `python3 scripts/build.py` / `--check`: Exit code `0` (`Pages: 226`, `Assets: 120`, `Routes: 226`)
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0` (`Audited 226 markdown pages and 110 image assets`)
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 96 tests`, `OK (skipped=3)`)
  - **독립 상위 사후 검증** (`09a24857-adcc-4bd9-9958-1dc8e25550e7`, Independent Higher-Tier): **PASS** (요구사항 `Yes`, 회귀/빌드 `Yes`, Scope Lock `Yes`, raw `**`/백틱 0건, frontmatter·프롬프트 블록 무변경)
  - **브라우저 검증** (`f6efcfd5-2736-4c12-bbd9-5f134b374aa3`, `http://127.0.0.1:8777`, 검증 후 서버 종료): 6개 핵심 URL 데스크톱(`1280×800`)·모바일(`390×844`) 모두 콘솔 오류 `0`건, 가로 오버플로 `0px`, 5코스 `05·06·10강` 5개 카드 분리 및 `.prompt-item__source` 외부 독립 렌더링 확인, `systems-thinking-map/` 5코스 링크 HTTP `200` 확인
- **[차기 참고 메모] (비차단)**: `systems-thinking.md`·`thinking-fast-slow.md`의 6열(5개 코스 가로 배치) 비교표는 모바일 `390px`에서 오버플로는 없으나 열당 `54px`로 좁게 줄바꿈됨. 추후 코스를 행(row)으로 두고 `코스 | 핵심 목표 | 출발 질문 | 잘 맞는 상황` 4열 구조로 전치하면 모바일 가독성이 더 좋아짐.
- **Git 상태**: 미커밋 (명시적 커밋·푸시 지시 대기)


---

### 2026-12-25 · `Pretendard Variable` 웹폰트 도입(Windows·Mac 통일), 프롬프트 한글 폴백 및 본문 볼드체 특별 스타일(스타일 A) 적용
- **선행 커밋**: 직전 4·5코스 18편 윤문 작업 커밋 완료 (`216718c`, 미푸시).
- **위험도 및 승인**: 높음(High — 공통 템플릿 `head.html`, 공통 CSS `site.css`, 외부 URL 허용 규칙 `template_validation.py`·`build_pipeline.py`) · `[모델 적합성 점검]` 및 수정 계획 선보고 후 사용자 명시적 승인("1-방법1-스타일A로 진행하자" + "1안이고 윈도우 버전에서도 동일하게 나왔으면 해") 확인 후 실행.
- **변경 파일 (`5 files changed, +56 -7`)**:
  - `templates/partials/head.html`: `Noto Sans KR` 제거(`JetBrains Mono` 유지), `cdn.jsdelivr.net` `preconnect` 및 `Pretendard Variable` Dynamic Subset (`@v1.3.9`) 추가 (기존 외부 폰트 링크 속성 순서 통일)
  - `assets/css/site.css`:
    - Light/Dark 모드 `--site-strong-highlight` 토큰 추가 (`rgba(37, 99, 235, 0.14)` / `rgba(96, 165, 250, 0.24)`)
    - `body` `font-family` 최상단에 `"Pretendard Variable"` 및 Windows 폴백 `"Malgun Gothic"` 반영
    - `.page-body p, .page-body li`에 `line-height: 1.72`, `letter-spacing: -0.01em` 적용
    - `.page-body p strong, .page-body li strong`에 은은한 블루 형광펜 밑줄 스타일(스타일 A, `box-decoration-break: clone`) 적용 및 `a`, `.prompt-item`, `.prompt-item__source`, `table` 내부 제외 리셋 규칙 추가
    - 프롬프트·코드 블록 3곳(`.prompt-item__content code`, `.prompt-item__preview-code`, `.practice-step-card pre code`)에 `"JetBrains Mono", "Pretendard Variable", Pretendard, ...` 적용하여 Windows 굴림체 폴백 제거
  - `core/template_validation.py`, `core/build_pipeline.py`: 공통 `ALLOWED_TEMPLATE_EXTERNAL_URL_RE`로 Google Fonts + `cdn.jsdelivr.net` preconnect 및 `orioncactus/pretendard` CSS 경로만 정밀 허용(임의 외부 URL 차단 유지)
  - `tests/test_template_engine.py`: Pretendard 공식 CDN 허용 및 임의 jsDelivr 스크립트 차단 단위 테스트 1건 추가
- **검증 결과**: **PASS (Independent Higher-Tier PASS + 라이트/다크 모드 브라우저 전 섹션 교차 검증)**
  - `python3 scripts/build.py` / `--check`: Exit code `0` (`Pages: 226`, `Assets: 120`, `Routes: 226`)
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0` (`Audited 226 markdown pages and 110 image assets`)
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 97 tests`, `OK (skipped=3)`)
  - **독립 상위 사후 검증** (`f1f1d93e-2c93-404d-acc2-cde0221fb348`, Independent Higher-Tier): **PASS** (요구사항 `Yes`, 회귀/빌드 `Yes`, Scope Lock `Yes`, `dist/` 전체 `227/227` HTML에 Pretendard 반영 및 `Noto Sans KR` 0건, `site.css` 해시 일치 확인)
  - **브라우저 교차 검증** (`f6efcfd5-2736-4c12-bbd9-5f134b374aa3`, `http://127.0.0.1:8780`, 라이트·다크 모드, 데스크톱 `1280×800` & 모바일 `390×844`):
    - `Pretendard Variable` (`20/92` dynamic subset faces `loaded`) 및 `JetBrains Mono` 정상 로드, `.page-body p` `lineHeight` `1.72`, 프롬프트 코드 블록 `"JetBrains Mono", "Pretendard Variable"` 적용 확인
    - 라이트·다크 모드 모두 본문 볼드체 형광펜 밑줄 정상 렌더링 및 `table`·`.prompt-item`·`.prompt-item__source`·`a` 내부 하이라이트 누출 `0`건 확인
    - 전 섹션 대표 5개 페이지(`/`, `/thinking-with-ai/thinking-fast-slow/`, `/prompt-snippets/anchoring-reset/`, `/ready-to-use/`, `/image-ai/typography/`) 가로 오버플로 `0px`, 콘솔 오류 `0`건, 실시간 콤보 칩 정상 동작 확인
- **[차기 참고 메모] (비차단)**:
  - 브라우저 캐시 재사용 시 `assets/css/site.css` 맨 앞 `@charset "UTF-8";` 미선언(기존 상태)으로 `content: "✦"`가 간헐적으로 `âœ¦`로 보일 수 있음 (차기 작업 시 `@charset "UTF-8";` 또는 `\2726` 이스케이프 권장).
  - `core/template_validation.py`의 `ALLOWED_TEMPLATE_EXTERNAL_URL_RE` `/dist/web/[^\s'\"<>]+\.css`에 추후 `..` 경로 탐색 불허 조건 보강 가능.
- **로컬 확인 상태**: `http://127.0.0.1:8780/` 미리보기 서버 실행 중, 이번 5개 파일은 사용자 로컬 확인 후 커밋 대기 (미커밋).

- **후속 반영 (프롬프트 란 `IBM Plex Sans KR` 전환 + `✦` 인코딩 깨짐 해결)**:
  - 사용자 요청·승인("1안으로 변경해줘")에 따라 [templates/partials/head.html](templates/partials/head.html)의 `JetBrains Mono`를 `IBM Plex Sans KR` (`wght@400;500;600;700`)로 교체하고, [assets/css/site.css](assets/css/site.css) 1행에 `@charset "UTF-8";` 추가, `content: "✦"` 2곳을 `"\2726"`으로 치환, 프롬프트·코드 블록 3곳 `font-family`를 `"IBM Plex Sans KR"` 중심으로 전환.
  - **최종 재검증 (`PASS`)**:
    - `python3 scripts/build.py` / `--check`: Exit `0` (`Pages: 226`, `Assets: 120`, `site.css` SHA-256 `67f1715b...` 227/227 HTML 일치)
    - `python3 scripts/audit_prompts.py --strict`: Exit `0`
    - `python3 -m unittest discover -s tests`: Exit `0` (`Ran 97 tests`, `OK (skipped=3)`)
    - 독립 상위 사후 검증 (`80bf974e-d3ef-468e-9f67-0c0fd99e6db8`, Independent Higher-Tier): **PASS** (`JetBrains Mono`·`Noto Sans KR` 0건, Scope Lock `Yes`)
    - 브라우저 재검증 (`f6efcfd5-2736-4c12-bbd9-5f134b374aa3`, `http://127.0.0.1:8780`, 캐시 재사용 이동 포함, 라이트·다크 모드, 데스크톱 `1280×800` & 모바일 `390×844`): `Pretendard Variable` + `IBM Plex Sans KR` 정상 로드, `✦` (`U+2726`) 깨짐 `0`건, 가로 오버플로 `0px`, 콘솔 오류 `0`건


---

### 2026-12-25 · 전체 마크다운 표 전수조사 및 확장형·가독성 구조 개편 7곳 (안 1)
- **요청 및 승인**: `/systems-thinking` 코스 비교표 전치 요청 및 전체 226개 페이지 마크다운 표 80개 전수조사 보고 후, 사용자 명시적 승인("1안 전부 수정") 확인하여 실행.
- **변경 파일 (`7 files changed, +49 -39`, frontmatter·프롬프트 블록 무변경)**:
  - **코스 비교표 4곳 가로·세로 전치 (`4열 × 5행` 고정: `코스 | 핵심 목표 | 출발 질문 | 잘 맞는 상황`, 각 페이지 소속 코스 행 강조)**:
    - `pages/sections/thinking-with-ai/mental-models.md` (`2코스 · 멘탈 모델` 강조)
    - `pages/sections/thinking-with-ai/metacognition.md` (`3코스 · 메타인지` 강조)
    - `pages/sections/thinking-with-ai/systems-thinking.md` (`6×3 → 4×5`, `4코스 · 시스템 사고` 강조)
    - `pages/sections/thinking-with-ai/thinking-fast-slow.md` (`6×3 → 4×5`, `5코스 · 빠른 생각, 느린 생각` 강조)
  - **5열 표 2곳 4열화 & 4열→3열 전치 1곳**:
    - `pages/sections/thinking-with-ai/systems-thinking-stocks-flows.md` (`5×3 → 4×4` 전치: `구분 | 업무 과부하 | 번아웃·체력 | 개인 예산`)
    - `pages/sections/thinking-with-ai/metacognition-training.md` (`5×4 → 4×4` 통합: `주차 (하루 시간) | 새로 더하는 습관 | 직장인 예시 | 수험생 예시`)
    - `pages/sections/thinking-with-ai/metacognition-fluency.md` (`4×2 → 3×3` 전치: `구분 | AI 요약 눈으로만 반복 읽기 | 읽고 화면 가린 뒤 1분 적기`)
- **검증 결과**: **PASS (Independent Higher-Tier PASS + 브라우저 데스크톱·모바일 교차 검증)**
  - 전체 표 분포 재확인: `pages/` 전체 80개 표 `2열 24개 · 3열 44개 · 4열 12개` (**5열 이상 표 0건**)
  - `python3 scripts/build.py` / `--check`: Exit code `0` (`Pages: 226`, `Assets: 120`, `Routes: 226`)
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 97 tests`, `OK (skipped=3)`)
  - **독립 상위 사후 검증** (`dc5881b4-9a5b-4f19-979e-b3e69de5be98`, Independent Higher-Tier): **PASS** (요구사항 `Yes`, 회귀/빌드 `Yes`, Scope Lock `Yes`, `dist/` 7개 HTML 표 DOM 일치 확인)
  - **브라우저 검증** (`f6efcfd5-2736-4c12-bbd9-5f134b374aa3`, `http://127.0.0.1:8781`, 검증 후 서버 종료): 7개 페이지 데스크톱(`1280×800`)·모바일(`390×844`) 모두 콘솔 오류 `0`건, 가로 오버플로 `0px`, 코스 비교표 모바일 열 폭 `54px → 81px` (+50%)·높이 `801px → 725px` 개선 및 표 내 `strong` 하이라이트 미번짐(`backgroundImage: none`) 확인
- **Git 상태**: 미커밋 (명시적 커밋·푸시 지시 대기)


---

### 2026-12-25 · 5코스 허브에 ‘AI 빠른 모드 vs 깊은 사고 모드’ 부연 설명 카드 추가
- **요청 및 승인**: 5코스 개요 페이지(`pages/sections/thinking-with-ai/thinking-fast-slow.md`)에 시스템 1·2와 AI 모델(Fast/Flash vs Thinking/Reasoning)의 비교 및 주의점 부연 설명 카드 추가 제안 → 사용자 명시적 승인("반영하고 커밋 푸쉬") 확인 후 실행.
- **변경 파일**: `pages/sections/thinking-with-ai/thinking-fast-slow.md` (`+22 -0`, 첫 카드 직후 독립 카드 추가: 3열×3행 비교표, 일상 활용 예시, `다만, 여기서부터는 다릅니다 (주의할 점)` 2가지)
- **검증 결과**: **PASS (단일 세션 보상 검증 + 브라우저 데스크톱·모바일 교차 검증)**
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 226`, `Assets: 120`, `Routes: 226`)
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 97 tests`, `OK (skipped=3)`)
  - 브라우저 검증 (`f6efcfd5-2736-4c12-bbd9-5f134b374aa3`, `http://127.0.0.1:8782`, 검증 후 서버 종료): 데스크톱(`1280×800`)·모바일(`390×844`) 모두 콘솔 오류 `0`건, 가로 오버플로 `0px`, 3열×3행 표 및 스타일 A 볼드 강조 3곳·`✦` 정상 렌더링, `.prompt-item__source` 카드 외부 독립 렌더링 확인


---

### 2026-12-25 · 프롬프트 한 스푼 (`🧭 아이디어 & 판단`) 미보유 4개 사고법 보강
- **요청 배경 및 승인**: X 게시물(`https://x.com/blockbelle/status/2136155228785283115`, "10 highest forms of intelligence") 분석 결과 기존 보유 6종을 제외한 미보유 4개 사고법만 선별 보강 결정. 사전 보고 후 사용자 명시적 승인 및 `humanize-korean` 윤문 적용 지시 확인하여 실행.
- **위험도**: 중간 (Medium) - 공통 템플릿·CSS·JS·빌드 코드 무변경
- **변경 파일 (신규 4개 + 수정 3개 + 로그 1개)**:
  - 신규 `pages/sections/prompt-snippets/` 4종 (1차 문헌 출처 기재 · `humanize-korean` 도입부 윤문 · 1번 정적 한 줄 + 2·3번 인라인 칩 · `source:` 독립 띠 박스):
    - `janusian-thinking.md` (`야누스적 사고: 상반된 두 생각을 동시에 품기`, Albert Rothenberg 1971·1979)
    - `negative-capability.md` (`부정적 수용력: 성급히 결론 내리지 않고 버티기`, John Keats 1817)
    - `lateral-thinking.md` (`수평적 사고: 정면 대신 옆길로 문제 풀기`, Edward de Bono 1967·1970)
    - `beginners-mind.md` (`초심으로 다시 보기: 익숙한 것을 처음 보듯 살피기`, Shunryu Suzuki 1970)
  - 메타데이터·허브 동기화: `data/navigation.json` (`+28`), `data/page-registry.json` (`+52`, `order` `211`~`214`), `pages/sections/prompt-snippets.md` (`+1/-1`, `🧭 아이디어 & 판단` 가이드맵 링크 추가)
- **검증 결과**: **PASS (Independent Higher-Tier PASS + 브라우저 데스크톱·모바일 교차 검증)**
  - `python3 scripts/build.py` / `--check`: Exit code `0` (`Pages: 230`, `Assets: 120`, `Routes: 230`)
  - `python3 scripts/audit_prompts.py`: Exit code `0` (`Audited 230 markdown pages and 110 image assets`)
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 97 tests`, `OK (skipped=3)`)
  - **브라우저 시각/상호작용 검증** (`55f625da-474b-4217-a67d-66d39bb7c5e2`, `http://127.0.0.1:4179`, 검증 후 서버 종료):
    - 5개 페이지(`/prompt-snippets/` + 신규 4종) 데스크톱(`1280×800`)·모바일(`390×844` 스팟 체크) 모두 앱 콘솔 오류 `0`건, 가로 오버플로 `0px`, 내부 링크 전원 HTTP `200`
    - 1번 정적 프롬프트 미리보기 미노출, 2·3번 콤보/텍스트 칩 실시간 미리보기 반영, 드롭다운 내 `자유 입력`/`직접 입력` 0건, `.prompt-item__source` 카드 외부(`DIV.page-body`) 독립 렌더링, 잔여 리터럴 마크다운 `0`건 확인
  - **독립 상위 사후 검증** (`a3288555-b8df-409f-9c64-6c2bcb78efa0`, Independent Higher-Tier): **PASS** (요구사항 구현 `Yes`, 회귀/빌드 무결성 `Yes`, Scope Lock `Yes`, 도입부 S1 AI 티 패턴 0건)
- **[차기 참고 메모] (비차단)**:
  - `pages/sections/prompt-snippets/beginners-mind.md` 61행 추가 프롬프트 소개 문구의 "5가지 질문"을 실제 본문 항목 수(3가지)에 맞춰 조정 가능.
  - `pages/sections/prompt-snippets/lateral-thinking.md` 40행 대표 프롬프트 소개 문구의 "세 가지 옆길"을 실제 드롭다운 옵션 수(4가지)에 맞춰 조정 가능.
  - 프롬프트 코드블록 내부 `~에 대해` 표현 2건(`negative-capability.md` 47행, `lateral-thinking.md` 68행) 추후 다듬기 참고.
- **Git 상태**: 미커밋 (명시적 커밋·푸시 지시 대기)

- **후속 보강 (2026-12-25 · 사용자 승인 "추가해줘.")**:
  - `pages/sections/prompt-snippets/janusian-thinking.md`: 도입부에 정(正)·반(反)·합(合) 변증법과 야누스적 사고의 출발점 차이(순차적 반박·통합 vs 동시 유지·제3의 길) 3문장 반영 (`humanize-korean` S1 0건)
  - `pages/sections/prompt-snippets/lateral-thinking.md` (40행), `pages/sections/prompt-snippets/beginners-mind.md` (61행): 비차단 참고 메모의 개수 표기 2건(네 가지 옆길, 3단계 질문) 일치 보정
  - 재검증: `python3 scripts/build.py` / `--check` (`Pages: 230`, Exit `0`), `python3 scripts/audit_prompts.py` (Exit `0`), `python3 -m unittest discover -s tests` (`Ran 97 tests`, `OK`), 독립 상위 사후 검증 (`22b76f46-1a67-4b8a-babe-58a5323a26e0`): **PASS** (`dist/` 정적 HTML 3건 일치 확인)
- **추가 문구 정리 (2026-12-25 · 사용자 승인 "진행")**:
  - `pages/sections/prompt-snippets/negative-capability.md` (48행): `아래 고민에 대해` → `아래 고민은`
  - `pages/sections/prompt-snippets/lateral-thinking.md` (70행): `아래 주제에 대해` → `아래 주제를 놓고`
  - 재검증: `python3 scripts/build.py` (`Pages: 230`, Exit `0`), `python3 scripts/audit_prompts.py` (Exit `0`), `python3 -m unittest discover -s tests` (`Ran 97 tests`, `OK (skipped=3)`) — `[차기 참고 메모]` 3건 모두 반영 완료


---

### 2026-12-25 · 5코스 09강 (`thinking-fast-slow-framing.md`) 도입부 보강 및 전체 문장 다듬기
- **요청 및 승인**: 도입부에 “‘아’ 다르고 ‘어’ 다르다” 속담과 프레이밍 효과의 차이 반영 후 전체 페이지 검토 → 추가 개선안 3건(전염병 실험 대책 B 조건 보충, 25행 표 중복 전환 문장화, 생각의 원칙 윤문) 사용자 명시적 승인("개선해줘") 확인하여 반영.
- **변경 파일**: `pages/sections/thinking-with-ai/thinking-fast-slow-framing.md` (`+4/-4`, 11·21·25·65행 수정, `humanize-korean` S1 0건)
- **검증 결과**: **PASS (Independent Higher-Tier PASS)**
  - `python3 scripts/build.py` / `--check`: Exit code `0` (`Pages: 230`, `Assets: 120`, `Routes: 230`)
  - `python3 scripts/audit_prompts.py`: Exit code `0` (`Audited 230 markdown pages and 110 image assets`)
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 97 tests`, `OK (skipped=3)`)
  - **독립 상위 사후 검증** (`e77cc278-0df2-432d-abac-db5bec19640c`, Independent Higher-Tier): **PASS** (요구사항 `Yes`, 회귀/빌드 `Yes`, Scope Lock `Yes`, `dist/` 정적 HTML 4개 문단 및 `.prompt-item__source` 카드 외부 분리 확인)
- **Git 상태**: 미커밋 (명시적 커밋·푸시 지시 대기)


---

### 2026-12-25 · 좌측 사이드바 2단 그룹 아코디언 확장 (`프롬프트 한 스푼`·`프롬프트 패턴 연습`·`이미지 만들기`)
- **위험도 및 승인**: 고위험 (High) · `[모델 적합성 점검]` 및 수정 범위 선보고 후 사용자 명시적 승인("승인") 확인하여 실행.
- **변경 파일 (5개 코드/데이터/테스트 + 1개 로그)**:
  - `core/template_engine.py` (`+6/-1`): `has_groups` 판별 추가, 그룹 또는 코스 보유 섹션(`prompt-patterns`, `prompt-snippets`, `thinking-with-ai`, `image-ai`)에만 `data-lesson-groups` 부여 (비그룹 3개 섹션 평면 유지)
  - `data/navigation.json` (`image-ai` 19개 항목 4그룹 연속 배치 · 타 6개 섹션 바이트 단위 무변경):
    - `📸 인물·프로필·화보` (5), `✏️ 손그림·캐릭터·아트 변환` (5), `🖼️ 포스터·여행·감성 연출` (5), `📊 인포그래픽·타이포·콜라주` (4) — 기존 `id`, `label`, `description`, `route`, `featured` 100% 보존
  - `assets/js/navigation.js` (`+5/-1`): `initLessonGroups()`에서 활성 페이지 포함 그룹 헤더에 `is-group-active` 클래스 부여
  - `assets/css/site.css` (`+45/-0`): `[data-lesson-groups] > .sub-nav-group-header` 및 `[data-lesson-groups] > .sub-navigation-item` 직계 자식 선택자로 엄격 격리해 2단 그룹 구분선·hover·활성 강조·들여쓰기 적용 (`thinking-with-ai` 3단 `.sub-nav-course-list` 무영향)
  - `tests/test_template_engine.py` (`+25/-4`): 3단 코스(`thinking-with-ai`), 2단 그룹(`prompt-patterns`, `prompt-snippets`, `image-ai`), 비그룹 평면(`ai-practice`, `ready-to-use`, `ai-assistant`) 계약 검증 보강
- **검증 결과**: **PASS (Independent Higher-Tier PASS + 전 7개 섹션 데스크톱·모바일 브라우저 교차 점검)**
  - **빌드·감사·테스트**: `python3 scripts/build.py` / `--check` (Exit `0`, `Pages: 230`, `Assets: 120`, `Routes: 230`), `python3 scripts/audit_prompts.py` (Exit `0`, `230 pages / 110 images`), `python3 -m unittest discover -s tests` (Exit `0`, `Ran 97 tests`, `OK (skipped=3)`)
  - **브라우저 시각/상호작용 검증** (`904b2ae1-4151-4992-9aee-4bafc315ea36`, `http://127.0.0.1:4180`, 검증 후 서버 종료, 앱 콘솔 오류 `0`건):
    - Desktop `1280×800`: `prompt-snippets` (7그룹 기본 접힘·클릭/`Enter`/`Space` 토글·`"야누스"` 검색/복원), `prompt-patterns` (4그룹·`🌱 입문` 활성), `image-ai` (4그룹 `5/5/5/4=19`·`📊 인포그래픽·타이포·콜라주` 활성·`"손그림"` 검색/복원) 전원 **PASS**
    - 사이드 이펙트 점검: `thinking-with-ai` 3단 코스 아코디언(`5코스`+`3부` 활성, 1~4코스 접힘) 정상, `ai-practice`(4)·`ready-to-use`(15)·`ai-assistant`(13) 토글 `0`건 평면 유지 확인
    - Mobile `390×844` (`janusian-thinking`, `typography`): 가로 오버플로 `0px` (`390/390`), 드로어 내 그룹 토글 시 드로어 열림 유지, `Escape` 닫기 및 `BUTTON.site-nav-toggle` 포커스 복원 확인
  - **독립 상위 사후 검증** (`db4f495c-fae9-4b18-b23b-ff2999b1a711`, Independent Higher-Tier): **PASS** (요구사항 `Yes`, 회귀/빌드 `Yes`, Scope Lock `Yes`, `navigation.json` 19개 속성 100% 보존 및 타 6개 섹션 바이트 동일·`dist/` 5개 페이지 정적 마크업 계약 확인)
- **Git 상태**: 미커밋 (명시적 커밋·푸시 지시 대기)


---

### 2026-12-25 · 사고 모델 및 에디토리얼 인포그래픽 확장 체크리스트(Track A~D) 생성
- **요청 배경**: X 게시물(`https://x.com/Ivybest666/status/2135966090136261022`, "10个打破平庸的顶级思维模型") 분석 및 기존 프로젝트(`data/navigation.json`) 대조 결과를 바탕으로, 공백 사고 모델과 에디토리얼 인포그래픽 포맷을 Track A~D 전체로 확장하기 위한 장기 추적 체크리스트 파일 생성.
- **위험도 및 승인**: 중간 (Medium, `agent-logs/` 기록 포함 · 코드/페이지/JSON 데이터 무변경) · 저장 경로·구성안·검증 계획 선보고 후 사용자 명시적 승인("승인") 확인하여 실행.
- **변경 파일 (신규 1개 + 로그 1개)**:
  - `docs/plans/mental-models-expansion-checklist.md`: 공통 작성·품질 원칙, Phase 1(Track A `prompt-snippets` 공백 5종), Phase 2(Track B `image-ai` 에디토리얼 지식 인포그래픽 1종), Phase 3(Track D 사고 모델 자동 추천 & 교차 진단 허브 1종), Phase 4(Track C `thinking-with-ai` 6코스 허브 + 9강), Phase별 완료 게이트 정리
  - `agent-logs/2026-12-25-gemini-neon/progress-log.md`: 본 작업 기록 추가
- **검증 결과**:
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 230`, `Assets: 120`, `Routes: 230`)
  - 검증 모드: 단일 세션 보상 검증 (Self Compensatory) - 코드·페이지·데이터 무변경 문서 생성 작업
- **Git 상태**: 미커밋 (명시적 커밋·푸시 지시 대기)


---

### 2026-12-25 · Phase 1 (Track A): `프롬프트 한 스푼` 공백 사고 모델 5종 추가 (`occams-razor` 외 4종)
- **요청 배경**: [mental-models-expansion-checklist.md](../../docs/plans/mental-models-expansion-checklist.md)의 Phase 1(Track A)로, 기존 보유 모델과 중복되지 않는 5개 공백 사고 모델을 1차 원전 기반 독자 프롬프트로 추가.
- **위험도 및 승인**: 중간 (Medium, 신규 5개 마크다운 + JSON/허브/상호 링크/체크리스트/로그 갱신, 공통 템플릿·CSS·코어 렌더러 무변경) · 최근 3개 커밋 선조사, 수정 범위, 검증 계획 보고 후 사용자 명시적 승인("승인") 확인하여 실행.
- **변경 파일 (신규 5개 + 수정 6개)**:
  - 신규 `pages/sections/prompt-snippets/` 5종 (`type: static-prompt`, `humanize-korean` S1 0건, 정적 한 줄 1 + 인라인 칩 2, `source:` 카드 외부 독립 띠 박스):
    - `occams-razor.md` (`order: 215`, `🔍 검토 & 문제 찾기`, William of Ockham)
    - `bayesian-expected-value.md` (`order: 216`, `🔍 검토 & 문제 찾기`, Thomas Bayes 1763 · Annie Duke 2018)
    - `antifragile-barbell.md` (`order: 217`, `🧭 아이디어 & 판단`, Nassim Nicholas Taleb 2012)
    - `self-distancing.md` (`order: 218`, `🧭 아이디어 & 판단`, Igor Grossmann & Ethan Kross 2014 · Suzy Welch 2009)
    - `power-law-focus.md` (`order: 219`, `🎯 목표 & 실행`, Vilfredo Pareto 1896 · Chris Anderson 2006 · Nassim Nicholas Taleb 2007)
  - 동기화 및 상호 링크:
    - `data/navigation.json` (`+35/-0`, 3개 그룹 끝 위치 연속 배치 유지)
    - `data/page-registry.json` (`+65/-0`, `order` `215`~`219` 등록)
    - `pages/sections/prompt-snippets.md` (`+3/-3`, 목적별 가이드맵 3개 그룹 안내 링크 추가)
    - `pages/sections/prompt-snippets/hanlons-razor.md` (`+1/-0`, `오컴의 면도날` 상호 링크 추가)
    - `docs/plans/mental-models-expansion-checklist.md` (Phase 1 전 항목 `[x]` 갱신)
    - `agent-logs/2026-12-25-gemini-neon/progress-log.md` (본 작업 기록 추가)
- **검증 결과**: **PASS (Independent Higher-Tier PASS + 데스크톱·모바일 브라우저 검증 PASS)**
  - **빌드·감사·테스트**:
    - `python3 scripts/build.py`: Exit code `0` (`Pages: 235`, `Assets: 120`, `Routes: 235`)
    - `python3 scripts/build.py --check`: Exit code `0`
    - `python3 scripts/audit_prompts.py`: Exit code `0` (`Audited 235 markdown pages and 110 image assets`)
    - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 97 tests`, `OK (skipped=3)`)
  - **브라우저 시각/상호작용 검증** (`c637d87a-d436-4833-b632-05a7ed853365`, `http://127.0.0.1:4181`, 검증 후 서버 종료):
    - Desktop `1280×800` (7개 URL: `/prompt-snippets/`, 신규 5종, `hanlons-razor`): 사이트 콘솔 오류 `0`건, 가로 오버플로 `0px` (`1280/1280`), 7그룹 아코디언 중복 0건, Card 1 미리보기 미노출, Card 2·3 콤보·텍스트 칩 실시간 `.prompt-item__preview-code` 반영(`"자유 입력"` 0건), `.prompt-item__source` 카드 바깥(`div.page-body`) 독립 배치, 관련 링크 전원 HTTP `200` 확인
    - Mobile `390×844` (`occams-razor`, `antifragile-barbell`): 가로 오버플로 `0px` (`390/390`), 사이트 콘솔 오류 `0`건, 카드·칩·출처 바 줄바꿈 정상
  - **독립 상위 사후 검증** (`3ba9fba5-0850-43a7-a0af-c7e74e43766f`, Independent Higher-Tier): **PASS** (요구사항 구현 `Yes`, 회귀/빌드 무결성 `Yes`, Scope Lock `Yes`, 차단 결함 `0`건, `dist/` 정적 HTML·`sitemap.xml` 반영 확인)
- **Git 상태**: 미커밋 (명시적 커밋·푸시 지시 대기)


---

### 2026-12-25 · Phase 2 (Track B): `이미지 만들기` 에디토리얼 지식 인포그래픽 프롬프트 추가 (`knowledge-card-infographic`)
- **요청 배경**: [mental-models-expansion-checklist.md](../../docs/plans/mental-models-expansion-checklist.md)의 Phase 2(Track B)로, 책 요약·사고 모델·업무 원칙을 5가지 핵심 원칙 + 미니 벡터 도식의 잡지형 지식 포스터로 생성하는 인라인 칩 프롬프트 페이지 추가.
- **위험도 및 승인**: 중간 (Medium, 신규 1개 마크다운 + JSON/체크리스트/로그 갱신, 공통 템플릿·CSS·코어 렌더러 무변경) · 사전 설계 및 수정 범위 보고 후 사용자 명시적 승인("진행") 확인. 샘플 이미지 생성 중 내장 모델(`gemini-nano-banana-3`) HTTP 503 용량 부족 발생으로 사용자 선택("`preview` 없이 페이지만 먼저 완성·검증하고, 실제 AI 결과물 이미지는 추후 추가")을 반영해 B-2 이미지 항목을 후속 보류로 추적.
- **변경 파일 (신규 1개 + 수정 4개)**:
  - 신규 `pages/sections/image-ai/knowledge-card-infographic.md` (`type: static-prompt`, `ai_target: Gemini, ChatGPT`, 인라인 칩 5종: 자유 입력 2 + 콤보 3, 제3자 서명·워터마크 금지 규칙 포함, `source:` 카드 외부 독립 띠 박스)
  - `data/navigation.json` (`+8/-0`, `image-ai` > `📊 인포그래픽·타이포·콜라주` 5번째 항목 연속 배치, `featured: true`)
  - `data/page-registry.json` (`+13/-0`, `order: 220` 등록)
  - `docs/plans/mental-models-expansion-checklist.md` (Phase 2 B-1 및 동기화·검증 `[x]` 갱신, B-2 샘플 WebP 이미지 3항목 후속 보류 표기)
  - `agent-logs/2026-12-25-gemini-neon/progress-log.md` (본 작업 기록 추가)
- **검증 결과**: **PASS (Independent Higher-Tier PASS + 데스크톱·모바일 브라우저 검증 PASS)**
  - **빌드·감사·테스트**:
    - `python3 scripts/build.py` / `--check`: Exit code `0` (`Pages: 236`, `Assets: 120`, `Routes: 236`)
    - `python3 scripts/audit_prompts.py`: Exit code `0` (`Audited 236 markdown pages and 110 image assets`)
    - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 97 tests`, `OK (skipped=3)`)
  - **브라우저 시각/상호작용 검증** (`02a860d8-bfab-4b30-bd49-612707f94574`, `http://127.0.0.1:4182`, 검증 후 서버 종료):
    - Desktop `1280×800` (`/image-ai/`, `/image-ai/knowledge-card-infographic/`): 사이트 콘솔 오류 `0`건, 가로 오버플로 `0px`, 4그룹 `5/5/5/5=20` 아코디언 중복 0건, 5개 인라인 칩(`"자유 입력"` 0건) 및 3개 옵션 동시 편집 시 `.prompt-item__preview-code` 즉시 반영, `.prompt-item__source` 카드 외부 독립 배치, 연관 링크 3건 전원 HTTP `200` 확인
    - Mobile `390×844`: 가로 오버플로 `0px` (`390/390`), 사이트 콘솔 오류 `0`건, 카드·칩·미리보기·출처 바 줄바꿈 정상
    - 브라우저 참고 메모로 발견된 본문 팁 목록의 리터럴 백틱(`` `핵심 내용` ``)을 `‘핵심 내용’`으로 보정 후 재빌드 완료
  - **독립 상위 사후 검증** (`d395d09d-e2e3-4af8-ac86-df5a5acc84d9`, Independent Higher-Tier): **PASS** (요구사항 `Yes`, 회귀/빌드 `Yes`, Scope Lock `Yes`, 차단 결함 `0`건, `dist/` 내 `‘핵심 내용’` 수정본 반영·raw 백틱/별표 0건·제3자 핸들 0건·`sitemap.xml` 등록 확인)
- **차기 참고 메모**:
  - 샘플 미리보기 이미지(`assets/images/image-ai/knowledge-card-infographic/*.webp` + `preview:`)는 이미지 생성기 복구 또는 실제 ChatGPT/Gemini 생성 결과물 확보 시 B-2 후속 항목으로 추가 예정.
- **Git 상태**: 미커밋 (명시적 커밋·푸시 지시 대기)


---

### 2026-12-25 · Phase 3 (Track D): 사고 모델 자동 추천 & 교차 진단 허브 2종 추가 (`ready-to-use` · `ai-assistant`)
- **요청 배경**: [mental-models-expansion-checklist.md](../../docs/plans/mental-models-expansion-checklist.md)의 Phase 3(Track D)로, 사이트 내 10대 핵심 사고 모델 중 현재 고민에 맞는 2~3개 렌즈를 골라 교차 진단하는 1회용 진단기와 상시 프로젝트·스킬 지침서를 상호 연계해 추가.
- **위험도 및 승인**: 중간 (Medium, 신규 2개 마크다운 + JSON/체크리스트/로그 갱신, 공통 템플릿·CSS·코어 렌더러 무변경) · 사전 설계 및 수정 범위 보고 후 사용자 명시적 승인("승인") 확인.
- **표 레이아웃 이슈 원인 및 수정**:
  - 원인: `mental-model-diagnosis.md` 25행의 마크다운 표 구분선이 `| :--- | :--- | :--- |`로 작성되어 `core/renderers/base.py:62` 정규식(`r"\|(?:\s*-{3,}\s*\|)+"`)과 불일치해 일반 `<p>`로 출력됨.
  - 수정: `| --- | --- | --- |`로 수정(`mental-model-advisor.md` 89행의 `| :--- | :--- |`는 복사형 `prompt` 코드 블록 내부 원문이므로 유지)하고 재빌드해 `<table class="lesson-table">` 3열 × 10행 정상 렌더링 확인.
- **변경 파일 (신규 2개 + 수정 4개)**:
  - 신규 `pages/sections/ready-to-use/mental-model-diagnosis.md` (`order: 221`, `type: static-prompt`, 10대 모델 라우팅 표 + 인라인 칩 프롬프트 2종, `source:` 카드 외부 독립 띠 박스)
  - 신규 `pages/sections/ai-assistant/mental-model-advisor.md` (`order: 222`, `type: static-prompt`, ChatGPT/Claude Projects · Gemini Skills 등록 가이드 + 4단계 Stop 조건 정적 지침서, `source:` 카드 외부 독립 띠 박스)
  - `data/navigation.json` (`+14/-0`, `ready-to-use` 16개 · `ai-assistant` 14개 평면 구조 유지, 2종 모두 `featured: true`)
  - `data/page-registry.json` (`+26/-0`, `order: 221`, `222` 등록)
  - `docs/plans/mental-models-expansion-checklist.md` (`+6/-9`, Phase 3 D-1·D-2·완료 게이트 `[x]` 갱신)
  - `agent-logs/2026-12-25-gemini-neon/progress-log.md` (본 작업 기록 추가)
- **검증 결과**: **PASS (Independent Higher-Tier PASS + 데스크톱·모바일 브라우저 검증 PASS)**
  - **빌드·감사·테스트**:
    - `python3 scripts/build.py` / `--check`: Exit code `0` (`Pages: 238`, `Assets: 120`, `Routes: 238`)
    - `python3 scripts/audit_prompts.py`: Exit code `0` (`Audited 238 markdown pages and 110 image assets`)
    - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 97 tests`, `OK (skipped=3)`)
  - **브라우저 시각/상호작용 검증** (`de0052b0-8e81-43e7-93ee-b248cb0c8490`, `http://127.0.0.1:4184`, 검증 후 서버 종료):
    - Desktop `1280×800` & Mobile `390×844` (2개 URL): 사이트 콘솔 오류 `0`건, 가로 오버플로 `0px`, 내부 링크 `21/21` HTTP `200`
    - `<table class="lesson-table">` 3열 × 10행 정상 렌더링 확인 (데스크톱 `261px/261px/261px`, 모바일 `108px/108px/108px`, raw `| 사고 모델 |` 0건)
    - `mental-model-diagnosis`: Card 1·2 미리보기 박스 `2`개, `.prompt-item__source` 카드 외부 독립 배치
    - `mental-model-advisor`: 정적 지침서 미리보기 박스 `0`개, 복사 버튼 `1`개, `.prompt-item__source` 카드 외부 독립 배치
  - **독립 상위 사후 검증** (`76870623-6953-4fc9-8f24-04c96f98b36e`, Independent Higher-Tier): **PASS** (요구사항 `Yes`, 회귀/빌드 `Yes`, Scope Lock `Yes`, 차단 결함 `0`건, `dist/sitemap.xml` 등록 확인)
- **Git 상태**: 미커밋 (명시적 커밋·푸시 지시 대기)


---

### 2026-12-25 · Phase 4 (Track C): `AI와 함께 생각하기` 6코스 신설 완결 (`불확실성 시대의 판단과 전략`, 허브 1 + 9강 + 개념도 10종)
- **요청 배경**: [mental-models-expansion-checklist.md](../../docs/plans/mental-models-expansion-checklist.md)의 마지막 단계인 Phase 4(Track C)로, Batch 1~3 전체를 연속 실행하여 3부 9강 6코스를 완결. 모든 신규 본문에 `humanize-korean` 규칙을 엄격 적용해 S1 AI 티 패턴 `0`건과 쉽고 자연스러운 문장 톤을 유지.
- **위험도 및 승인**: 높음 (High, 신규 10개 마크다운 + 10개 WebP 개념도 + `navigation.json` · `page-registry.json` · `references.md` · `thinking-with-ai.md` · 기존 2~5코스 허브 비교표 4곳 · `tests/test_template_engine.py` 동기화) · 사전 `[모델 적합성 점검]` 및 Batch 1~3 설계 보고 후 사용자 명시적 승인("3번으로 하고 에이아이 쓴 글 티를 없애기 위해 스킬을 적용할 것 그리고 쉽고 자연스럽게 읽히는 문장으로 작성할 것") 확인.
- **변경 파일**:
  - 신규 마크다운 10종 (`pages/sections/thinking-with-ai/`, `type: static-prompt`, `order: 223`~`232`, `humanize-korean` S1/서식 점검 `0`건):
    - 허브: `uncertainty-strategy.md` (`불확실성 시대의 판단과 전략 · 덜어내고 확률로 버티는 법`, `featured` 미부여)
    - 1부: `uncertainty-strategy-occams-razor.md` (`01강`), `uncertainty-strategy-simple-causes.md` (`02강`)
    - 2부: `uncertainty-strategy-probabilistic.md` (`03강`), `uncertainty-strategy-bayesian.md` (`04강`), `uncertainty-strategy-expected-value.md` (`05강`)
    - 3부: `uncertainty-strategy-antifragile.md` (`06강`), `uncertainty-strategy-barbell.md` (`07강`), `uncertainty-strategy-power-law.md` (`08강`), `uncertainty-strategy-playbook.md` (`09강`, 5칸 워크시트 포함)
  - 신규 한국어 개념도 10종 (`assets/images/thinking-with-ai/uncertainty-strategy*/concept.webp`, 모두 `1200×900` WebP, `34.2KB`~`50.8KB`, 잔여 PNG `0`건)
  - 동기화 및 테스트:
    - `data/navigation.json`, `data/page-registry.json` (10개 페이지 등록 및 `references` `60건` → `68건` 동기화)
    - `pages/sections/thinking-with-ai/references.md` (6코스 제작 과정 및 1차 원전 `[61]`~`[68]` 추가, `68건` 반영)
    - `pages/sections/thinking-with-ai.md` (`여섯 번째 학습 주제` 추가, 빠른 링크 1줄 추가, `68건` 반영)
    - `pages/sections/thinking-with-ai/{mental-models,metacognition,systems-thinking,thinking-fast-slow}.md` (비교표에 6코스 행 1줄씩 추가)
    - `tests/test_template_engine.py` (`6코스 · 불확실성 시대의 판단과 전략` 단언 1줄 추가)
    - `docs/plans/mental-models-expansion-checklist.md` (Phase 4 C-1~C-5 및 완료 게이트 `[x]` 갱신)
    - `agent-logs/2026-12-25-gemini-neon/progress-log.md` (본 작업 기록 추가)
- **검증 결과**: **PASS (Independent Higher-Tier PASS + 데스크톱·모바일 브라우저 검증 PASS)**
  - **`humanize-korean` S1/서식 자동 점검**: 10개 신규 파일 합계 `0`건 (초기 검출된 `고,` 쉼표 10건 전량 수정 및 JSON 동기화 후 재검증)
  - **빌드·감사·테스트**:
    - `python3 scripts/build.py` / `--check`: Exit code `0` (`Pages: 248`, `Assets: 130`, `Routes: 248`)
    - `python3 scripts/audit_prompts.py`: Exit code `0` (`Audited 248 markdown pages and 120 image assets`)
    - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 97 tests`, `OK (skipped=3)`)
  - **브라우저 시각/상호작용 검증** (`851b2de1-47f2-415a-8596-a3cde761fe9c`, `http://127.0.0.1:4185`, 검증 후 서버 종료):
    - Desktop `1280×800` (6개 URL: `/thinking-with-ai/`, `uncertainty-strategy/`, `occams-razor/`, `bayesian/`, `playbook/`, `references/`): 사이트 콘솔 오류 `0`건, 가로 오버플로 `0px`, 3단 사이드바 `1코스`~`6코스` + `부록` 노출, `6코스` 허브 무배지, 모든 `concept.webp` `1200×900` 로드, `<table class="lesson-table">` 정상 렌더링(raw pipe `<p>` 0건), `.prompt-item__source` 카드 외부 독립 배치, `[61]`~`[68]` 및 내부 링크 전원 HTTP `200`
    - Mobile `390×844` (`uncertainty-strategy/`, `playbook/`): 가로 오버플로 `0px` (`390/390`), `concept.webp` `323×242`, 표 너비 `324px`, 워크시트·출처 바 줄바꿈 정상
  - **독립 상위 사후 검증** (`eb6215a9-1c18-4c90-b2bb-920e129da9ee`, Independent Higher-Tier): **PASS** (요구사항 `Yes`, 회귀/빌드 `Yes`, Scope Lock `Yes`, 차단 결함 `0`건, `dist/sitemap.xml` 10/10 등록 확인)
- **Git 상태**: Phase 3 + Phase 4 미커밋 (명시적 커밋·푸시 지시 대기)


---

### 2026-12-25 · Phase 2 B-2 후속 완료: 에디토리얼 지식 인포그래픽 샘플 이미지(`example-1.webp`) 추가
- **요청**: 나노 바나나(`image-generator`)로 오컴의 면도날 3:4 에디토리얼 지식 인포그래픽 샘플 이미지 생성 및 페이지 `preview:` 연결.
- **변경 파일**:
  - `assets/images/image-ai/knowledge-card-infographic/example-1.webp` (신규, `864×1152`, `55.9KB`, WebP quality 85)
  - `pages/sections/image-ai/knowledge-card-infographic.md` (`preview: /assets/images/image-ai/knowledge-card-infographic/example-1.webp` 추가)
  - `docs/plans/mental-models-expansion-checklist.md` (Phase 2 B-2 `[x]` 완료 갱신)
- **검증 결과**:
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 248`, `Assets: 131`, `Routes: 248`)
  - `python3 scripts/audit_prompts.py`: Exit code `0` (`Audited 248 markdown pages and 121 image assets`)
  - `dist/image-ai/knowledge-card-infographic/index.html` 내 `example-1.webp` 렌더링 확인
- **참고**: 작은 도식 라벨 3곳(`단순 실수`→`딘순 실수`, `중복 승인` 미세 뭉침, `핵심 추림`→`핵심 추힘`)에 경미한 한글 획 뭉침이 있음. 추후 교체 원할 시 동일 경로 파일만 덮어쓰면 됨.


---

### 2026-12-25 · Phase 2 고도화 (방법 A): 에디토리얼 지식 인포그래픽 프롬프트·샘플 이미지 업그레이드
- **요청**: 중국어 원본의 고급 인쇄 매거진 톤(신문형 오픈 그리드, 명조/고딕 서체 대비, 이중선 마스트헤드, 이중 링 스탬프, 진한 색 띠 1줄 절제, 9:16 롱 여백)을 방법 A로 반영하고, 새 옵션을 기본값(1순위) + 선택 옵션으로 제공하며 나노 바나나 샘플(`example-1.webp`) 교체.
- **변경 파일**:
  - `pages/sections/image-ai/knowledge-card-infographic.md`: 인라인 칩 7개(자유 입력 2 + 콤보 5) 확장, `편집 레이아웃` 기본값(`신문형 오픈 그리드`)·`타이포그래피 무드` 기본값(`명조 제목 + 얇은 고딕 본문`)·`화면 비율` 기본값(`9:16`) 및 고급 매거진 지침·금지 사항 강화
  - `assets/images/image-ai/knowledge-card-infographic/example-1.webp`: 9:16 신문형 오픈 그리드 샘플로 교체 (`756×1344`, `57.7KB`, WebP quality 85)
- **검증 결과**:
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 248`, `Assets: 131`, `Routes: 248`)
  - `python3 scripts/audit_prompts.py`: Exit code `0` (`Audited 248 markdown pages and 121 image assets`)
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 97 tests`, `OK (skipped=3)`)
- **참고**: 작은 도식/푸터 글자 3곳(`북잡한 추측`, `한 문장 요막`, `사고 모텔 가이드`)은 HTTP 503으로 2차 부분 수정을 진행하지 못함. 추후 이미지 생성기 복구 시 교체 가능.


---

### 2026-12-25 · Phase 2 샘플 이미지 추가 (`example-2.webp` · ChatGPT 안티프래질 & 바벨 전략)
- **요청**: 사용자가 업로드한 ChatGPT 생성 9:16 에디토리얼 인포그래픽(모던 차콜·세이지 그린)을 `example-2.webp`로 추가 연결.
- **변경 파일**:
  - `assets/images/image-ai/knowledge-card-infographic/example-2.webp` (신규, `900×1600`, `121.5KB`, WebP quality 85)
  - `pages/sections/image-ai/knowledge-card-infographic.md` (`preview:`에 `example-1.webp, example-2.webp` 연결)
  - `docs/plans/mental-models-expansion-checklist.md` (B-2 샘플 이미지 2장 기록)
- **검증 결과**:
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 248`, `Assets: 132`, `Routes: 248`)
  - `python3 scripts/audit_prompts.py`: Exit code `0` (`Audited 248 markdown pages and 122 image assets`)
  - `dist/image-ai/knowledge-card-infographic/index.html` 내 `example-1.webp`, `example-2.webp` 모두 출력 확인

---

### 2026-12-25 · 지식·개념 요약 에디토리얼 인포그래픽 페이지 업데이트 및 예시 이미지 교체
- **위험도 및 승인**: 중간(Medium) · 사용자 명시 요청(프롬프트 업데이트 및 샘플 이미지 2종 교체)
- **변경 파일 (5개)**:
  - `pages/sections/image-ai/knowledge-card-infographic.md`: 업데이트된 클래식 에디토리얼(대형 대표 삽화 1점 + 항목별 미니 삽화 5점, 세로 9:16) 프롬프트 본문·설명·꿀팁 반영. 칩 오파싱 방지를 위해 가로 구조 예시를 `〈미니 삽화〉` / `〈번호〉` / `〈소제목〉` / `〈한 줄 설명〉`으로 표기, 편집 가능 `.itc` 칩은 `주제`·`내용 구성` 2개만 유지.
  - `data/page-registry.json`, `data/navigation.json`: `image-ai-knowledge-card-infographic`의 `description` 3-way 동기화.
  - `assets/images/image-ai/knowledge-card-infographic/example-1.webp` (`756×1344`, `107.1KB`, 나노 바나나 3 업로드본 교체)
  - `assets/images/image-ai/knowledge-card-infographic/example-2.webp` (`992×1586`, `490.1KB JPG` → `405.3KB WebP` 변환 교체; `optimize_images.py --replace` 실행 중 함께 건드려진 `og-cover.png`는 즉시 복구 및 `og-cover.webp` 제거)
- **검증 결과**: **PASS**
  - `python3 scripts/audit_prompts.py --strict`: Exit `0` (`Audited 248 markdown pages and 122 image assets`)
  - `python3 scripts/build.py` 및 `--check`: Exit `0` (`Pages: 248`, `Assets: 132`, `Routes: 248`)
  - `python3 -m unittest discover -s tests`: Exit `0` (`Ran 97 tests`, `OK (skipped=3)`)
  - `dist/` HTML 확인: `.itc` 칩 정확히 2개(`오컴의 면도날`, `주제의 원래 뜻과 적용 조건을 살려 핵심 5가지를 직접 정리하세요.`), `〈미니 삽화〉` 유지, `.prompt-item__source` 독립 렌더링
  - 브라우저 시각 검증 (`4ba8f509-4313-438c-9a05-079ac5694c39`, `1280×800`, 임시 서버 종료 완료): 이미지 2종 정상 로드, 가로 오버플로 없음, 페이지 콘솔 오류 `0`건 (브라우저 확장 메시지 오류 1건 제외)
  - 독립 상위 사후 검증 (`4c789ffe-0955-4f13-a1fa-ba09915895c1`, Independent Higher-Tier): **PASS** (요구사항 `PASS`, Scope Lock `PASS`, blocking defect 없음)

---

### 2026-12-25 · 지식·개념 요약 에디토리얼 인포그래픽 9개 옵션 범용화 고도화
- **위험도 및 승인**: 중간(Medium) · 사용자 명시 승인(`승인`) 확인 후 진행
- **변경 파일 (3개, 공통 JS/CSS/Python/템플릿/이미지 무변경)**:
  - `pages/sections/image-ai/knowledge-card-infographic.md`: 9개 인라인 옵션(텍스트 2 + 콤보 7: 디자인 스타일 8, 대표 삽화 7, 항목별 삽화 5, 항목 수 6, 컬러 팔레트 8, 화면 비율 5, 언어 표기 4) 기반 범용 프롬프트 고도화 및 초보자용 가이드(활용 상황·자동 구성/메모·스타일 특징·삽화 차이·비율 기준·한글 수정/점검·예시 주제 6종) 개편
  - `data/page-registry.json`, `data/navigation.json`: `image-ai-knowledge-card-infographic`의 `description` 3-way 동기화
- **검증 결과**: **PASS**
  - `python3 scripts/audit_prompts.py --strict`: Exit `0` (`Audited 248 markdown pages and 122 image assets`)
  - `python3 scripts/build.py` 및 `--check`: Exit `0` (`Pages: 248`, `Assets: 132`, `Routes: 248`)
  - `python3 -m unittest discover -s tests`: Exit `0` (`Ran 97 tests`, `OK (skipped=3)`)
  - `git diff --check`: Exit `0`
  - 브라우저 실동작 검증 (`c5e955d6-8929-4576-8cf1-7def224f6587`, 임시 서버 종료 완료): Desktop `1280×800` **PASS**, Mobile `390×844` **PASS** (가로 오버플로 0px, `컬러 팔레트` 드롭다운 클리핑 없음), 페이지 콘솔 오류 `0`건, 시나리오 A~F 전원 **PASS**
  - 독립 상위 사후 검증 (`84035293-44be-4a1b-8234-f4f6296a38ad`, `research`, `pro`): **PASS** (3-way 일치, 9개 칩, 충돌 방지, Scope Lock 모두 통과, 차단 결함 0건)
- **미확인 사항**: 외부 이미지 생성 서비스(ChatGPT, Gemini)에서 고도화된 9개 옵션 프롬프트의 실제 이미지 생성 결과는 `미확인(Unverified)` (이번 작업 범위에서 신규 이미지 생성 제외).

---

### 2026-12-25 · 8개 옵션 통합 및 `화면 비율`·`언어 표기` 칩 축소 반영 + 커밋/푸시
- **위험도 및 승인**: 중간(Medium) · 사용자 명시 승인(`전부 반영하고 커밋 푸쉬하시오`) 확인 후 진행
- **변경 파일**: `pages/sections/image-ai/knowledge-card-infographic.md` (단일 파일 추가 수정)
  - `주제·개념명` + `핵심 내용` → `- 주제 또는 내용: "[오컴의 면도날]"` 1개로 통합 (총 8개 옵션: text 1 + combo 7)
  - `화면 비율` 칩 축소 (`9:16 (스마트폰 세로형 지식 포스터)` 등 짧은 표기), 세로형 4단 비중 안내는 `3. 지면 구성` 본문으로 이동
  - `언어 표기` 칩 축소 (`한국어만`, `한국어 + 영문 주제명`, `한국어 + 주요 개념 영문 병기`, `영어만`), 엄격 준수 문구는 `5. 출력 제한`으로 통합
- **검증 결과**: **PASS**
  - `python3 scripts/audit_prompts.py --strict`: Exit `0`
  - `python3 scripts/build.py` 및 `--check`: Exit `0` (`Pages: 248`, `Assets: 132`, `Routes: 248`)
  - `python3 -m unittest discover -s tests`: Exit `0` (`Ran 97 tests`, `OK (skipped=3)`)
  - `git diff --check`: Exit `0`
  - 브라우저 실동작 검증 (`49bd5891-c48c-4b62-b7f0-1d70c435c911`, 임시 서버 종료): Desktop `1280×800` / Mobile `390×844` 오버플로 0px, 페이지 콘솔 오류 0건, 8개 칩 및 3가지 입력 사례(주제만/주제+방향성/5줄 메모)·비율/언어 전환 **PASS**
  - 커밋 전 독립 상위 검증 (`849ec517-35f3-4baf-b405-5617a7558511`, `research`, `pro`): **PASS**
