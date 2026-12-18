# AI와 함께 생각하기 · 출처 보강 작업 로그 (2026-12-18)

## 작업 개요
- **작업 위험도**: 고위험 (`core/lesson_references.py` 외부 URL 허용 목록 및 `assets/css/site.css` 공통 스타일 변경)
- **승인 상태**: 사용자 명시적 전체 진행 승인 확인 (`전체 진행하시오`)
- **검증 모드**: 단일 세션 보상 검증 (Self Compensatory Verification)

## 변경 내역
1. `core/lesson_references.py`
   - 허용 HTTPS URL을 기존 8건에서 12건으로 확장 (2차적 사고 Farnam Street `[5]`, 할머니의 작은 팬 일화 Snopes `[9]`, AI Sycophancy 논문 arXiv `[11]`, 성인 신체활동 CDC `[12]` 추가 및 기존 `[1]`~`[8]` 번호 재배열).
   - `REFERENCE` 정규식에서 두 자릿수 번호(`\[([1-9]|[1-9]\d+)\]`)를 지원하도록 수정하고 `render_reference`에 인덱스 범위 경계 검사(`0 <= index < len(URLS)`) 추가.
2. `pages/sections/thinking-with-ai.md`
   - 본문 안내 링크를 `[첫 수업에 참고한 게시물과 문헌 12건 보기](#references)`로 동기화.
   - `# 참고 자료 및 출처` 섹션에 4개 분류(`콘텐츠 기획 참고`, `이론적 배경 및 사고법 해설`, `사례 및 문제 해결 기법`, `AI 특성 및 건강·생활 참고`)로 `[1]`~`[12]` 문헌 수록.
3. `assets/css/site.css`
   - `.page-body .lesson-reference`의 `grid-template-columns`를 `2em`에서 `2.75em`으로 확장하여 두 자릿수 번호(`[10]`~`[12]`)와 본문 간 간격 확보.
4. `tests/test_page_renderers.py`
   - `test_reference_links_are_scoped_to_the_bibliography`에 `len(URLS) == 12`, 두 자릿수 번호(`[12]`) 정상 렌더링·`without_reference_tags` 검증 및 범위 초과(`[13]`, `[99]`) `BuildError` 차단 케이스 추가.

## 검증 결과
- `python3 scripts/build.py`: 통과 (136페이지, 77에셋, 136경로, `dist/` 반영 완료)
- `python3 scripts/audit_prompts.py`: 통과 (136개 마크다운, 67개 이미지)
- `python3 -m unittest discover -s tests`: 92건 실행, 89건 통과, 3건 스킵 (Playwright 미설치 환경)
- `git diff --check`: 통과 (종료 코드 0)
- `dist/thinking-with-ai/index.html` 대조: `[1]`~`[12]` 전체가 `class="reference-link"` + `target="_blank" rel="noopener noreferrer"`로 렌더링됨을 확인.
- **미확인 사항**:
  - `https://www.cdc.gov/physical-activity-basics/adding-adults/what-counts.html`은 웹 검색으로 내용·실존을 확인했으나, 자동 HTTP 클라이언트(`urllib`) 요청 시 봇 차단(HTTP 403)이 반환되므로 실제 브라우저 직접 접속 여부는 미확인.
  - 브라우저 실시간 화면 렌더링(다크/라이트·320px)은 본 세션에서 미실행.
  - 커밋·푸시·배포 없음.

## 추가 보강 · First Principles 번역 다양성 안내 (2026-12-18)
- **작업 위험도**: 중간 (`first-principles.md`, `first-principles-foundations.md` 본문 수정)
- **승인 상태**: 사용자 명시적 승인 확인 (`반영해줘.`)
- **변경 내역**:
  - `pages/sections/thinking-with-ai/first-principles.md`: 한국어로 제1원리 사고, 제1원칙 사고, 근본 원리 사고, 근본 사고, 본질 사고 등 다양하게 번역됨을 추가.
  - `pages/sections/thinking-with-ai/first-principles-foundations.md`: 다양한 한국어 번역 표기 및 수업 내 ‘제1원리 사고’ 통일 표기 보강.
