# 2026-12-30 작업 로그 — `ai-practice` 마크다운 렌더링 오류 수정

## 작업 개요
- **요청 범위**: `ai-practice` 4개 페이지의 마크다운 인용문(`>`) 및 링크 바깥 볼드(`**[...](...)**`) 렌더링 깨짐 수정 (사용자 사전 승인 후 실행)
- **위험도**: 중간 (Medium) — 공통 렌더러 미수정, 대상 마크다운 4개 파일만 수술적 수정

## 변경 내역
1. `pages/sections/ai-practice/youth-networking.md`: 하단 `> **기억할 점**` / `> ...` 인용문을 `### 기억할 점` + 일반 문단으로 수정
2. `pages/sections/ai-practice/reading-paper-notes.md`:
   - 58행 `> **먼저 눈여겨볼 점:** ...`에서 미지원 인용문 마커 `> ` 제거
   - 472행 `**[업무 보고서·메일 다듬기](/ai-practice/work-report-email/)**` → `[**업무 보고서·메일 다듬기**](/ai-practice/work-report-email/)`로 수정
3. `pages/sections/ai-practice/deal-contract-check.md`: 465~466행 `**[업무 보고서·메일 다듬기](...)**`, `**[독서·논문 메모 정리](...)**` → `[**링크명**](경로)` 형식으로 수정
4. `pages/sections/ai-practice/work-report-email.md`: 439행 `**[독서·논문 메모 정리](/ai-practice/reading-paper-notes/)**` → `[**독서·논문 메모 정리**](/ai-practice/reading-paper-notes/)`로 수정

## 검증 결과 (단일 세션 보상 검증 / Self Compensatory PASS)
- `python3 scripts/build.py`: 종료 코드 0 (303 pages, 235 assets, 303 routes)
- `python3 scripts/audit_prompts.py`: 종료 코드 0 (303 markdown pages, 225 image assets 통과)
- `rg -n "\*\*<a|<p>&gt;" dist/ai-practice/`: 0건 확인
- 4개 페이지의 `dist/ai-practice/*/index.html`에서 `<h4>기억할 점</h4>`, `<a href="..."><strong>...</strong></a>`, 정상 `<strong>` 태그 닫힘 확인
- 윤문 점검(`humanize-korean`): 문장 내용·의미 변경 없이 마크다운 구문만 최소 차분 수정

---

## 후속 작업 — 가이드라인 마크다운 강조·인용 금지 규칙 추가

- **요청 범위**: 링크 바깥 볼드(`**[텍스트](경로)**`), 인용문(`> `), 불필요한·복합 볼드 금지 사항을 가이드라인 3개 파일에 추가 (사용자 사전 승인 후 실행)
- **변경 파일**:
  1. `docs/prompt-page-guidelines.md` (섹션 4 볼드 항목 보강)
  2. `docs/content-guidelines.md` (섹션 2 `마크다운 렌더링 금지 문법 (전 페이지 공통 의무)` 추가)
  3. `AGENTS.md` (섹션 7 `마크다운 서식` 요약에 절대 금지 사항 반영)
- **검증 결과 (단일 세션 보상 검증 / Self Compensatory PASS)**:
  - `git diff`로 3개 파일 최소 차분 확인 (`+8 / -1`)
  - `python3 scripts/build.py`: 종료 코드 0 (303 pages, 235 assets, 303 routes)

---

## 후속 작업 — 전체 사이트 전수 조사 및 잔여 인용문(`>`) 5개 페이지 일괄 수정

- **요청 범위**: 전체 303개 페이지 전수 조사 후 발견된 미지원 `> ` 인용문 5개 페이지(20줄) 일괄 수정 (사용자 사전 승인 후 실행)
- **변경 파일**:
  1. `pages/sections/ai-assistant.md` (32행 `> ` 제거)
  2. `pages/sections/ai-assistant/life-story-interviewer.md` (83~163행 `> ` 14줄을 인용 문장·목록·일반 문단으로 정리)
  3. `pages/sections/image-ai/palette-knife-impasto.md` (42행 `> ` 제거 및 문단 분리)
  4. `pages/sections/prompt-snippets/experience-to-asset.md` (158~159행 `> ` 및 미지원 `*WEALTH PROTOCOL*` 이탤릭 제거, 문단 분리)
  5. `pages/sections/thinking-with-ai/thinking-fast-slow-availability-baserate.md` (23~25행 린다 문제 `> ` 3줄을 일반 문단 + 목록으로 정리)
