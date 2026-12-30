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
