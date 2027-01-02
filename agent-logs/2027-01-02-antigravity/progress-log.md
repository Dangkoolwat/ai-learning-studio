
## 2027-01-02 · 바로 써보기 (`prompt-builder`) 청와대 보고서 4유형 맞춤 조립기 추가

- **상태**: 완료 (`Independent Review PASS`)
- **위험도**: 중간 위험 (Medium — `core/`·공통 CSS/JS 무변경, 신규 콘텐츠·레지스트리 등록)
- **구현/검증 세션 ID**: 구현 `bb2ee749-e997-4e72-b58a-4c3af687771f` / 독립 검증 `2e9a849f-72d4-4d3a-9948-777e87d9d720`
- **변경 파일**:
  - `[신규]` `pages/sections/ready-to-use/bluehouse-report-builder.md` (`type: prompt-builder`, 7개 `prompt-field` + `prompt-template`)
  - `[수정]` `data/navigation.json` (`ready-to-use` 항목 추가, `featured: true`)
  - `[수정]` `data/page-registry.json` (`ready-to-use-bluehouse-report-builder`, `order: 306`)
  - `[수정]` `docs/bluehouse-report-ideas.md` (완료 체크 반영)
- **검증 및 재검증 이력**:
  - 1차 검증 `FAIL`: 최상위 헤딩 `##`이 `<h3>`로 렌더링되어 `HEADING_LEVEL_SKIP` (`h1 -> h3`) 경고 및 `tests/test_audit_prompts.py` 실패.
  - 수정: 최상위 섹션 헤딩 4곳 `#`로 변경 + 34행 인라인 백틱 `` `?` `` → `물음표(?)` 정리 후 재빌드.
  - 2차 재검증 `PASS`:
    - `python3 scripts/audit_prompts.py` → exit 0 (`322 markdown pages`, `235 image assets`, 0 errors / 0 warnings)
    - `python3 scripts/build.py` → exit 0 (`Pages: 322`, `Routes: 322`)
    - `python3 -m unittest discover -s tests -p "test_*.py"` → exit 0 (`Ran 116 tests`, `OK (skipped=5)`)
- **미확인(Unverified)**: 데스크톱·모바일 실제 브라우저 렌더링 시각 점검 및 외부 AI(ChatGPT·Claude·Gemini) 실전 응답 테스트.

## 2027-01-02 · `ready-to-use-bluehouse-report-builder` 5항목 보완 패치

- **상태**: 완료 (`Independent Review PASS`)
- **수정 파일**: `pages/sections/ready-to-use/bluehouse-report-builder.md` (단일 파일, 공통 엔진·JSON 무변경)
- **보완 내용**:
  1. 선택 조건 충돌 해소: `scope-or-meeting` → `report-length` + `meeting-purpose` 분리(총 8개 필드), 충돌 시 확인 질문 규칙, 초기 기본값(`-- 선택하세요 --`) 및 미선택(`[항목명]`) 처리 기준 일치.
  2. 검수 정확성 강화: `bluehouse-report-coach.md`와 5가지 기준 일치, 우선 수정 최대 3곳, `'이상 없음'`/`'해당 없음'`/`'원문에 없음'` 표기, 개수 채우기식 결함 창작 및 불필요한 원인·대안·결재 강제 금지.
  3. 민감정보 보호: 조립기 상단 사전 직접 가림 안내, 모든 작업 방식 공통 최우선 적용(원문 인용보다 우선), `extra-check` 선택 옵션에서 제거.
  4. 원전 vs 교육용 재구성 구분 명시(보고 목적 3분류·5가지 기준 검수) 및 분량 표현 `5쪽 이상` 통일.
  5. 초보자용 `# 짧은 사용 예시 (회의결과 보고서)` 섹션 추가.
- **검증 증적**:
  - `python3 scripts/build.py` → exit 0 (`Pages: 322`, `Routes: 322`)
  - `python3 scripts/audit_prompts.py` → exit 0 (`322 markdown pages`, `235 image assets`, 오류·경고 0건)
  - `python3 -m unittest discover -s tests -p "test_*.py"` → exit 0 (`Ran 116 tests`, `OK (skipped=5)`)
  - 대표 5조합 미리보기 치환 검증 (초기 미선택 / 정책기획+승인+5쪽 이상 / 정책참고+승인 충돌 / 회의결과+의사결정 / 긴급 상황보고 부분 선택): 8개 `[[field-id]]` 전량 정상 치환 (`unresolved=[]`).
  - 독립 재검증 `PASS` (세션 `2e9a849f-72d4-4d3a-9948-777e87d9d720`).
- **미확인(Unverified)**: 실제 브라우저 클릭 인터랙션 시각 확인 및 외부 AI 실전 응답 테스트.

## 2027-01-02 · 공통 `prompt-builder.js` `?` 라벨 혼입 수정 및 `bluehouse-report-builder` 본문·리듬 보완

