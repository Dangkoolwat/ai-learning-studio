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