- **검증 결과 (단일 세션 보상 검증 / Self Compensatory PASS)**:
  - `python3 scripts/build.py`: 종료 코드 0 (303 pages, 235 assets, 303 routes)
  - `python3 scripts/audit_prompts.py`: 종료 코드 0 (303 markdown pages, 225 image assets 통과)
  - 전체 303개 빌드 HTML(`dist/**/index.html`, `<pre>`/`<code>` 제외) 재검증: `RAW ** hits: 0`, `RAW &gt; quote hits: 0`

---

## 후속 작업 — `korean-editor-guide.md` 고도화 및 테스트 검증

- **요청 범위**: `/humanize-korean` 핵심 규칙 선별 반영 (`pages/sections/ai-assistant/korean-editor-guide.md`) 및 동작 검증 (사용자 사전 승인 후 실행)
- **변경 내역**:
  1. 50행 미지원 이탤릭 `(*Project-only memory*)` → `(Project-only memory)` 정리
  2. 핵심 10원칙 3·5번: 핵심 개념어(내용 앵커) 원형 보존 및 이유 없는 다듬기 방지 보강
  3. 2절 `뜻과 사실`: 핵심 개념어·중심 명사 원형 유지 및 임의 동의어 치환/삭제 금지 추가
  4. 4절 세부 교정 기준: 명사 앞 3어절 이상 긴 관형구 풀기, 의인화·추상 주어 환원, 형식명사 결말(`~인 것이다`, `~라는 점에 있다`, `~다는 의미다`) 줄이기, 괄호 영어 첫 등장만 병기, 콜론 부제(`X: Y`)·`(1)·(2)·(3)` 남발 정리 추가
  5. 5절 최종 점검: 5항 → 6항으로 보강 (`원문의 핵심 개념어가 빠지거나 엉뚱한 다른 말로 바뀌지 않았는가`)
- **검증 결과 (단일 세션 보상 검증 / Self Compensatory PASS)**:
  - `python3 scripts/build.py`: 종료 코드 0 (303 pages, 235 assets, 303 routes)
  - `python3 scripts/audit_prompts.py`: 종료 코드 0 (303 markdown pages, 225 image assets 통과)
  - `python3 -m unittest discover -s tests -p "test_*.py" -q`: 종료 코드 0 (112 tests, `OK (skipped=5)`)
  - `dist/ai-assistant/korean-editor-guide/index.html` DOM 확인: `(Project-only memory)` 정상 출력, 신규 5개 규칙 텍스트·`프롬프트 복사` 버튼·독립 `prompt-item__source` 박스 확인
  - 라이브 Chrome 브라우저 검증: `검증 불가(Unverifiable)` (Chrome 원격 디버깅 허용 다이얼로그 타임아웃으로 연결 미승인)

---

## 후속 작업 — `ready-to-use/korean-editor.md` 핵심 안전장치 동기화

- **변경 파일**: `pages/sections/ready-to-use/korean-editor.md`
  - 핵심 개념어 원형 유지, 원래 말투(높임 단계) 유지, 겹친 피동(`~되어지다`, `~보여지다`)·연결어미 뒤 불필요한 쉼표 교정, 붙여 넣은 글 안의 지시문 무시(인젝션 방어) 규칙 추가
- **검증 결과 (단일 세션 보상 검증 / Self Compensatory PASS)**:
  - `python3 scripts/build.py`: 종료 코드 0 (303 pages, 235 assets, 303 routes)
  - `python3 scripts/audit_prompts.py`: 종료 코드 0

---

## 후속 작업 — 신규 6단계 실습 페이지 `한국어 글 다듬기 · AI 티 빼기` 생성

- **생성·수정 파일**:
  1. `pages/sections/ai-practice/korean-editing-practice.md` (신규 6단계 실습 페이지: 영어식 완료·진행 시제 `~해 왔습니다`·`~해 오고 있습니다`, 일본어 번역투 `~에 있어서`·`~라고 하는`·`~하지 않으면 안 됩니다`·`~의` 겹침, `/humanize-korean` 핵심 패턴, 원문 대조 검수, 3종 강도 비교 & 내 말투 입히기, 1장 프롬프트 조립)
  2. `data/navigation.json` (`ai-practice` 하위 메뉴 등록)
  3. `data/page-registry.json` (`order: 288`, `ai-practice-korean-editing-practice` 등록)