- **상태**: 완료 (`Independent Review PASS`)
- **위험도**: 고위험 (High — 공통 JS `assets/js/prompt-builder.js` 수정, 5개 `prompt-builder` 페이지 공통 영향)
- **수정 파일**:
  - [assets/js/prompt-builder.js](assets/js/prompt-builder.js): `getCleanLabelText(labelEl)` 추가 및 `dataset.cleanLabel` 캐시 적용. 미선택 치환(`[보고받는 사람]`·`[분량 기준]`)과 도움말 모달 제목·`aria-label`에서 `.prompt-field__help-btn`(`?`) 제외.
  - [pages/sections/ready-to-use/bluehouse-report-builder.md](pages/sections/ready-to-use/bluehouse-report-builder.md): `원전` 3곳 제거(`청와대 보고서 작성법` 직접 명시), 도입부 간략 소개 보강, 섹션 헤딩 2곳(`# 청와대 보고서 종류 한눈에 고르기`, `# 청와대 보고서 바로 써먹기`) 변경, 안내문 문단 분리 및 연결어미 뒤 쉼표 정리. 제목·설명·옵션·작성 규칙 현행 유지.
- **검증 증적**:
  - `node --check assets/js/prompt-builder.js` → exit 0 (`dist/assets/js/prompt-builder.js` 동기화 확인)
  - `python3 scripts/build.py` → exit 0 (`Pages: 322`, `Routes: 322`)
  - `python3 scripts/audit_prompts.py` → exit 0 (`322 markdown pages`, `235 image assets`, 오류·경고 0건)
  - `python3 -m unittest discover -s tests -p "test_*.py"` → exit 0 (`Ran 116 tests`, `OK (skipped=5)`)
  - 공통 `prompt-builder` 5개 페이지(`language-tutor-guide`, `active-recall-tutor`, `recipe-infographic`, `color-portrait`, `bluehouse-report-builder`) 라벨 검증 + 기본 3개/전체 8개 선택 미리보기 치환 검증(`?` 미포함, `unresolved=False`).
  - 고위험 독립 재검증 `PASS` (세션 `2e9a849f-72d4-4d3a-9948-777e87d9d720`).
- **미확인(Unverified)**: 실제 브라우저 클릭 인터랙션 및 클립보드 복사 수동 확인.


## 2027-01-02 · `ai-practice-urgent-voc-report` 신규 제작 및 5대 보완 완료
- **작업 범위**:
  - `[NEW]` `pages/sections/ai-practice/urgent-voc-report.md` (`type: static-prompt`, `order: 307`, 제목: `고객 불만 대응과 긴급 상황보고서 쓰기`)
  - `[MOD]` `data/navigation.json`, `data/page-registry.json` (3-way 동기화), `docs/bluehouse-report-ideas.md` (신규 6건 아이디어·VOC 기법 추가 및 4-A-1 `[x]` 완료 체크)
  - 공통 렌더러·JS·CSS·allowlist(`core/`, `templates/`, `components/`, `assets/`, `scripts/`) 변경 0건
- **주요 반영 내용**:
  - 청와대 보고서 작성법(상황·정보 보고 원칙) × 실무 VOC 대응 기법(사실·감정·요구 분리, Triage, 8D·CAPA, L.A.S.T., 5 Whys) 10단계 실습 구성 (항공·여행 VOC 가상 시나리오 + 비항공 업종 범용 규칙)
  - 상단 `이 실습에서 쓰는 실무 VOC 용어 한눈에 보기` 표 5행 추가 및 쉬운 표현 선행 병기
  - 1차 독립 검증 차단 결함 3건 해소: 10단계 `[문서명 / 문제 문장 / 고칠 방향]` 드롭다운 오파싱 제거, 9단계 `'가설 - 조사 후 확정 필요'`/`'제안'` 입력칩 오파싱 제거, 마크다운 헤딩 `#`/`##`/`###` 정규화로 `HEADING_LEVEL_SKIP` 10건 -> 0건
  - 5대 보완: 2단계 4칸 구조 일치 및 문의 18건 과장 금지, 3단계 교육용 예시 명시, 5단계 최초 메모 완료 조치 유지, 7~8단계 안내 문구 잔존 시 미입력 처리, 8단계 고객 발송 문안 vs 내부 확인 목록 2단 분리 및 고객 요구 기한 vs 회사 확정 시점 구분, 9단계 가상 추가 조사 결과 예시 추가, 10단계 민감정보 마스킹/위치 표시 및 새 대화창 조건 명시
- **검증 증적**:
  - `python3 scripts/build.py` -> exit 0 (`Pages: 323`, `Assets: 245`, `Routes: 323`)
  - `python3 scripts/audit_prompts.py` -> exit 0 (`323 markdown pages`, `235 image assets`, 0 errors / 0 warnings)
  - `python3 -m unittest discover -s tests -p "test_*.py"` -> exit 0 (`Ran 116 tests`, `OK (skipped=5)`)
  - 10개 프롬프트 카드 렌더링·복사본 전수 점검: `.itc` 칩 오파싱 0건, 미리보기 노출 8곳(1·2·3·5·6·7·8·9단계) / 미노출 2곳(4·10단계), 항공·비항공 사례 조건 충돌 없음 확인
  - 독립 검증 (`research` subagent `2e9a849f-72d4-4d3a-9948-777e87d9d720`): 1차 `FAIL` -> 2차 최종 재검증 `PASS`
