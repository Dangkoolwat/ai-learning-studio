# 작업 진행 로그 (2026-12-24 · Gemini Neon)

## 작업 개요
- **요청**: `pages/sections/thinking-with-ai/mental-models.md`의 찰리 멍거 소개 섹션(`# 찰리 멍거는 누구인가요?`)을 더 자세하고 자연스러운 한국어로 보강 (`수업` 표현 제거, 영어식 대명사·번역투·AI 문체 제거).
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료

## 변경 내역
- `pages/sections/thinking-with-ai/mental-models.md` (`# 찰리 멍거는 누구인가요?` 섹션만 수정, `+9 -5`):
  - 투자자 이력 소개에서 '중요한 순간에 덜 틀리는 생각의 기술' 중심으로 시선 전환
  - 변호사 출발, "다리가 달린 책" 독서 습관, 여러 학문 원리 통합, 심리학 정규 강의 없이 실전 사례를 모아 〈인간 오판의 심리학(The Psychology of Human Misjudgment)〉을 남긴 맥락 보강
  - 핵심 인용문 아래 일상 선택 해설 문장 추가 및 `수업` 표현 제거 (소개 글 톤 정리)
  - `그가`/`그는`/`그를`, 수동태 번역투, 형식명사 도입, 불필요한 볼드 제거 (`humanize-korean` 및 `docs/prompt-page-guidelines.md` 준수)
  - Frontmatter(`registry_id`, `title`, `description`, `type`, `source`) 및 나머지 섹션 무변경 보존