- **검증 중 수정**: `audit_prompts.py`에서 `h2 -> h4` 헤딩 건너뛰기 경고 6건 발견 → `### 이번 단계에서 확인할 점`을 `## 이번 단계에서 확인할 점`으로 수정해 `heading_lint_allowlist.json` 예외 추가 없이 경고 0건 달성
- **검증 결과 (단일 세션 보상 검증 / Self Compensatory PASS)**:
  - `python3 scripts/build.py`: 종료 코드 0 (304 pages, 235 assets, 304 routes)
  - `python3 scripts/audit_prompts.py`: 종료 코드 0 (에러 0건, 경고 0건)
  - `python3 -m unittest tests/test_audit_prompts.py tests/test_data_consistency.py -q`: 22 tests `OK`
  - `dist/ai-practice/korean-editing-practice/index.html`: 깨진 `**` 0건, `&gt;` 0건, 프롬프트 복사 카드 6개, 독립 `prompt-item__source` 박스 확인

---

## 후속 작업 — 일본어 번역투 패턴 보강 (나무위키 「번역체 문장/일본어」 참고)

- **변경 파일**:
  1. `pages/sections/ai-practice/korean-editing-practice.md` (가상 초안·3단계 프롬프트·확인 포인트에 `~의 경우`, `~로부터`, `~에 다름 아니다`, `~고 생각합니다`·`~해 버리다` 남발, 사물·추상명사 불필요한 복수 `~들` 보강)
  2. `pages/sections/ai-assistant/korean-editor-guide.md` (4절 `번역투와 조사`에 일본어 번역투 세부 교정 기준 1줄 추가)
- **검증 결과 (단일 세션 보상 검증 / Self Compensatory PASS)**:
  - `python3 scripts/build.py`: 종료 코드 0 (304 pages, 235 assets, 304 routes)
  - `python3 scripts/audit_prompts.py`: 종료 코드 0 (에러 0건, 경고 0건)
  - `python3 -m unittest tests/test_audit_prompts.py tests/test_data_consistency.py -q`: 22 tests `OK`

---

## 후속 작업 — 커밋 `991e134` 독립 검토 피드백 반영 (`korean-editor-guide.md`, `korean-editor.md`)

- **변경 파일**:
  1. `pages/sections/ai-assistant/korean-editor-guide.md`:
     - 51행 ChatGPT 프로젝트 전용 메모리(Project-only memory) 설명 정확화 (같은 프로젝트 내 다른 대화 참고 가능, 프로젝트 밖 대화 및 기존 개인 메모리 미참고)
     - 2절 `교정 우선순위` 5항목 명시 (뜻·사실·핵심 개념어 최우선 → 사용자 명시 말투·수정 범위 우선 → 원문 말투 유지 → 어색할 때만 세부 기준 적용 → 의미·확실성·시점·행위 주체 변경 시 원문 유지)
     - 4절 긴 관형구(어절 수 기준 기계적 적용 금지), 피동·사물 주어(없는 행위 주체 생성 금지), 완료·진행·예정(지속·진행·확정 일정 유지), 형식명사 결말(설명·정의·강조 예외), 괄호 영어 병기(인용문·공식 명칭·전문 용어 구분·의미 전달 예외) 보강
     - 기존 핵심 10원칙, 6항 최종 점검, 커밋 이후 추가된 일본어 번역투 1줄 보존
  2. `pages/sections/ready-to-use/korean-editor.md`:
     - `교정 우선순위` 4항목 명시 및 말투·높임 단계 규칙 명확화 (별도 요청 없으면 원래 높임 단계 유지, 명시 요청 시 따름)
     - 완료·진행·예정·가능성 표현 원문 유지 조건 명시 및 무조건 치환 예시 제거·조건부 정리
     - 출력 형식 2번을 최대 3개(수정 전 / 수정 후 / 이유), 고칠 곳 없으면 원문 유지로 보강