- **미확인 사항 (`미확인(Unverified)`)**: 실제 데스크톱·모바일 브라우저 클릭/복사 테스트 및 외부 AI(ChatGPT·Claude·Gemini) 실전 실행 테스트


### 2027-01-02 · `ai-practice-urgent-voc-report` 5가지 세부 보완 (2차 패치)
- **수정 내용**:
  1. 설명 `'수하물 분실 신고'` -> `'수하물 미수령'` (`.md`, `data/navigation.json`, `data/page-registry.json` 3-way 동기화)
  2. 7단계 `'공유·진행 예정 (반드시 열람)'`과 `'단순 참고'` 규칙 분리 (후속 보고 강제 및 임의 2보 계획 확정 금지)
  3. 9단계 추가 조사 예시에 실습용 가상 회사 내부 규정 명시 + 최초 메모 확인 사실 유지 및 근거 부족 원인만 가설 구분
  4. 10단계 시간 순서 검수 기준 추가 (나중 추가 조사 결과로 초기 1보·고객 1차 회신의 정상적인 미확인 표기를 오류로 판정 금지)
  5. 발송 전 확인 목록 `'지연 시간, 접수 건수, 수하물 현황'` -> `'발생 시각, 접수 건수, 피해 및 처리 현황'` 일반화
- **검증**: `python3 scripts/build.py` (exit 0, `Pages: 323`), `python3 scripts/audit_prompts.py` (exit 0, 0 errors / 0 warnings), `python3 -m unittest discover -s tests -p "test_*.py"` (exit 0, `Ran 116 tests`, `OK (skipped=5)`), 인라인 칩 12개 오파싱 0건 확인.


### 2027-01-02 · `ai-practice-urgent-voc-report` 7·10단계 2곳 보완 및 상단 카드 분리 (3차 패치)
- **수정 내용**:
  1. 7단계 도입부 및 10단계 발송 전 사람 확인 목록에 보고 목적 3분류(`단순 참고` / `공유·진행 예정(반드시 열람)` / `승인·결정 요청(지시바람)`) 일치 반영
  2. 10단계 새 대화창 안내에 5단계 추가 실제 조치, 7단계 선택 보고 목적·요청 사항, 8단계 회사 확정 회신 시점 함께 첨부하도록 보완
  3. 상단 도입 안내 / 실습 시작 방법 / 실습용 가상 시나리오 / 실무 VOC 용어 한눈에 보기 / 실습 순서를 `---`로 각각 독립 카드 분리 (총 13개 -> 17개 `.practice-step-card`)
- **검증**: `python3 scripts/build.py` (exit 0, `Pages: 323`), `python3 scripts/audit_prompts.py` (exit 0, 0 errors / 0 warnings), 렌더링 HTML `.practice-step-card` 17개 분리 확인.


### 2027-01-02 · `ai-practice-urgent-voc-report` 7단계 표현 통일, 표/CSS 수정, VOC 스토리텔링 보강 (4차 패치)
- **수정 내용**:
  1. `pages/sections/ai-practice/urgent-voc-report.md`:
     - 실습 순서 7번 및 7단계 프롬프트 `description`을 보고 목적 3분류(`단순 참고, 진행 상황 공유, 승인 요청`)로 통일
     - 실무 VOC 용어 표 구분선 `| :--- |` -> `| --- |` 수정 (`core/renderers/base.py` 144행 하이픈 전용 표 파서 규격 준수)
     - `# 이 실습에서 쓰는 실무 VOC 용어 한눈에 보기` 카드를 5막 대응 흐름 스토리텔링 및 기법 유래(응급실 Triage, 포드 8D, 호텔·서비스 L.A.S.T., 도요타 5 Whys, 품질관리 CAPA) 설명으로 보강
  2. `assets/css/site.css` (2281행): `.practice-step-card h2` `margin-top: 0 !important;` -> `margin-top: 2rem !important;` (`:first-child` 0px 규칙 보존, 카드 내 후속 `h2` 밀착 버그 해소)
- **검증**:
  - `python3 scripts/build.py` -> exit 0 (`Pages: 323`, `Assets: 245`, `Routes: 323`)
  - `python3 scripts/audit_prompts.py` -> exit 0 (0 errors / 0 warnings)
  - `python3 -m unittest discover -s tests -p "test_*.py"` -> exit 0 (`Ran 116 tests`, `OK (skipped=5)`)
  - HTML 검증: `<table class="lesson-table">` 6행, `포드(Ford)`·`도요타(Toyota)` 원어 병기, 금지어 0건
  - 실제 브라우저 시각 점검 (`browser` subagent `8dbe82d0-0a5b-438f-9ee5-c986be11ddef`): `urgent-voc-report` (데스크톱 1347px·모바일 390px 가로 넘침 없음, 5개 상단 카드 분리·여백 정상, 표 정상 렌더링, 10단계 미리보기 미노출) 및 `work-report-email` 교차 점검 전체 정상 (페이지 자체 콘솔 에러 0건)