- **검증 결과**: `python3 scripts/build.py`(136페이지), `python3 scripts/audit_prompts.py`(136개 문서·67개 이미지), `git diff --check` 통과 및 두 생성 HTML 확인. 커밋·푸시 없음.

## 추가 보강 · 출처 띠 상단 정렬 수정 (2026-12-18)
- **작업 위험도**: 고위험 (`assets/css/site.css` 공통 스타일 변경)
- **승인 상태**: 사용자 명시적 승인 확인 (`진행`)
- **검증 모드**: 단일 세션 보상 검증 (Self Compensatory Verification)
- **변경 내역**:
  - `assets/css/site.css`: `.prompt-item__source`의 `align-items`를 `center`에서 `flex-start`로 변경하고 `.prompt-item__source-label`에 `flex-shrink: 0`을 추가하여 여러 줄 출처에서도 `Source :` 라벨이 첫 줄 상단에 정렬되도록 수정.
- **검증 결과**: `python3 scripts/build.py`(136페이지), `python3 scripts/audit_prompts.py`(136개 문서·67개 이미지), `python3 -m unittest discover -s tests`(92건 실행, 89건 통과, 3건 스킵), `git diff --check` 통과 및 `dist/assets/css/site.css` 반영 확인. 브라우저 실시간 시각 스크린샷은 본 세션에서 미실행. 커밋·푸시 없음.

## 추가 보강 · 대메뉴 및 홈 섹션 순서 조정 (2026-12-18)
- **작업 위험도**: 고위험 (`data/navigation.json` 전체 페이지 공통 사이드바 순서 변경)
- **승인 상태**: 사용자 명시적 승인 확인 (`진행하라`)
- **검증 모드**: 단일 세션 보상 검증 (Self Compensatory Verification)
- **변경 내역**:
  - `data/navigation.json`: `thinking-with-ai`를 6번(`order: 6`), `image-ai`를 7번(`order: 7`)으로 순서 교체.
  - `pages/index.md`: '어디서 시작하면 좋나요?' 목록에서 `AI와 함께 생각하기`를 6번(`AI 도우미` 아래, `이미지 AI` 위)으로 이동해 사이드바 순서와 일치시킴.
- **검증 결과**: `python3 scripts/build.py`(136페이지), `python3 scripts/audit_prompts.py`(136개 문서·67개 이미지), `python3 -m unittest discover -s tests`(92건 실행, 89건 통과, 3건 스킵), `git diff --check` 통과 및 `dist/index.html` 사이드바·홈 목록 순서 확인. 커밋·푸시 없음.

## 추가 보강 · 상세 22개 출처 문구 간결화 (2026-12-18)
- **작업 위험도**: 중간 (`pages/sections/thinking-with-ai/first-principles-*.md` 22개 `source:` 문구 수정)
- **승인 상태**: 사용자 명시적 승인 확인 (`진행`)
- **변경 내역**:
  - 상세 22개 마크다운 파일의 `source:` 끝부분 `재구성했습니다.`를 `재구성`으로 일괄 단축.
- **검증 결과**: `python3 scripts/build.py`(136페이지), `python3 scripts/audit_prompts.py`(136개 문서·67개 이미지), `git diff --check` 통과 및 22개 생성 HTML의 `.prompt-item__source` 문구 확인. 커밋·푸시 없음.

## 추가 작업 · Farnam Street 기반 「프롬프트 한 스푼」 4종 추가 (2026-12-18)
- **작업 위험도**: 고위험 (`data/navigation.json`, `data/page-registry.json` 신규 경로 4건 등록)
- **승인 상태**: 사용자 명시적 승인 확인 (`전부 진행해줘`)
- **검증 모드**: 단일 세션 보상 검증 (Self Compensatory Verification)
- **추가 페이지 (4종)**:
  - `pages/sections/prompt-snippets/hanlons-razor.md` (`/prompt-snippets/hanlons-razor/`)
  - `pages/sections/prompt-snippets/steelman.md` (`/prompt-snippets/steelman/`)
  - `pages/sections/prompt-snippets/thought-experiment.md` (`/prompt-snippets/thought-experiment/`)
  - `pages/sections/prompt-snippets/decision-journal.md` (`/prompt-snippets/decision-journal/`, `featured: true` 및 `worksheet` 복사 양식 포함)
  - `pages/sections/prompt-snippets.md`, `data/navigation.json`, `data/page-registry.json` 동기화