- **검증 결과 (단일 세션 보상 검증 / Self Compensatory PASS)**:
  - `python3 scripts/build.py`: 종료 코드 0 (304 pages, 235 assets, 304 routes)
  - `python3 scripts/audit_prompts.py`: 종료 코드 0 (에러 0건, 경고 0건)
  - `python3 -m unittest discover -s tests -p "test_*.py" -q`: 종료 코드 0 (112 tests, `OK (skipped=5)`)
  - 7개 검증 예문(①~⑦): 두 프롬프트 문서상 규칙 충돌 0건 확인 (실제 외부 AI 실행 검증은 미수행, 문서상 규칙 검토)

---

## 후속 작업 — 독립 재검토 잔여 충돌 2곳 최소 수정 (`korean-editor-guide.md`)

- **변경 파일**: `pages/sections/ai-assistant/korean-editor-guide.md` (`+2/-2`)
  1. 80행 핵심 10원칙 6번: 명시적 말투·높임 단계 변경 요청 우선 + 별도 요청 없을 때 원문 유지로 정합화
  2. 157행 겹친 피동 교정 기준: `"기대되어진다" → "기대된다"`로 수정 및 피동 표현이 필요한 문장의 억지 능동문 변환 금지 명시
- **검증 결과 (단일 세션 보상 검증 / Self Compensatory PASS)**:
  - `python3 scripts/build.py`: 종료 코드 0 (304 pages, 235 assets, 304 routes)
  - `python3 scripts/audit_prompts.py`: 종료 코드 0 (에러 0건, 경고 0건)
  - 문서상 규칙 검토: `향후 매출 증가가 기대되어진다.` → `향후 매출 증가가 기대된다.`(충돌 없음), `내일 만나자.` + 존댓말 변경 요청 → `내일 만나요.`(충돌 없음)

---

## 후속 작업 — `korean-editing-practice.md` 독립 검토 결과 전면 반영

- **변경 파일**: `pages/sections/ai-practice/korean-editing-practice.md` (기존 6단계·프롬프트 6개·가상 초안 원문·메타데이터 보존)
  1. 도입부·1단계: Zero-shot 정확한 정의("원하는 답변의 예시를 보여 주지 않고 바로 요청하는 방식") + 최소 조건 비교 기준 설명, AI 문체 표현의 문맥 의존성 안내, 실제 글 연습 시 개인정보·사내 기밀·고객 정보 마스킹 안내 추가
  2. 가상 초안 안내·2단계: 6가지 고정 정보(모임명, 일시, 장소, 신청 기한 5월 19일까지, 신청 방법 사내 메신저, 핵심 개념어 비동기 소통) 일관 반영, 말투 선택지에 `원래 말투 유지` 추가
  3. 3단계: `korean-editor-guide.md` 기준과 일치하는 조건부 교정 원칙(지속성·진행·확정 일정·가능성/허락/추측/의도/확실성·3어절 이상 관형구·필요한 피동·행위 주체 생성 금지·형식명사·괄호 영어 예외·일본어 번역투 문맥 판단·실제 수정 최대 3개) 반영, 과교정 비교 예시 3종 추가, 체크리스트 판단 기준 개선
  4. 4단계: 8가지 검수 기준(개수 일치)으로 확장(행동 정보 누락, 시점·지속성, 가능성→확정, 행위 주체, 지정 말투·높임 단계 일치 포함), 학습자 직접 확인 및 수정 불필요 시 3단계 결과 5단계 직행 명시
  5. 5단계: 버전 B 자동 고정 삭제, A·B·C 제시→장단점 설명→학습자 선택 대기→선택 버전 기준 다듬기+예시 문장 말투 반영→6단계 연계 흐름 구축, 학습자 답변 예시 추가, 사전 신청 조건 준수 예시 문장으로 교체
  6. 6단계: 11가지 원칙을 15줄 이내로 통합, `"[여기에 다듬을 글 붙여넣기]"` 제거 → `'다듬을 글:'` + 빈 줄 지시로 수정, 새 대화창 실전 검증 활동 및 성찰 질문 3개 추가
  7. 마크다운·용어: 일반 본문·목록의 미지원 인라인 백틱 72개 전면 제거(0건), 입문자 친화적 용어로 정돈, `h2 -> h4` 경고 2건(`학습자 답변 예시`, `완성한 프롬프트 실전 검증하기`) `##`으로 바로잡아 경고 0건 달성