---

## 2027-01-02 18:31 · 강원국 편(`writing-masters-kang-wonguk-practical-writing`) 청와대 보고서 연계 및 민감정보 안내 보강

- **위험도 / 모드**: 중간 (`Medium`) · Preserve-First 국소 패치 (사전 보고 및 사용자 `진행` 승인 후 실행)
- **수정 파일**:
  - `pages/sections/writing-masters/kang-wonguk-practical-writing.md` (`+12/-1`, 기존 문장 삭제 0건):
    - `# 대표 프롬프트 ⭐` 도입 문단에 실제 업무 메모 붙여넣기 전 민감정보 사전 가림 안내 1문장 추가
    - 대표·추가 프롬프트 `[작성 규칙]` 말미에 원문 내 개인정보·내부 기밀 반복 출력/인용 금지 1줄씩 추가
    - `# 함께 사용하면 좋은 프롬프트` 하단에 청와대 보고서 5개 페이지(`/ready-to-use/bluehouse-report-builder/`, `/prompt-snippets/bluehouse-report-4types/`, `/ai-assistant/bluehouse-report-coach/`, `/ai-practice/work-report-email/`, `/ai-practice/urgent-voc-report/`) 연계 추가
    - `# 💡 AI 활용 TIP` 하단에 강원국(입말 초안) -> 청와대 보고서(구조·결재 구분) 2단계 활용 팁 및 민감정보 가림 팁 추가
  - `docs/bluehouse-report-ideas.md` (`+1/-1`): 4-B 강원국 보강 항목 `[x]` 완료 체크
- **검증 증적**:
  - `python3 scripts/build.py` -> exit 0 (`Pages: 323`, `Assets: 245`, `Routes: 323`)
  - `python3 scripts/audit_prompts.py` & `--strict` -> exit 0 (`323 markdown pages`, `235 image assets`, 0 errors / 0 warnings)
  - `python3 -m unittest discover -s tests -p "test_*.py"` -> exit 0 (`Ran 116 tests`, `OK (skipped=5)`)
  - HTML 검증: 신규 링크 5건 `href` 렌더링 및 `dist/` 대상 파일 실존, `.itc` 인라인 칩 6개 정상 유지(오파싱 0건), 금지 문법·em dash 0건
  - 독립 검토 (`research` subagent `b4e950f6-23ef-428c-afd0-68a8c9821657`): **`PASS`** (차단 결함 0건, 승인 외 삭제·수정 0건)
- **미확인 사항**: 외부 AI(ChatGPT·Claude·Gemini) 실전 실행 테스트는 `미확인(Unverified)` 상태 유지. Git 커밋·푸시는 사용자 별도 지시 대기.

### 2027-01-02 18:37 · 강원국 편 2차 보완 (예시 사실 일치화·대상 확장·최대 3곳 검수)

- **수정 파일**: `pages/sections/writing-masters/kang-wonguk-practical-writing.md` (1차 대비 추가 `+10/-6`, 누적 `+22/-7`)
  - `# 📌 한국어 글에서의 예시`: 업무 보고 이메일·발표 오프닝 모두 `원본 메모 -> 딱딱한 초안 -> 말하듯 다듬은 글`로 통일해 원문에 없는 일정·숫자·표현(`내외 귀빈`, `먼 길` 등) 제거 및 사실 1:1 일치화.
  - 대표 프롬프트 `[작업 방식]` 3번: `'상사가 되물을 만한 빈칸 정보'` -> `'읽거나 듣는 사람이 궁금해할 누락 정보'`로 확장.
  - 추가 프롬프트: `description`·`[진단 항목]` 2번을 `'최대 3곳'`으로 변경하고 문제 없으면 `'이상 없음'` 표기, `[작성 규칙]`에 억지 지적 금지 및 수정 후보의 원문 사실·의미 보존 규칙 추가.
  - 직전 보강한 청와대 연계 링크 5건 및 개인정보 보호 안내 4곳 무손실 유지.
- **검증 증적**:
  - `python3 scripts/build.py` -> exit 0 (`Pages: 323`, `Assets: 245`, `Routes: 323`)
  - `python3 scripts/audit_prompts.py --strict` -> exit 0 (`323 markdown pages`, `235 image assets`, 0 errors / 0 warnings)
  - `python3 -m unittest discover -s tests -p "test_*.py"` -> exit 0 (`Ran 116 tests`, `OK (skipped=5)`)
  - HTML 점검: `.itc` 칩 6개 정상 유지(오파싱 0건), 청와대 링크 5건 및 개인정보 안내 4곳 무손실, 금지 문법·em dash 0건
  - 독립 재검토 (`research` subagent `b4e950f6-23ef-428c-afd0-68a8c9821657`): **`PASS`** (차단·비차단 결함 0건)

