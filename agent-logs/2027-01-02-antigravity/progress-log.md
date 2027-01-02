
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