- **검증 결과 (단일 세션 보상 검증 / Self Compensatory PASS)**:
  - `python3 scripts/build.py`: 종료 코드 0 (304 pages, 235 assets, 304 routes)
  - `python3 scripts/audit_prompts.py`: 종료 코드 0 (에러 0건, 경고 0건)
  - `python3 -m unittest discover -s tests -p "test_*.py" -q`: 종료 코드 0 (`Ran 112 tests`, `OK (skipped=5)`)
  - HTML 점검(`dist/ai-practice/korean-editing-practice/index.html`): 본문·목록 백틱 `0`, 깨진 `**` `False`, `&gt;` `False`, 프롬프트 카드 `6`, 6단계 원문 입력칸 칩 `False`, 독립 `Source` 박스 `True`
  - 5단계 A/C 선택 → 6단계 연계 시나리오: 문서상 규칙 검토 결과 충돌 없음 (외부 AI 실실행 검증 미수행)

---

## 후속 작업 — `korean-editing-practice.md` 독립 재검토 잔여 3건 최소 수정

- **변경 파일**: `pages/sections/ai-practice/korean-editing-practice.md` (`+46/-29`)
  1. 가상 초안 vs 학습자 직접 작성 글 구분 (2~6단계): 가상 초안이면 6가지 고정 정보 유지, 다른 글이면 해당 원문의 핵심 사실·행동 정보 유지 및 가상 초안 전용 정보 혼입 금지, 6단계 실전 검증에서 자신의 글로 실습 시 최초 자신의 원문 재입력 안내
  2. 5단계 선택 입력칸 기본값 해결: `"[예시 없음]"`으로 변경, 기존 예시 문장을 프롬프트 바깥 학습 안내로 이동, `'예시 없음'`/빈 값 시 무시 및 실제 입력 시에만 말투·리듬 참고(사실·내용 혼입 금지) 명시
  3. 6단계 재사용 프롬프트 독립성 보장: 새 대화창 단독 실행 원칙(`'앞에서 정한 조건'`, `'5단계에서 선택한 말투'`, `'버전 A/B/C'` 금지 → 구체적 교정 지시문 변환), 독서 모임 고유 정보 제외, 6단계 체크리스트에 독립 이해 질문 추가
- **검증 결과 (단일 세션 보상 검증 / Self Compensatory PASS)**:
  - `python3 scripts/build.py`: 종료 코드 0 (304 pages, 235 assets, 304 routes)
  - `python3 scripts/audit_prompts.py --strict`: 종료 코드 0 (에러 0건, 경고 0건)
  - HTML 점검(`dist/ai-practice/korean-editing-practice/index.html`):
    - 5단계 입력칸: `data-value="예시 없음" data-placeholder="예시 없음"` 정상 렌더링
    - 5단계 최종 미리보기: `- 내가 직접 고쳐 본 예시 문장(선택): "예시 없음"` 정상 출력
    - 본문 백틱 `0`, 깨진 `**` `False`, `&gt;` `False`, 프롬프트 카드 `6`, 6단계 원문 입력칸 `False`
  - 5가지 시나리오(①~⑤): 문서상 규칙 검토 결과 충돌 없음 (외부 AI 실실행 검증 미수행)

---

## 후속 작업 — `korean-editing-practice` 레이아웃 수정 및 왼쪽 메뉴 추천 아이콘 추가

- **변경 파일**:
  1. `pages/sections/ai-practice/korean-editing-practice.md`: 가상 초안 `<pre><code>` 1줄(552자) → 9줄(최대 114자)로 문장별 줄바꿈, 프롬프트 카드 뒤 소제목 8곳 `##` → `###`(`<h4>`) 통일
  2. `scripts/heading_lint_allowlist.json`: `ai-practice/korean-editing-practice/index.html`에 기존 실습 페이지와 동일한 `prompt-card-h2-before-h4` 항목 추가
  3. `data/navigation.json`: `ai-practice-korean-editing-practice`에 `"featured": true` 추가 (왼쪽 메뉴 추천 아이콘)
- **검증 결과 (단일 세션 보상 검증 / Self Compensatory PASS)**:
  - `python3 scripts/build.py`: 종료 코드 0 (304 pages, 235 assets, 304 routes)
  - `python3 scripts/audit_prompts.py --strict`: 종료 코드 0 (에러 0건, 경고 0건)
  - `python3 -m unittest tests/test_audit_prompts.py -q`: 14 tests `OK`

---

## 후속 작업 — `korean-editing-practice.md` 하단 링크 하이퍼링크 색상 복구 (방안 A)