### 2027-01-02 18:40 · 강원국 편 3차 보완 (`청와대 보고서 작성법` 본문 3곳 명시)

- **수정 파일**: `pages/sections/writing-masters/kang-wonguk-practical-writing.md` (`+3/-3`, L35·L129·L143)
  - `# 말하듯 쓰는 실무 글쓰기를 선택한 이유는?` (L35), `# 함께 사용하면 좋은 프롬프트` (L129), `# 💡 AI 활용 TIP` (L143)에 `청와대 보고서 작성법` 직접 명시 (강원국 작가 원전과 혼동 없도록 2단계 후속 활용 동선으로 분리 표기).
- **검증 증적**:
  - `python3 scripts/build.py` -> exit 0 (`Pages: 323`, `Assets: 245`, `Routes: 323`)
  - `python3 scripts/audit_prompts.py --strict` -> exit 0 (`323 markdown pages`, `235 image assets`, 0 errors / 0 warnings)
  - `python3 -m unittest discover -s tests -p "test_*.py"` -> exit 0 (`Ran 116 tests`, `OK (skipped=5)`)
  - HTML 점검: `청와대 보고서 작성법` 3곳 정상 반영, `.itc` 칩 6개·청와대 링크 5건·개인정보 안내 4곳 무손실, em dash 0건
  - 독립 재검토 (`research` subagent `b4e950f6-23ef-428c-afd0-68a8c9821657`): **`PASS`** (차단 결함 0건)


---

## 2027-01-02 18:55 · 프롬프트 한 스푼 신규 페이지(`prompt-snippets-bluehouse-report-summary-qa`) 추가

- **위험도 / 모드**: 고위험 (`High`) · 신규 페이지 + 라우팅·레지스트리 등록 (사전 보고 및 사용자 `진행` 승인 후 실행)
- **생성·수정 파일**:
  - `[NEW]` `pages/sections/prompt-snippets/bluehouse-report-summary-qa.md` (`title: 청와대 보고서 마무리 · 본문 분리와 Q&A`, `type: static-prompt`, `order: 308`):
    - 도입(원전 2005년 매뉴얼 vs 교육용 확장 경계 + 본문 vs 별첨 비교표 4행 + 민감정보 사전 가림 안내)
    - `⚡ 바로 붙여 쓰는 질문` (단순 정적 프롬프트, 미리보기 미노출)
    - `대표 프롬프트 1 · 긴 보고서 본문·별첨 분리하기` (설정형, 4개 칩: 보고받는 사람·보고 목적·목표 본문 분량·초안 / 단순 참고 시 요청 조치 생략·짧은 초안 `'분리 불필요'` 처리)
    - `대표 프롬프트 2 · 보고 직전 예상 Q&A 리허설하기` (설정형, 4개 칩: 보고받는 사람·보고 상황·질문 강도·초안 / 근거 없는 답변 창작 금지·`'추가 확인 필요'` 분리·억지 질문 금지)
    - `📌 짧은 사용 예시 (가상 사례)` (원본 요약 -> 1~2단계 발췌, 사실 1:1 일치), 원문 안내 내부 링크, 상호 연계 5건
  - `[MOD]` `data/navigation.json` (`+7/-0`): `📣 말하기 · 설득 · 응수` 그룹 내 `bluehouse-report-4types` 바로 아래 등록
  - `[MOD]` `data/page-registry.json` (`+13/-0`): `order: 308` 3-way 동기화 등록
  - `[MOD]` `docs/bluehouse-report-ideas.md` (`+1/-1`): 4-A 항목 `[x]` 완료 체크
- **시행착오 및 수정**:
  - 1차 빌드 시 `maip.kr` 외부 링크가 `core/lesson_references.py` 허용 목록 외 페이지라 차단됨 -> `core/` 무승인 수정 없이 기존 `bluehouse-report-4types`·`bluehouse-report-coach` 원문 안내 내부 링크로 전환.
  - 1차 독립 검토에서 표 3행 3열의 인라인 백틱(`` `[별첨 1]` ``) 원문 노출 차단 결함 발견 -> `'별첨 1', '별첨 2'`로 수정 및 대표 프롬프트 1 `[출력 형식]` 2번 `요청 조치(단순 참고 시 생략)` 보강 후 재빌드·재검증.
- **최종 검증 증적**:
  - `python3 scripts/build.py` -> exit 0 (`Pages: 324`, `Assets: 245`, `Routes: 324`)
  - `python3 scripts/audit_prompts.py --strict` -> exit 0 (`324 markdown pages`, `235 image assets`, 0 errors / 0 warnings)
  - `python3 -m unittest discover -s tests -p "test_*.py"` -> exit 0 (`Ran 116 tests`, `OK (skipped=5)`)
  - HTML 점검: 카드 8개, `<table class="lesson-table">` 4행(백틱 노출 0건), 프롬프트 1 미리보기 미노출(`.itc=0`), 프롬프트 2·3 각 `.itc=4` + 미리보기 정상, 내부 링크 5건 실존, `<div class="prompt-item__source">` 독립 배치, em dash·금지 문법 0건
  - 독립 검토 (`research` subagent `f09fdf25-ddff-427d-99f2-0a740ec3ae0e`): 1차 `FAIL`(표 백틱 1건) -> 2차 **`PASS`** (차단 결함 0건)