## 검증 결과
- **상태**: PASS
- **검증 모드**: 독립 상위 검증 (Independent Higher-Tier, 검증 서브에이전트 ID: `93a3ba0b-38ad-4601-bf61-512172448a2a`) + 로컬 실행 검증
- **작업 트리 Ref**: `afcefe7` (`main...origin/main`)
- **실행 검증 증적 (로컬 `uv` Python `3.12.13`)**:
  - `scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `scripts/build.py --check`: Exit code `0`
  - `scripts/audit_prompts.py --strict`: Exit code `0` (`156 markdown pages`, `76 image assets` 통과)
  - `python3.12 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests in 3.817s, OK (skipped=3)`)
- **독립 검증 확인 내용**:
  - 요구사항 구현 여부: Yes (`수업` 0회, 영어식 대명사 0회, 원어 병기 보존, 불필요 볼드 제거)
  - 렌더링 및 무결성: Yes (`dist/thinking-with-ai/mental-models/index.html` 본문 7개 `<p>` 단락 및 하단 독립 `.prompt-item__source` 정상 렌더링 확인)
  - 무단 변경 부재: Yes (`mental-models.md` 지정 섹션 외 소스 변경 없음)
- **발견 문제**: 없음

---

## 후속 작업 · 프롬프트 한 스푼 보충 소개 [1/7] 안전마진 (`margin-of-safety.md`)
- **요청**: `pages/sections/prompt-snippets/margin-of-safety.md` 최상단에 공학 안전계수·벤저민 그레이엄(1929 대공황, 《현명한 투자자》)·워런 버핏 & 찰리 멍거의 다리 비유를 담은 자연스러운 소개 카드 추가 및 중간 중복 문단 축약.
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-snippets/margin-of-safety.md` (`+13 -1`): 최상단 독립 카드(`## ‘안전마진’은 어디서 나온 말인가요?`) 추가, `## 🗺️ 안전마진 3단계 점검`의 중복 3줄 소개를 2문장 연결 문장으로 정리. Frontmatter·프롬프트·예제 무변경.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `c12538ff-01f2-4570-a4f4-53cc2ed5b2c4` + 로컬 Python `3.12.13` 실행 검증)
  - `scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `scripts/build.py --check`: Exit code `0`
  - `scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3.12 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/prompt-snippets/margin-of-safety/index.html`: 최상단 `.practice-step-card` 분리 렌더링 및 하단 독립 `.prompt-item__source` 정상 확인

---

## 후속 작업 · 프롬프트 한 스푼 보충 소개 [2/7] 망치를 든 사람 (`hammer-bias.md`)
- **요청**: `pages/sections/prompt-snippets/hammer-bias.md` 최상단에 공구함 비유·에이브러햄 매슬로(《과학의 심리학》, 1966)·찰리 멍거(1994 USC 강연)·전문가 편향 사례를 담은 자연스러운 소개 카드 추가 및 중간 중복 문단 축약.
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-snippets/hammer-bias.md` (`+13 -1`): 최상단 독립 카드(`## ‘망치를 든 사람’은 무슨 뜻인가요?`) 추가, `## 🗺️ 망치를 든 사람 3단계 점검`의 중복 3줄 소개를 2문장 연결 문장으로 정리. Frontmatter·프롬프트·예제 무변경.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `b2a6151f-7877-4389-8aa3-58f7929c392c` + 로컬 Python `3.12.13` 실행 검증)
  - `scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `scripts/build.py --check`: Exit code `0`
  - `scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3.12 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/prompt-snippets/hammer-bias/index.html`: 최상단 `.practice-step-card` 분리 렌더링 및 하단 독립 `.prompt-item__source` 정상 확인

---

## 후속 작업 · 프롬프트 한 스푼 보충 소개 [3/7] 능력 범위 (`circle-of-competence.md`)
- **요청**: `pages/sections/prompt-snippets/circle-of-competence.md` 최상단에 수영 비유·워런 버핏(1996 주주서한)·테드 윌리엄스(《타격의 과학》, 1971)·찰리 멍거 3개 바구니를 담은 자연스러운 소개 카드 추가(`humanize-korean` 윤문 적용) 및 중간 중복 문단 축약.
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-snippets/circle-of-competence.md` (`+13 -1`): 최상단 독립 카드(`## ‘능력 범위’는 어디서 나온 말인가요?`) 추가, `## 🗺️ 능력 범위 3단계 점검`의 중복 3줄 소개를 2문장 연결 문장으로 정리. Frontmatter·프롬프트·예제 무변경.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `6a96000b-8066-4b0a-b244-dc52a4bb1ff8` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/prompt-snippets/circle-of-competence/index.html`: 최상단 `.practice-step-card` 분리 렌더링 및 하단 독립 `.prompt-item__source` 정상 확인

---

## 후속 작업 · 프롬프트 한 스푼 보충 소개 [4/7] 인센티브 분석 (`follow-incentives.md`)
- **요청**: `pages/sections/prompt-snippets/follow-incentives.md` 최상단에 성격 vs 규칙 도입·찰리 멍거(1995 하버드 강연)·페덱스 야간 분류팀 & 제록스 영업사원 일화·비금전 보상을 담은 자연스러운 소개 카드 추가(`humanize-korean` 윤문 적용) 및 중간 중복 문단 축약.
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-snippets/follow-incentives.md` (`+13 -1`): 최상단 독립 카드(`## ‘인센티브 분석’은 어디서 나온 말인가요?`) 추가, `## 🗺️ 인센티브 분석 3단계`의 중복 페덱스 3줄 소개를 2문장 연결 문장으로 정리. Frontmatter·프롬프트·예제 무변경.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `c5f1a018-df7d-4cdc-ba15-987fad9f7349` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/prompt-snippets/follow-incentives/index.html`: 최상단 `.practice-step-card` 분리 렌더링 및 하단 독립 `.prompt-item__source` 정상 확인

---

## 후속 작업 · 프롬프트 한 스푼 보충 소개 [5/7] 마감에서 거꾸로 계획하기 (`backward-planning.md`)
- **요청**: `pages/sections/prompt-snippets/backward-planning.md` 최상단에 아침 9시 약속 역산 비유·박주영 외(2017, 《심리과학》) 연구·사이트 운영자의 10% 여유(안전마진) 일화를 담은 자연스러운 소개 카드 추가(`humanize-korean` 윤문 적용).
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-snippets/backward-planning.md` (`+12 -0`): 최상단 독립 카드(`## ‘역방향 계획’은 왜 효과가 좋을까요?`) 추가. Frontmatter·프롬프트·예제·하단 섹션 무변경.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `9cf31939-424f-4b46-a604-63c1479f25ce` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/prompt-snippets/backward-planning/index.html`: 최상단 `.practice-step-card` 분리 렌더링 및 하단 독립 `.prompt-item__source` 정상 확인
- **추가 보강 (`backward-planning.md` 15행, 사용자 요청 반영)**: 운영자 10% 여유(안전마진) 문장에 “업무 일정과 마감 기한을 조율할 때도” 내용 추가, `python3 scripts/build.py`, `scripts/build.py --check`, `scripts/audit_prompts.py --strict` 모두 Exit code `0` 재검증 완료 (단일 세션 보상 검증 · Self Compensatory).

---

## 후속 작업 · 프롬프트 한 스푼 보충 소개 [6/7] 사실·추측·질문으로 나누기 (`facts-and-assumptions.md`)
- **요청**: `pages/sections/prompt-snippets/facts-and-assumptions.md` 최상단에 내 문제일수록 사실·추측 구분이 어려운 이유 공감, 회의 중 동료 휴대폰 장면, 크리스 아지리스(1970) '추론의 사다리' & 피터 센게 《다섯 번째 규율》 시리즈, 제3자(AI) 시선 활용을 담은 자연스러운 소개 카드 추가(`humanize-korean` 윤문 적용).
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-snippets/facts-and-assumptions.md` (`+12 -0`): 최상단 독립 카드(`## 사실과 추측을 나누는 일이 왜 이렇게 어려울까요?`) 추가. Frontmatter·프롬프트·예제·하단 섹션 무변경.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `82840589-5328-4081-85c0-3d143dedd77b` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/prompt-snippets/facts-and-assumptions/index.html`: 최상단 `.practice-step-card` 분리 렌더링 및 하단 독립 `.prompt-item__source` 정상 확인

---

## 후속 작업 · 프롬프트 한 스푼 보충 소개 [7/7] 선택할 때 무엇을 포기해야 하는지 확인 (`evaluate-tradeoff.md`)
- **요청**: `pages/sections/prompt-snippets/evaluate-tradeoff.md` 최상단에 주말 공연·전시회 공짜 티켓과 결정 장애 비유, 프리드리히 폰 비저(1914)의 트레이드오프·기회비용, 밀턴 프리드먼의 “세상에 공짜 점심은 없다”와 미국 술집 일화를 담은 자연스러운 소개 카드 추가(`humanize-korean` 윤문 적용).
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-snippets/evaluate-tradeoff.md` (`+14 -0`): 최상단 독립 카드(`## ‘트레이드오프’와 ‘기회비용’은 무슨 뜻인가요?`) 추가. Frontmatter·프롬프트·하단 섹션 무변경.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `6996593b-b9d3-455b-b0e3-328456e25a5a` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/prompt-snippets/evaluate-tradeoff/index.html`: 최상단 `.practice-step-card` 분리 렌더링 및 하단 독립 `.prompt-item__source` 정상 확인