- **검증 결과**: `python3 scripts/build.py`(140페이지, 77에셋), `python3 scripts/audit_prompts.py`(140개 문서·67개 이미지), `python3 -m unittest discover -s tests`(92건 실행, 89건 통과, 3건 스킵), `git diff --check` 통과. 4개 생성 HTML에서 `step-flow-arrow` 0건, 독립 `prompt-item__source` 각 1건, 인라인 콤보/자유입력 칩(`.itc`) 및 `decision-journal` `data-worksheet` 정상 렌더링 확인. 브라우저 실시간 렌더링 및 외부 AI 응답은 미실행. 커밋·푸시 없음.

## 후속 보완 · 프롬프트 한 스푼 4종 정확성 및 모바일 자유 입력 칩 CSS 수정 (2026-12-18)
- **작업 위험도**: PART A 중간(마크다운 4종), PART B 고위험(`assets/css/site.css` 공통 자유 입력 드롭다운 `.itc-dropdown--text` 수정)
- **승인 상태**: 사용자 명시적 승인 확인 (`모두 진행하고 작업결과에 대한 피드백을 받기 위한 프롬프트 작성하라`)
- **검증 모드**: 단일 세션 보상 검증 (Self Compensatory Verification)
- **변경 내역**:
  - `pages/sections/prompt-snippets/steelman.md`: A-1(예제 1 핵심 결론 `주 5일 대면 근무 유지` 보존, 실제 주장 vs 추론 보완 구분), A-4(한 줄 프롬프트 내 입장 미제시 시 선질문), A-7(계보 완화), A-8(과도한 동조 완화 표현).
  - `pages/sections/prompt-snippets/thought-experiment.md`: A-2(무지의 베일 핵심 조건 우선 적용 + 최악 위치 점검 구분, 사고 실험 정의 보완), A-5(근거 없는 3주 예측 제거 → 1건당 10분 가정·50명 주 500분 계산으로 병목 도출).
  - `pages/sections/prompt-snippets/hanlons-razor.md`: A-3(임의 반복 횟수 기준 제거 → 피해 심각성·반복 여부·실제 영향·상대 반응 기준 및 단회 심각 피해 즉시 대응 안내).
  - `pages/sections/prompt-snippets/decision-journal.md`: A-6(6요소-7항목 연결 문장 및 대표 코치 7항목 독립 완성), A-7(Kahneman/Farnam Street/Annie Duke 출처 귀속 분리), A-8(확신도 70% 평가 시 다수 예측 기록 필요성 명시).
  - `assets/css/site.css`: `.itc-dropdown--text`에 `box-sizing: border-box; min-width: min(480px, calc(100vw - 16px)); max-width: calc(100vw - 16px);` 적용, `.itc-dropdown__textarea`에 `width: min(480px, calc(100vw - 46px)); min-width: min(340px, 100%); max-width: 100%;` 적용, `.itc-dropdown--text .itc-dropdown__input-wrap` 패딩 제거 및 하단 액션 바 줄바꿈/`적용` 버튼 `flex-shrink: 0` 보강 (`!important`·`overflow: hidden` 미사용).
- **검증 결과**:
  - `python3 scripts/build.py`: 통과 (140페이지, 77에셋, 140경로)
  - `python3 scripts/build.py --check`: 통과
  - `python3 scripts/audit_prompts.py`: 통과 (140개 문서, 67개 이미지)
  - `python3 -m unittest discover -s tests`: 92건 실행, 89건 통과, 3건 스킵 (Playwright 미설치)
  - `git diff --check`: 통과
  - 미추적 마크다운 4종(공백·CRLF·em dash·외부 URL 0건) 및 `dist/` HTML/CSS 대조 통과.
  - **미확인 사항**: 본 환경에서 Chrome 원격 디버깅 포트(`DevToolsActivePort`) 미연결 및 로컬 `playwright` 미설치로 실제 브라우저 화면(320/375/390/768/1280px `getBoundingClientRect`·클릭·스크린샷·라이트/다크 모드)은 미확인(`BLOCKED`). 커밋·푸시 없음.