- **미확인 사항**: 외부 AI 실전 실행 테스트 및 실제 브라우저 시각 점검은 `미확인(Unverified)` 상태. Git 커밋·푸시는 사용자 별도 지시 대기.

### 2027-01-02 19:29 · `bluehouse-report-summary-qa` 2차 보완 (제목·5쪽 이상·목적별 마무리·예시 비용/기간 분리·순화)

- **수정 파일**:
  - `pages/sections/prompt-snippets/bluehouse-report-summary-qa.md`, `data/navigation.json`, `data/page-registry.json`, `docs/bluehouse-report-ideas.md`
  - 제목 3-way 동기화: `청와대 보고서 · 본문 줄이기와 예상 질문` (23자) 및 초보자 눈높이 설명 동기화
  - 원전 목차·하이퍼링크 기준 `5쪽 이상` 전수 통일 (`5쪽 초과`/`5쪽이 넘는` 등 0건), 본문 1~2쪽·예상 질문 최대 5개는 사이트 재구성 기준 명시 유지
  - 간편 프롬프트 및 대표 프롬프트 1에 보고 목적별 마무리 기준(승인·결정 요청 -> `결정할 사항`, 공유·진행 예정 -> `처리 계획`, 단순 참고 -> `핵심 정보`) 및 참고용 초안 불필요한 승인 요청 금지 규칙 반영
  - 가상 사례 비용 비교 수정(일회성 영상 제작비 vs 회당 대관비 절감액 직접 비교 제거 -> 예상 교육 횟수·총비용 기준 확인), 제작 기간·담당 부서 별도 질문(질문 2) 분리, 3개 질문 모두 `질문 의도` 추가
  - `'방어 답변'` -> `'근거 있는 답변'` 전수 순화 (`방어 답변` 0건)
- **검증 증적**:
  - `python3 scripts/build.py` -> exit 0 (`Pages: 324`, `Assets: 245`, `Routes: 324`)
  - `python3 scripts/audit_prompts.py --strict` -> exit 0 (`324 markdown pages`, `235 image assets`, 0 errors / 0 warnings)
  - `python3 -m unittest discover -s tests -p "test_*.py"` -> exit 0 (`Ran 116 tests`, `OK (skipped=5)`)
  - HTML 점검: 3-way 제목·설명 일치, `5쪽 이상` 통일, `방어 답변` 0건, 표 4행, 백틱 노출 0건, `.itc` 칩 `0/4/4` 및 미리보기 `False/True/True`, 금지 문법·em dash 0건
  - 독립 재검토 (`research` subagent `f09fdf25-ddff-427d-99f2-0a740ec3ae0e`): **`PASS`** (차단 결함 0건)

### 2027-01-02 19:32 · `bluehouse-report-summary-qa` 3차 보완 (가상 사례 질문 1·3 논리 정합성)

- **수정 파일**: `pages/sections/prompt-snippets/bluehouse-report-summary-qa.md` (`+5/-5`, L136~144)
  - 예상 질문 1: 영상 제작비 일회성 단정 제거 -> 조건부 표현(`초기 영상 제작비나 추후 수정·유지 비용이 들 수 있는데`) 및 `추가 제작·유지 비용 발생 여부`를 확인 대상에 포함.
  - 예상 질문 3: 설문 희망 결과만으로 핵심 실습 유지 단정 제거 -> `기존·변경 교육과정의 실습 항목과 시간 비교`가 빠져 있어 누락 여부를 아직 판단할 수 없음(`'추가 확인 필요'`) 명시.
- **검증 증적**:
  - `python3 scripts/build.py` -> exit 0 (`Pages: 324`, `Assets: 245`, `Routes: 324`)
  - `python3 scripts/audit_prompts.py --strict` -> exit 0 (`324 markdown pages`, `235 image assets`, 0 errors / 0 warnings)
  - `python3 -m unittest discover -s tests -p "test_*.py"` -> exit 0 (`Ran 116 tests`, `OK (skipped=5)`)
  - HTML 점검: 일회성 단정 0건, 추가 제작·유지 비용 및 실습 항목·시간 비교 문구 정상 반영, 표 4행·백틱 0건·칩 `0/4/4`·em dash 0건
  - 독립 재확인 (`research` subagent `f09fdf25-ddff-427d-99f2-0a740ec3ae0e`): **`PASS`** (차단·비차단 결함 0건)


---

## 2027-01-02 19:57 · 프롬프트 단계별 체험하기 신규 페이지(`ai-practice-interdept-alignment-report`) 추가