- **변경 파일**: `pages/sections/ai-practice/korean-editing-practice.md` (`+3/-3`)
  - 하단 `실습 마무리: 바로 실전에 이어 쓰기` 3개 링크에서 `**` 제거 (`<a href="...">...</a>` 일반 하이퍼링크로 통일하여 하이퍼링크 색상 정상 적용)
- **검증 결과 (단일 세션 보상 검증 / Self Compensatory PASS)**:
  - `python3 scripts/build.py`: 종료 코드 0 (304 pages, 235 assets, 304 routes)
  - `python3 scripts/audit_prompts.py --strict`: 종료 코드 0 (에러 0건, 경고 0건)

---

## 후속 작업 — 전체 사이트 `[**링크**](경로)` 잔여 3개 파일 일반 링크 통일

- **변경 파일**:
  1. `pages/sections/ai-practice/reading-paper-notes.md` (472행)
  2. `pages/sections/ai-practice/deal-contract-check.md` (465~466행)
  3. `pages/sections/ai-practice/work-report-email.md` (439행)
- **검증 결과 (단일 세션 보상 검증 / Self Compensatory PASS)**:
  - `python3 scripts/build.py`: 종료 코드 0 (304 pages, 235 assets, 304 routes)
  - `python3 scripts/audit_prompts.py --strict`: 종료 코드 0 (에러 0건, 경고 0건)
  - `rg -n "\[\*\*[^\]]+\*\*\]\(" pages/`: 0건 확인

---

## 후속 작업 — `korean-editing-practice.md` 가상 초안 줄바꿈 폭 축소 (방안 1)

- **변경 파일**: `pages/sections/ai-practice/korean-editing-practice.md` (`+16/-7`)
  - 가상 초안 `<pre><code>` 원문 글자는 유지한 채 9줄(최대 114자) → 18줄(최대 51자)로 줄바꿈하여 가로 넘침 해소
- **검증 결과 (단일 세션 보상 검증 / Self Compensatory PASS)**:
  - `python3 scripts/build.py`: 종료 코드 0 (304 pages, 235 assets, 304 routes)
  - `python3 scripts/audit_prompts.py --strict`: 종료 코드 0 (에러 0건, 경고 0건)

---

## 후속 작업 — `korean-editing-practice.md` 2~6단계 프롬프트 블록 가독성 줄바꿈 정리

- **변경 파일**: `pages/sections/ai-practice/korean-editing-practice.md` (`+54/-23`)
  - 2~6단계 프롬프트 블록 내부의 200~320자 긴 규칙 문장을 하위 불릿(`- `)과 문장 단위 줄바꿈으로 정리 (모든 규칙·드롭다운·입력칸·예외 조항 100% 보존)
- **검증 결과 (단일 세션 보상 검증 / Self Compensatory PASS)**:
  - `python3 scripts/build.py`: 종료 코드 0 (304 pages, 235 assets, 304 routes)
  - `python3 scripts/audit_prompts.py --strict`: 종료 코드 0 (에러 0건, 경고 0건)

---

## 후속 작업 — `assets/css/site.css` `.practice-step-card pre code` 워드랩 적용 (고위험 Override 승인)

- **Override 기록**: 공통 스타일시트(`assets/css/site.css`) 수정으로 고위험(High) 작업에 해당하며, 사용자 명시적 승인("옵션2 한번 적용할래?") 하에 현재 모델로 단일 세션 보상 검증 수행
- **변경 파일**: `assets/css/site.css` (`+2/-0`, 2411~2419행)
  - `.practice-step-card pre code`에 `white-space: pre-wrap; overflow-wrap: anywhere;` 추가하여 일반 ` ```text ` 박스도 카드 너비에 맞춰 자동 줄바꿈되도록 개선 (`Core Prompt Layout Structure` 미변경)
- **검증 결과 (단일 세션 보상 검증 / Self Compensatory PASS)**:
  - `python3 scripts/build.py`: 종료 코드 0 (304 pages, 235 assets, 304 routes)
  - `python3 scripts/audit_prompts.py --strict`: 종료 코드 0 (에러 0건, 경고 0건)
  - `python3 -m unittest discover -s tests -p "test_*.py" -q`: 종료 코드 0 (`Ran 112 tests`, `OK (skipped=5)`)