- **위험도 / 모드**: 고위험 (`High`) · 신규 10단계 실습 페이지 + 라우팅·레지스트리 등록 (사전 보고 및 사용자 `진행` 승인 후 실행)
- **생성·수정 파일**:
  - `[NEW]` `pages/sections/ai-practice/interdept-alignment-report.md` (`title: 부서 간 갈등 조정과 1장 보고서 쓰기`, `type: static-prompt`, `order: 309`):
    - 17개 `.practice-step-card` 독립 카드: 도입 -> 실습 시작 방법 -> 실습용 가상 시나리오(사내 신기능 출시 영업·개발·운영팀 충돌) -> 실무 갈등 조정 용어 스토리텔링 표(입장 vs 이해관계, 이해관계자 분석, 대안별 득실·부담 매트릭스, RACI, 편향·할루시네이션 검수 5행) -> 실습 순서 -> 1~10단계 -> 실습 마무리 -> 함께 쓰면 좋은 페이지 5건
    - 4·10단계 단순 정적 프롬프트(미리보기 미노출, `.itc=0`), 나머지 8단계 설정형 프롬프트(칩·미리보기 정상, 선택 입력칸 미입력 처리 및 초기 메모 유지, 가상 시나리오 부서명 하드코딩 0건)
    - 보고 목적 3분류(`승인·결정 요청 -> 결정할 사항`, `공유·진행 예정 -> 처리 계획`, `단순 참고 -> 핵심 정보`) 전 단계 일관 반영, 9단계 발송 문안·내부 확인 목록 분리, 10단계 새 대화창 안내·민감정보 보호·사람 확인 목록 포함
  - `[MOD]` `data/navigation.json` (`+6/-0`): `ai-practice` 섹션 `urgent-voc-report` 바로 아래 등록
  - `[MOD]` `data/page-registry.json` (`+13/-0`): `order: 309` 3-way 동기화 등록
  - `[MOD]` `docs/bluehouse-report-ideas.md` (`+1/-1`): 4-A `ai-practice` 항목에 신규 페이지 완료 반영
- **시행착오 및 수정**:
  - 1차 독립 검토에서 본문 L309~311·L430의 인라인 백틱 4건 노출(차단 결함 1건)과 L67 볼드 통일·L243 `~에 대해` 제거(비차단 2건) 발견 -> 수정 후 재빌드·재검증 통과.
- **최종 검증 증적**:
  - `python3 scripts/build.py` -> exit 0 (`Pages: 325`, `Assets: 245`, `Routes: 325`)
  - `python3 scripts/audit_prompts.py --strict` -> exit 0 (`325 markdown pages`, `235 image assets`, 0 errors / 0 warnings)
  - `python3 -m unittest discover -s tests -p "test_*.py"` -> exit 0 (`Ran 116 tests`, `OK (skipped=5)`)
  - HTML 점검: 카드 17개, `<table class="lesson-table">` 6행, 4·10단계 미리보기 미노출(`.itc=0`), 나머지 8단계 칩·미리보기 정상, 내부 링크 15개(고유 9개 경로) 실존, 원문 백틱·em dash·금지 문법·번역투 0건
  - 독립 검토 (`research` subagent `47e85df6-0686-4829-85c9-a8b43a181604`): 1차 `FAIL`(본문 백틱 4건) -> 2차 **`PASS`** (차단·비차단 결함 0건)
- **미확인 사항**: 외부 AI 실전 실행 테스트 및 실제 브라우저 시각 점검은 `미확인(Unverified)` 상태. Git 커밋·푸시는 사용자 별도 지시 대기.

### 2027-01-02 20:02 · `interdept-alignment-report` 제목·설명 자연화 3-way 동기화

- **수정 파일**: `pages/sections/ai-practice/interdept-alignment-report.md`, `data/navigation.json`, `data/page-registry.json`, `docs/bluehouse-report-ideas.md`
  - 제목: `부서 간 의견 조율 보고서 쓰기` (공백 포함 17자)
  - 설명: `영업·개발·운영팀의 일정과 인력이 어긋난 사례를 바탕으로, 각 부서의 사정과 대안별 장단점을 비교해 1장짜리 조율 보고서와 부서 공유 문안을 만드는 과정을 10단계로 익힙니다.`
- **검증 증적**:
  - `python3 scripts/build.py` -> exit 0 (`Pages: 325`, `Assets: 245`, `Routes: 325`)
  - `python3 scripts/audit_prompts.py --strict` -> exit 0 (`325 markdown pages`, `235 image assets`, 0 errors / 0 warnings)
  - `python3 -m unittest discover -s tests -p "test_*.py"` -> exit 0 (`Ran 116 tests`, `OK (skipped=5)`)
  - 독립 재검토 (`research` subagent `47e85df6-0686-4829-85c9-a8b43a181604`): **`PASS`** (3-way 일치, 구 제목 잔존 0건, 본문 회귀 0건)

### 2027-01-02 20:06 · `interdept-alignment-report` 5개 항목 논리·안전성 보완

- **수정 파일**: `pages/sections/ai-practice/interdept-alignment-report.md` (`+42/-31`)
  - 1단계 Zero-shot `'조건 없이'` -> `'답변 예시 없이 바로 요청'` 정확화, 7단계 보고 목적 3분류의 원전 대비 AI Learning Studio 실무 재구성 경계 명시.
  - 6단계: 추가 확인 정보 유입 시 5단계 대안 실행 가능성 재평가(`실행 불가`/`일정·범위 재조정 필요` 추천 금지) 및 실행 가능한 안 부재 시 `'추천 보류'` 허용.
  - 7~8단계: 보고 목적 선택만으로 부서 합의·승인 간주 금지(실무 합의 미확인 시 `'공유·진행 예정'` 선택해도 확정 계획 금지), RACI 과업별 최종책임자(A) 1명 원칙(근거 부족 시 `'협의 필요'`).
  - 9단계: `개별 공유 대상 부서(선택)`·`실제 결정 내용(선택)` 입력칸 추가(총 5칩), `'임원 결정 후 결과 안내'` 선택 시 결정 내용 미입력이면 작성 보류 후 질문, 임원 결정과 부서 간 합의 구분 명시.
  - 10단계: 새 대화창 전달 안내 및 5가지 검수 기준에 대안 충돌·결정/합의 구분·RACI A 1명 원칙 동기화.
- **검증 증적**:
  - `python3 scripts/build.py` -> exit 0 (`Pages: 325`, `Assets: 245`, `Routes: 325`)
  - `python3 scripts/audit_prompts.py --strict` -> exit 0 (`325 markdown pages`, `235 image assets`, 0 errors / 0 warnings)
  - `python3 -m unittest discover -s tests -p "test_*.py"` -> exit 0 (`Ran 116 tests`, `OK (skipped=5)`)
  - HTML 점검: 9단계 5칩(`combo/text/combo/text/text`), 4·10단계 미리보기 미노출(`.itc=0`), 원문 백틱·em dash·금지 문법·하드코딩 0건
  - 독립 재검토 (`research` subagent `47e85df6-0686-4829-85c9-a8b43a181604`): **`PASS`** (차단·비차단 결함 0건)

### 2027-01-02 20:10 · `interdept-alignment-report` 7·10단계 3개 항목 보완

- **수정 파일**: `pages/sections/ai-practice/interdept-alignment-report.md` (`+4/-4`, L308·L328·L342·L458)
  - 7단계 도입 원전 설명: 원전 `회의결과 보고서 양식의 3분류와 별첨1의 '반드시 열람' · '지시바람'`을 AI Learning Studio가 실무에 맞게 재구성한 기준으로 수정.
  - 7단계 RACI: 모든 역할의 미합의 일괄 가정 제거 -> 이미 합의된 역할은 유지, 새롭게 제시하는 역할만 `'제안'`, 근거 부족 역할은 `'협의 필요'`로 구분.
  - 10단계 검수: 9단계에서 결정 내용이나 공유 대상 부서 부재로 작성 보류된 경우, 존재하지 않는 공유 문안을 검수하거나 `'이상 없음'`으로 판정하지 않고 8단계 보고서는 정상 검수하되 9단계 공유 문안은 `'검수 보류'`로 표시하도록 보완.
- **검증 증적**:
  - `python3 scripts/build.py` -> exit 0 (`Pages: 325`, `Assets: 245`, `Routes: 325`)
  - `python3 scripts/audit_prompts.py --strict` -> exit 0 (`325 markdown pages`, `235 image assets`, 0 errors / 0 warnings)
  - `python3 -m unittest discover -s tests -p "test_*.py"` -> exit 0 (`Ran 116 tests`, `OK (skipped=5)`)
  - 독립 재검토 (`research` subagent `47e85df6-0686-4829-85c9-a8b43a181604`): **`PASS`** (차단·비차단 결함 0건)

### 2027-01-02 20:14 · `interdept-alignment-report` 7·8·10단계 RACI 3기준 일관 통일

- **수정 파일**: `pages/sections/ai-practice/interdept-alignment-report.md` (`+5/-5`, L329·L339·L374·L456·L470)
  - 7단계 출력 형식·작성 규칙, 8단계 출력 형식 6번, 10단계 검수 기준 ③·사람 최종 확인 체크리스트까지 RACI 역할 구분 3기준(이미 합의된 역할 유지 / 근거 기반 신규 역할 `'제안'` / 배정 근거 부족 역할 `'협의 필요'`)으로 일괄 통일.
- **검증 증적**:
  - `python3 scripts/build.py` -> exit 0 (`Pages: 325`, `Assets: 245`, `Routes: 325`)
  - `python3 scripts/audit_prompts.py --strict` -> exit 0 (`325 markdown pages`, `235 image assets`, 0 errors / 0 warnings)
  - `python3 -m unittest discover -s tests -p "test_*.py"` -> exit 0 (`Ran 116 tests`, `OK (skipped=5)`)
  - 독립 재검토 (`research` subagent `47e85df6-0686-4829-85c9-a8b43a181604`): **`PASS`** (일괄 처리 구문 잔존 0건, 7·8·10단계 정합성 일치, HTML 회귀 0건)
