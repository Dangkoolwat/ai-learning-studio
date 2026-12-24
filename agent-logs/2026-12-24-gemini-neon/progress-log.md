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

---

## 후속 작업 · 프롬프트 한 스푼 보충 소개 [그룹 2 · 1/24] 설명 수준 바꾸기 (`change-level.md`)
- **요청**: `pages/sections/prompt-snippets/change-level.md` 상단 3줄 불릿 카드를 파인만 아버지의 새 이름 일화(`~말해 주었다고 합니다`), 칼텍 1학년 일화, 레딧 ELI5/ELI15 유래를 담은 담백한 사실 중심 소개 카드로 교체(`humanize-korean` 윤문 적용) 및 하단 중복 2줄 문단 정리.
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-snippets/change-level.md` (`+8 -6`): 최상단 독립 카드(`## ‘파인만 기법’과 ‘ELI5’는 어디서 나온 말인가요?`) 교체 및 `---` 직후 중복 파인만 2줄 문단 제거. Frontmatter·5단계 설명·프롬프트·하단 섹션 무변경.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `dbedb044-5990-4cee-a09f-312d225cda8f` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/prompt-snippets/change-level/index.html`: 최상단 `.practice-step-card` 분리 렌더링 및 하단 독립 `.prompt-item__source` 정상 확인

---

## 후속 작업 · 프롬프트 한 스푼 보충 소개 [그룹 2 · 2/24] 파레토 80/20 (`pareto-priority.md`)
- **요청**: `pages/sections/prompt-snippets/pareto-priority.md` 상단 3줄 불릿 카드를 10가지 할 일을 같은 중요도로 다루는 문제, 빌프레도 파레토(1896 토지 통계·완두콩 꼬투리 일화), 조셉 주란(1940년대 명명·1974년 비화)을 담은 담백한 사실 중심 소개 카드로 교체(`humanize-korean` 윤문 적용).
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-snippets/pareto-priority.md` (`+8 -4`): 최상단 독립 카드(`## ‘파레토 법칙(80/20)’은 어디서 나온 말인가요?`) 교체. Frontmatter·프롬프트·예제·하단 섹션 무변경.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `bd1a752e-a0c1-443e-98f0-e3b1be732abb` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/prompt-snippets/pareto-priority/index.html`: 최상단 `.practice-step-card` 분리 렌더링 및 하단 독립 `.prompt-item__source` 정상 확인

---

## 후속 작업 · 프롬프트 한 스푼 보충 소개 [그룹 2 · 3/24] 아이젠하워 매트릭스 (`eisenhower-matrix.md`)
- **요청**: `pages/sections/prompt-snippets/eisenhower-matrix.md` 상단 3줄 불릿 카드를 일상 예시(타임 세일·단톡방·공과금·운동·쇼츠)와 드와이트 아이젠하워(1954 연설)·스티븐 코비(1989 《성공하는 사람들의 7가지 습관》) 배경을 담은 소개 카드로 교체(`humanize-korean` 윤문 적용), 중복 2문단 정리, `📌 상황별 실전 예제`에 일상생활 4사분면 예제 보강.
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-snippets/eisenhower-matrix.md` (`+17 -11`): 최상단 독립 카드(`## ‘아이젠하워 매트릭스’는 어디서 나온 말인가요?`) 교체, `## 🗺️ 아이젠하워 4사분면 한눈에 보기` 직전 중복 2문단 제거, `### 예제 1. 일상생활 할 일 4사분면 정리` 추가 및 기존 예제 `2~4`로 재번호. Frontmatter·프롬프트·하단 섹션 무변경.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `1b30382b-d510-4b90-b3e1-b71be6a80db2` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/prompt-snippets/eisenhower-matrix/index.html`: 최상단 `.practice-step-card` 분리 렌더링, 4개 예제·프롬프트, 하단 독립 `.prompt-item__source` 정상 확인

---

## 후속 작업 · 프롬프트 한 스푼 보충 소개 [그룹 2 · 4/24] 5 Whys (`five-whys.md`)
- **요청**: `pages/sections/prompt-snippets/five-whys.md` 상단 3줄 불릿 카드를 자전거 타이어 비유, 도요타 사키치·오노 다이이치(1978 《도요타 생산방식》 기계 멈춤·거름망 사례)를 담은 담백한 사실 중심 소개 카드로 교체(`humanize-korean` 윤문 적용) 및 중간 중복 2문단 정리.
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-snippets/five-whys.md` (`+8 -8`): 최상단 독립 카드(`## ‘5 Whys(파이브 와이즈)’는 어디서 나온 말인가요?`) 교체 및 `## 🗺️ 5 Whys 진행 원리` 직전 중복 2문단 제거. Frontmatter·프롬프트·예제·하단 섹션 무변경.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `35034c0a-f6c1-43d9-8a98-f3108b3fd8b5` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/prompt-snippets/five-whys/index.html`: 최상단 `.practice-step-card` 분리 렌더링 및 하단 독립 `.prompt-item__source` 정상 확인

---

## 후속 작업 · 프롬프트 한 스푼 보충 소개 [그룹 2 · 5/24] 사전 부검 (`pre-mortem.md`)
- **요청**: `pages/sections/prompt-snippets/pre-mortem.md` 상단 3줄 불릿 카드를 여행·행사 낙관 편향 도입, 게리 클라인(2007 HBR) 사전 부검 vs 사후 부검, 1989년 데버라 미첼 외 연구팀(실패 원인 30% 더 잘 탐지)을 담은 담백한 사실 중심 소개 카드로 교체(`humanize-korean` 윤문 적용) 및 하단 중복 2문단 정리.
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-snippets/pre-mortem.md` (`+8 -8`): 최상단 독립 카드(`## ‘사전 부검(Pre-Mortem)’은 어디서 나온 말인가요?`) 교체 및 `## 언제 사용하나요?` 하위 중복 2문단 제거. Frontmatter·프롬프트·하단 섹션 무변경.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `796a6f6a-6792-4254-abeb-5a4774f7fc18` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/prompt-snippets/pre-mortem/index.html`: 최상단 `.practice-step-card` 분리 렌더링 및 하단 독립 `.prompt-item__source` 정상 확인

---

## 후속 작업 · 프롬프트 한 스푼 보충 소개 [그룹 2 · 6/24] 인지 편향 (`detect-biases.md`)
- **요청**: `pages/sections/prompt-snippets/detect-biases.md` 상단 3줄 불릿 카드를 쇼핑몰 할인·인간관계 예시, 아모스 트버스키 & 대니얼 카너먼(1974 《사이언스》·2002 노벨 경제학상), 뇌의 지름길 습관, AI 편향(사람 글 학습 + 질문 전제에 끌리는 `앵커링·동조 현상`)을 담은 담백한 사실 중심 소개 카드로 교체(`humanize-korean` 윤문 적용).
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-snippets/detect-biases.md` (`+10 -4`): 최상단 독립 카드(`## ‘인지 편향(Cognitive Bias)’은 어디서 나온 말인가요?`) 교체. Frontmatter·프롬프트·하단 섹션 무변경.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `b790854b-3d81-4e3c-986a-53e078094479` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/prompt-snippets/detect-biases/index.html`: 최상단 `.practice-step-card` 분리 렌더링 및 하단 독립 `.prompt-item__source` 정상 확인

---

## 후속 작업 · 프롬프트 한 스푼 보충 소개 [그룹 2 · 7/24] 사고 실험 · 무지의 베일 (`thought-experiment.md`)
- **요청**: `pages/sections/prompt-snippets/thought-experiment.md` 상단 3줄 불릿 카드를 케이크 공평 나누기 비유, 머릿속 시뮬레이션 정의·16세 아인슈타인 일화, 존 롤스(1971 《정의론》) 무지의 베일을 대표 사고 실험으로 풀어낸 담백한 사실 중심 소개 카드로 교체(`humanize-korean` 윤문 적용) 및 중간 중복 1줄 정리.
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-snippets/thought-experiment.md` (`+9 -5`): 최상단 독립 카드(`## ‘사고 실험’과 ‘무지의 베일’은 어디서 나온 말인가요?`) 교체 및 `## 🗺️ 바로 써먹는 사고 실험 3가지 렌즈` 하단 1줄 단순화. Frontmatter·프롬프트·예제·하단 섹션 무변경.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `2a0992ba-c3be-4cea-9f69-ab843f63e61b` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/prompt-snippets/thought-experiment/index.html`: 최상단 `.practice-step-card` 분리 렌더링 및 하단 독립 `.prompt-item__source` 정상 확인

---

## 중간 체크포인트 (그룹 2 · 7/24 완료 · 남은 목록 및 문체 합의)
- **확정 문체 규칙**:
  - 어린 학생도 술술 읽히는 구체적 일상 예시로 시작, 기름기·과장·AI 문체 제거 (`humanize-korean` 사전 점검 필수)
  - 전해지는 역사·인물 일화는 사실 톤(`~했다고 합니다`, `~전해집니다`) 유지
  - `그가`/`그는`/`그를`/`그의`, `수업` 표현, 불필요한 볼드(`**`) 사용 금지
  - 첫 등장 시 원어 병기 유지 (`docs/prompt-page-guidelines.md`)
- **미커밋 완료분 (그룹 2 · 1~7번)**:
  1. `change-level.md` (파인만 기법 · ELI5)
  2. `pareto-priority.md` (파레토 80/20)
  3. `eisenhower-matrix.md` (아이젠하워 매트릭스 + 일상 4사분면 예제 보강)
  4. `five-whys.md` (5 Whys)
  5. `pre-mortem.md` (사전 부검)
  6. `detect-biases.md` (인지 편향 + AI 앵커링·동조 현상)
  7. `thought-experiment.md` (사고 실험 · 무지의 베일)
- **남은 작업 목록 (그룹 2 · 8~24번, 총 17개)**:
  - 인물·역사형 잔여 4개: `08. listen-opposing.md` (악마의 변호인), `09. scqa-framework.md` (SCQA), `10. pasona-persuasion.md` (파소나 법칙), `11. kpt-retrospective.md` (KPT 회고)
  - 용어·현장형 13개: `12. lollapalooza-check.md`, `13. hanlons-razor.md`, `14. steelman.md`, `15. audit-assumptions.md`, `16. second-order-effect.md`, `17. scamper.md`, `18. elevator-pitch.md`, `19. prep-framework.md`, `20. bab-storytelling.md`, `21. star-framework.md`, `22. sbi-feedback.md`, `23. decision-journal.md`, `24. reduce-hallucination.md`

---

## 후속 작업 · 프롬프트 한 스푼 보충 소개 [그룹 2 · 8/24] 악마의 변호인 (`listen-opposing.md`)
- **요청**: `pages/sections/prompt-snippets/listen-opposing.md` 상단 3줄 불릿 카드를 회의·AI 맞장구 도입, 1587년 가톨릭 교회 공식 직책(‘악마의 변호인’), 1986년 데이비드 슈바이거 등 경영학 연구를 담은 담백한 사실 중심 소개 카드로 교체(`humanize-korean` 윤문 적용).
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-snippets/listen-opposing.md` (`+8 -4`): 최상단 독립 카드(`## ‘악마의 변호인(Devil’s Advocate)’은 어디서 나온 말인가요?`) 교체. Frontmatter·프롬프트·하단 섹션 무변경.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `a1b7b0bc-5c83-4164-baa6-d9bf4fd17fa5` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/prompt-snippets/listen-opposing/index.html`: 최상단 `.practice-step-card` 분리 렌더링 및 하단 독립 `.prompt-item__source` 정상 확인

---

## 후속 작업 · 프롬프트 한 스푼 보충 소개 [그룹 2 · 9/24] SCQA 프레임워크 (`scqa-framework.md`)
- **요청**: `pages/sections/prompt-snippets/scqa-framework.md` 상단 3줄 불릿 카드를 기획·발표 도입부 고민, 바바라 민토(1963 맥킨지 첫 여성 컨설턴트·1966 런던 사무소·1970년대 《논리의 기술》), SCQ/SCQA 4단계 설명을 담은 담백한 사실 중심 소개 카드로 교체(`humanize-korean` 윤문 적용) 및 중간 중복 2문단 정리.
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-snippets/scqa-framework.md` (`+7 -7`): 최상단 독립 카드(`## ‘SCQA 프레임워크’는 어디서 나온 말인가요?`) 교체 및 `## 🗺️ SCQA 4단계 한눈에 보기` 직전 중복 2문단 제거. Frontmatter·프롬프트·예제·하단 섹션 무변경.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `d5f7327c-dc15-43b8-bebb-323327a31a55` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/prompt-snippets/scqa-framework/index.html`: 최상단 `.practice-step-card` 분리 렌더링 및 하단 독립 `.prompt-item__source` 정상 확인

---

## 후속 작업 · 프롬프트 한 스푼 보충 소개 [그룹 2 · 10/24] 파소나 법칙 (`pasona-persuasion.md`)
- **요청**: `pages/sections/prompt-snippets/pasona-persuasion.md` 상단 3줄 불릿 카드를 행사 안내문·모집글 공감 도입(`신청이 안 될 때가 흔합니다`), 간다 마사노리(1990년대 후반 5단계 → 2016 《돈이 되는 말의 법칙》 6단계 신 PASONA) 배경을 담은 담백한 사실 중심 소개 카드로 교체(`humanize-korean` 윤문 적용) 및 중간 중복 2문단 정리.
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-snippets/pasona-persuasion.md` (`+7 -7`): 최상단 독립 카드(`## ‘파소나(PASONA) 법칙’은 어디서 나온 말인가요?`) 교체 및 `## 🔄 구 PASONA에서 신 PASONA로 바뀐 이유` 직전 중복 2문단 제거. Frontmatter·프롬프트·예제·하단 섹션 무변경.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `2e2887a8-25ea-4ec7-8345-865cffe9e0fb` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/prompt-snippets/pasona-persuasion/index.html`: 최상단 `.practice-step-card` 분리 렌더링 및 하단 독립 `.prompt-item__source` 정상 확인

---

## 후속 작업 · 프롬프트 한 스푼 보충 소개 [그룹 2 · 11/24] KPT 회고 (`kpt-retrospective.md`)
- **요청**: `pages/sections/prompt-snippets/kpt-retrospective.md` 상단 3줄 불릿 카드를 막연한 반성문 vs 회고 도입, 알리스테어 콕번(2001) & 아마노 마사루(2006) KPT 유래, Keep/Problem/Try·‘만약–그러면’ 대안을 담은 담백한 사실 중심 소개 카드로 교체(`humanize-korean` 윤문 적용) 및 중간 중복 2문단 정리.
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-snippets/kpt-retrospective.md` (`+8 -8`): 최상단 독립 카드(`## ‘KPT 회고’는 어디서 나온 말인가요?`) 교체 및 `## 🗺️ KPT 3단계 한눈에 보기` 직전 중복 2문단 제거. Frontmatter·프롬프트·예제·하단 섹션 무변경.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `104fee96-927c-469e-b82b-3ac069060cc8` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/prompt-snippets/kpt-retrospective/index.html`: 최상단 `.practice-step-card` 분리 렌더링 및 하단 독립 `.prompt-item__source` 정상 확인

## 중간 체크포인트 (그룹 2 · 11/24 완료 · 인물·역사형 11종 완료)
- **미커밋 완료분 (그룹 2 · 8~11번)**: `listen-opposing.md`, `scqa-framework.md`, `pasona-persuasion.md`, `kpt-retrospective.md`
- **남은 작업 목록 (그룹 2 · 용어·현장형 13개, 12~24번)**:
  - `12. lollapalooza-check.md` (롤라팔루자), `13. hanlons-razor.md` (한론의 면도날), `14. steelman.md` (강철인간 논증), `15. audit-assumptions.md` (제1원리 사고법), `16. second-order-effect.md` (2차적 사고), `17. scamper.md` (SCAMPER), `18. elevator-pitch.md` (엘리베이터 피치), `19. prep-framework.md` (PREP), `20. bab-storytelling.md` (BAB), `21. star-framework.md` (STAR), `22. sbi-feedback.md` (SBI 피드백), `23. decision-journal.md` (의사결정 일지 · 사후 확신 편향), `24. reduce-hallucination.md` (할루시네이션)

---

## 후속 작업 · 프롬프트 한 스푼 보충 소개 [그룹 2 · 12/24] 롤라팔루자 점검 (`lollapalooza-check.md`)
- **요청**: `pages/sections/prompt-snippets/lollapalooza-check.md` 상단 3줄 불릿 카드를 마감·군중·유명인 중첩 도입, 19세기 말 미국 속어·시카고 축제·찰리 멍거(1995 하버드 로스쿨 강연) 명명, 공개 경매장 사례를 담은 담백한 사실 중심 소개 카드로 교체(`humanize-korean` 윤문 적용) 및 중간 중복 문단 축약.
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-snippets/lollapalooza-check.md` (`+9 -5`): 최상단 독립 카드(`## ‘롤라팔루자(Lollapalooza)’는 어디서 나온 말인가요?`) 교체 및 `## 🗺️ 롤라팔루자 점검 3단계` 중복 문단을 2문장 연결 문장으로 정리. Frontmatter·프롬프트·예제·하단 섹션 무변경.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `47e594f0-d29b-47c6-a7a1-78265b5604c0` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/prompt-snippets/lollapalooza-check/index.html`: 최상단 `.practice-step-card` 분리 렌더링 및 하단 독립 `.prompt-item__source` 정상 확인

---

## 후속 작업 · 프롬프트 한 스푼 보충 소개 [그룹 2 · 13/24] 한론의 면도날 (`hanlons-razor.md`)
- **요청**: `pages/sections/prompt-snippets/hanlons-razor.md` 상단 3줄 불릿 카드를 답장 지연·문서 누락 일상 오해 도입, 1980년 로버트 한론(《머피의 법칙 2권》)·1941년 로버트 하인라인, 철학 용어 ‘면도날(오컴의 면도날)’ 의미를 담은 담백한 사실 중심 소개 카드로 교체(`humanize-korean` 윤문 적용) 및 중간 중복 문단 축약.
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-snippets/hanlons-razor.md` (`+9 -5`): 최상단 독립 카드(`## ‘한론의 면도날(Hanlon’s Razor)’은 어디서 나온 말인가요?`) 교체 및 `## 🗺️ 한론의 면도날 3단계` 중복 문단을 2문장 연결 문장으로 정리. Frontmatter·프롬프트·예제·하단 섹션 무변경.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `9294e1fe-3472-4a99-bd08-e18738be0790` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/prompt-snippets/hanlons-razor/index.html`: 최상단 `.practice-step-card` 분리 렌더링 및 하단 독립 `.prompt-item__source` 정상 확인

---

## 후속 작업 · 프롬프트 한 스푼 보충 소개 [그룹 2 · 14/24] 강철인간 논증 (`steelman.md`)
- **요청**: `pages/sections/prompt-snippets/steelman.md` 상단 3줄 불릿 카드를 허수아비 때리기(정신승리 대비), 강철인간 논증, 철학의 자비의 원리·2010년대 초 온라인 토론 유래를 담은 담백한 사실 중심 소개 카드로 교체(`humanize-korean` 윤문 적용) 및 중간 중복 문단 축약.
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-snippets/steelman.md` (`+9 -5`): 최상단 독립 카드(`## ‘강철인간 논증(Steelmanning)’은 어디서 나온 말인가요?`) 교체 및 `## 🗺️ 허수아비(Strawman) vs 강철인간(Steelman)` 중복 2줄을 1문장으로 정리. Frontmatter·비교 표·프롬프트·예제·하단 섹션 무변경.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `c54602c7-b249-48fa-a121-de5333c6e7fd` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/prompt-snippets/steelman/index.html`: 최상단 `.practice-step-card` 분리 렌더링 및 하단 독립 `.prompt-item__source` 정상 확인

## 중간 체크포인트 (그룹 2 · 14/24 완료 · 남은 10개)
- **커밋 완료분 (그룹 2 · 12~14번, `0d11156`)**: `lollapalooza-check.md`, `hanlons-razor.md`, `steelman.md`

---

## 후속 작업 · 프롬프트 한 스푼 보충 소개 [그룹 2 · 15/24] 제1원리 사고법 (`audit-assumptions.md`)
- **요청**: `pages/sections/prompt-snippets/audit-assumptions.md` 상단 3줄 불릿 카드를 유추(남의 방식 따라 하기) 대비, 아리스토텔레스 정의, 일론 머스크 배터리 일화를 담은 담백한 사실 중심 소개 카드로 교체(`humanize-korean` 윤문 적용) 및 기존 `/thinking-with-ai/first-principles/` 링크 보존.
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-snippets/audit-assumptions.md` (`+11 -5`): 최상단 독립 카드(`## ‘제1원리 사고법(First Principles Thinking)’은 어디서 나온 말인가요?`) 교체. Frontmatter·프롬프트·하단 섹션 무변경.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `9b478741-f43a-4f20-8c8a-629adb130117` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/prompt-snippets/audit-assumptions/index.html`: 최상단 `.practice-step-card` 분리 렌더링 및 하단 독립 `.prompt-item__source` 정상 확인

## 후속 작업 · 프롬프트 한 스푼 보충 소개 [그룹 2 · 16/24] 2차적 사고 (`second-order-effect.md`)
- **요청**: `pages/sections/prompt-snippets/second-order-effect.md` 상단 3줄 불릿 카드를 시험 전날 밤샘 공부 예시, 하워드 막스(2011 《투자에 대한 생각》), 영국령 인도 델리 ‘코브라 효과’ 일화를 담은 담백한 사실 중심 소개 카드로 교체(`humanize-korean` 윤문 적용).
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-snippets/second-order-effect.md` (`+9 -5`): 최상단 독립 카드(`## ‘2차적 사고(Second-Order Thinking)’는 어디서 나온 말인가요?`) 교체. Frontmatter·프롬프트·하단 섹션 무변경.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `1bbd5919-bc21-4003-bf42-056900a02812` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/prompt-snippets/second-order-effect/index.html`: 최상단 `.practice-step-card` 분리 렌더링 및 하단 독립 `.prompt-item__source` 정상 확인

## 후속 작업 · 프롬프트 한 스푼 보충 소개 [그룹 2 · 17/24] SCAMPER (`scamper.md`)
- **요청**: `pages/sections/prompt-snippets/scamper.md` 상단 3줄 불릿 카드를 빈 종이 막막함·캐리어 바퀴·스마트폰 사례, 알렉스 오스본(1950년대 발상 질문 목록) & 밥 에벌리(1971 《SCAMPER》) 유래, 7가지 동작 풀이를 담은 담백한 사실 중심 소개 카드로 교체(`humanize-korean` 윤문 적용).
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-snippets/scamper.md` (`+9 -5`): 최상단 독립 카드(`## ‘SCAMPER(스캠퍼)’는 어디서 나온 말인가요?`) 교체. Frontmatter·프롬프트·예제·하단 섹션 무변경.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `a1120a47-1fce-4b4c-a3fa-c7da9457b3b3` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/prompt-snippets/scamper/index.html`: 최상단 `.practice-step-card` 분리 렌더링 및 하단 독립 `.prompt-item__source` 정상 확인

## 후속 작업 · 프롬프트 한 스푼 보충 소개 [그룹 2 · 18/24] 엘리베이터 피치 (`elevator-pitch.md`)
- **요청**: `pages/sections/prompt-snippets/elevator-pitch.md` 상단 3줄 불릿 카드를 배경 설명이 길어지는 일상 장면, 피치(Pitch) 어원·미국 할리우드/언론계에서 실리콘밸리로 퍼진 유래, 일반 요약과의 차이를 담은 담백한 사실 중심 소개 카드로 교체(`humanize-korean` 윤문 적용) 및 `## 언제 사용하나요?` 직전 중복 2문단 정리.
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-snippets/elevator-pitch.md` (`+11 -12`): 최상단 독립 카드(`## ‘엘리베이터 피치(Elevator Pitch)’는 어디서 나온 말인가요?`) 교체 및 `## 언제 사용하나요?` 직전 중복 2문단 제거. Frontmatter·프롬프트·하단 섹션 무변경.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `658ea3bb-5590-4d81-ade7-9f5c37c72ef0` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/prompt-snippets/elevator-pitch/index.html`: 최상단 `.practice-step-card` 분리 렌더링 및 하단 독립 `.prompt-item__source` 정상 확인

## 후속 작업 · 프롬프트 한 스푼 보충 소개 [그룹 2 · 19/24] PREP 법칙 (`prep-framework.md`)
- **요청**: `pages/sections/prompt-snippets/prep-framework.md` 상단 3줄 불릿 카드를 앞뒤 사정이 길어지는 일상 장면, 1924년 시작된 토스트마스터즈(Toastmasters International) 즉흥 말하기 훈련·1984년 회보 소개 배경, 두괄식 4단계 풀이를 담은 담백한 사실 중심 소개 카드로 교체(`humanize-korean` 윤문 적용) 및 `## 🗺️ PREP 4단계 한눈에 보기` 직전 중복 2문단 정리.
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-snippets/prep-framework.md` (`+11 -11`): 최상단 독립 카드(`## ‘PREP(프렙) 법칙’은 어디서 나온 말인가요?`) 교체 및 `## 🗺️ PREP 4단계 한눈에 보기` 직전 중복 2문단 제거. Frontmatter·4단계 요약·예제·프롬프트·하단 섹션 무변경.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `d23b0635-e9c0-4a1d-98c4-bfe176d60be3` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/prompt-snippets/prep-framework/index.html`: 최상단 `.practice-step-card` 분리 렌더링 및 하단 독립 `.prompt-item__source` 정상 확인

## 후속 작업 · 프롬프트 한 스푼 보충 소개 [그룹 2 · 20/24] BAB 법칙 (`bab-storytelling.md`)
- **요청**: `pages/sections/prompt-snippets/bab-storytelling.md` 상단 3줄 불릿 카드를 성과 자랑/과정 나열 고민(`눈에 잘 들어오지 않습니다` 사용자 피드백 반영), 카피라이팅·케반 리(Kevan Lee) 유래, ‘비포 앤 애프터’ 비유와 3단 구성을 담은 담백한 사실 중심 소개 카드로 교체(`humanize-korean` 윤문 적용) 및 `## 🗺️ BAB 3단계 한눈에 보기` 직전 중복 2문단 정리.
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-snippets/bab-storytelling.md` (`+11 -11`): 최상단 독립 카드(`## ‘BAB 법칙’은 어디서 나온 말인가요?`) 교체 및 `## 🗺️ BAB 3단계 한눈에 보기` 직전 중복 2문단 제거. Frontmatter·3단계 요약·예제·프롬프트·하단 섹션 무변경.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `a67b1204-4b0f-4d2c-86b7-643964ff218b` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/prompt-snippets/bab-storytelling/index.html`: 최상단 `.practice-step-card` 분리 렌더링 및 하단 독립 `.prompt-item__source` 정상 확인

## 후속 작업 · 프롬프트 한 스푼 보충 소개 [그룹 2 · 21/24] STAR 기법 (`star-framework.md`)
- **요청**: `pages/sections/prompt-snippets/star-framework.md` 상단 3줄 불릿 카드를 막연한 표현(“열심히 했습니다”) 한계, 1970년대 미국 행동면접·미국 노동부 면접 안내서 유래, 4단계 핵심(‘내가 한 행동’)을 담은 담백한 사실 중심 소개 카드로 교체(`humanize-korean` 윤문 적용) 및 `## 🗺️ STAR 4단계 한눈에 보기` 직전 중복 2문단 정리.
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-snippets/star-framework.md` (`+9 -9`): 최상단 독립 카드(`## ‘STAR(스타) 기법’은 어디서 나온 말인가요?`) 교체 및 `## 🗺️ STAR 4단계 한눈에 보기` 직전 중복 2문단 제거. Frontmatter·한 줄 프롬프트·4단계 요약·예제·프롬프트·하단 섹션 무변경.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `d1aef625-a14b-47ee-98a4-e4d2f67897d8` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/prompt-snippets/star-framework/index.html`: 최상단 `.practice-step-card` 분리 렌더링 및 하단 독립 `.prompt-item__source` 정상 확인

## 후속 작업 · 프롬프트 한 스푼 보충 소개 [그룹 2 · 22/24] SBI 피드백 공식 (`sbi-feedback.md`)
- **요청**: `pages/sections/prompt-snippets/sbi-feedback.md` 상단 3줄 불릿 카드를 공격적 표현으로 마음이 닫히는 일상 장면, 1970년 설립 미국 CCL(Center for Creative Leadership) 개발 배경, 상황·행동·영향 3단계(수정 요청 및 칭찬)를 담은 담백한 사실 중심 소개 카드로 교체(`humanize-korean` 윤문 적용) 및 `## 🗺️ SBI 3단계 한눈에 보기` 직전 중복 2문단 정리.
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-snippets/sbi-feedback.md` (`+9 -9`): 최상단 독립 카드(`## ‘SBI 피드백 공식’은 어디서 나온 말인가요?`) 교체 및 `## 🗺️ SBI 3단계 한눈에 보기` 직전 중복 2문단 제거. Frontmatter·한 줄 프롬프트·3단계 요약·예제·프롬프트·하단 섹션 무변경.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `2a02c625-89b5-4f6e-8c27-9231f3b8e515` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/prompt-snippets/sbi-feedback/index.html`: 최상단 `.practice-step-card` 분리 렌더링 및 하단 독립 `.prompt-item__source` 정상 확인

## 후속 작업 · 프롬프트 한 스푼 보충 소개 [그룹 2 · 23/24] 의사결정 일지 (`decision-journal.md`)
- **요청**: `pages/sections/prompt-snippets/decision-journal.md` 상단 3줄 불릿 카드를 경기·시험 뒤 기억이 바뀌는 일상 장면, 바루크 피쇼프(1975)·대니얼 카너먼(2011) 사후 확신 편향, 애니 듀크(2018 《Thinking in Bets》) 빨간불 비유, 피터 드러커·셰인 패리시 의사결정 일지 유래를 담은 담백한 사실 중심 소개 카드로 교체(`humanize-korean` 윤문 적용) 및 `## 🗺️ 의사결정 일지에 꼭 남길 6가지` 아래 중복 2문단 정리.
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-snippets/decision-journal.md` (`+9 -9`): 최상단 독립 카드(`## ‘사후 확신 편향’과 ‘의사결정 일지’는 어디서 나온 말인가요?`) 교체 및 `## 🗺️ 의사결정 일지에 꼭 남길 6가지` 바로 아래 중복 2문단 제거. Frontmatter·한 줄 프롬프트·6가지 목록·워크시트·예제·프롬프트·하단 섹션 무변경.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `64dc06b9-4344-4d61-b779-8c5dcb7619c1` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/prompt-snippets/decision-journal/index.html`: 최상단 `.practice-step-card` 분리 렌더링 및 하단 독립 `.prompt-item__source` 정상 확인

## 후속 작업 · 프롬프트 한 스푼 보충 소개 [그룹 2 · 24/24] 할루시네이션 줄이기 (`reduce-hallucination.md`)
- **요청**: `pages/sections/prompt-snippets/reduce-hallucination.md` 상단 3줄 불릿 카드를 AI가 없는 내용을 자신 있게 대답하는 일상 경험, ‘환각’ 어원·2010년대 후반 연구 유래, 2023년 케임브리지 사전 ‘올해의 단어’(`hallucinate`) 선정 및 미국 뉴욕 변호사 가짜 판례 제재 사건, 다음 단어 예측 원리를 담은 담백한 사실 중심 소개 카드로 교체(`humanize-korean` 윤문 적용) 및 `## 언제 사용하나요?` 첫 줄 중복 정의 정리.
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-snippets/reduce-hallucination.md` (`+9 -7`): 최상단 독립 카드(`## ‘할루시네이션(Hallucination)’은 어디서 나온 말인가요?`) 교체 및 `## 언제 사용하나요?` 첫 줄 중복 정의 제거. Frontmatter·주의 구간·프롬프트·하단 섹션 무변경.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `8d153a30-8cfb-4ee3-8e13-52af065e1894` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/prompt-snippets/reduce-hallucination/index.html`: 최상단 `.practice-step-card` 분리 렌더링 및 하단 독립 `.prompt-item__source` 정상 확인

## 최종 체크포인트 · 1번 그룹(7종) + 2번 그룹(24종) 총 31종 완주
- **완료 현황**:
  - 1번 그룹 (7/7 완료, `edd85ba` 커밋 완료)
  - 2번 그룹 1~7번 (7/24 완료, `fb5f69d` 커밋 완료)
  - 2번 그룹 8~11번 (4/24 완료, `f1fbf2b` 커밋 완료)
  - 2번 그룹 12~14번 (3/24 완료, `0d11156` 커밋 완료)
  - 2번 그룹 15~18번 (4/24 완료, `8e593db` 커밋 완료)
  - 2번 그룹 19~24번 (6/24 완료, 미커밋): `prep-framework.md`, `bab-storytelling.md`, `star-framework.md`, `sbi-feedback.md`, `decision-journal.md`, `reduce-hallucination.md`
- **다음 대기 사항**: 사용자 지시 시 19~24번 로컬 커밋 및(명시적 요청 시) 원격 `git push` 실행. -> `7e25eed` 커밋 및 `0eb9fcf..7e25eed` `origin/main` 푸시 완료.

---

## 후속 작업 · 홈 페이지 문의사항 문구 다듬기 (`pages/index.md`)
- **요청**: `pages/index.md` 하단 `## 문의사항` 문구를 부드럽고 자연스러운 톤(추천안 1번)으로 수정 후 커밋·푸시.
- **위험도**: 낮음 (단일 페이지 1줄 문구 수정)
- **승인 상태**: 사용자 명시적 승인 및 커밋·푸시 지시 확인
- **변경 내역**:
  - `pages/index.md` (`+1 -1`, L60): `사이트를 둘러보시다 궁금한 점이나 제안하고 싶은 내용이 있으면 [chingoo2@naver.com](mailto:chingoo2@naver.com)으로 편하게 보내 주세요.`로 교체.
- **검증 결과**: PASS
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/index.html:997`: 수정 문구 및 `mailto:` 링크 정상 렌더링 확인 (`e2a14c1` 커밋 및 `origin/main` 푸시 완료)

---

## 후속 작업 · 추가 보강 체크리스트 생성 및 [1-1] 경험을 나만의 자산으로 바꾸기 (`experience-to-asset.md`)
- **요청**: 사이트 전체 추가 보강 대장(`agent-logs/story-enrichment-checklist.md`) 신설 및 `pages/sections/prompt-snippets/experience-to-asset.md` 최상단 나발 라비칸트·고유 지식·레버리지 소개 카드 신설(`humanize-korean` 윤문 적용) 및 중복 6문단 정리.
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `agent-logs/story-enrichment-checklist.md` (신규): 1~4그룹 추가 보강 체크리스트 생성 및 1-1 완료 표시.
  - `pages/sections/prompt-snippets/experience-to-asset.md` (`+11 -12`): 최상단 독립 카드(`## ‘고유 지식’과 ‘레버리지’는 어디서 나온 말인가요?`) 신설 및 `## 언제 사용하나요?` 직전 기존 6문단 제거. Frontmatter·프롬프트 7종·권장 사용 흐름·팁·하단 참고 출처 무변경.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `85f03d49-4110-4451-b177-35b3ed700509` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/prompt-snippets/experience-to-asset/index.html`: 최상단 `.practice-step-card` 분리 렌더링 및 하단 독립 `.prompt-item__source` 정상 확인

---

## 후속 작업 · 추가 보강 [1-2] 1:1 Active Recall 학습 코치 (`active-recall-tutor.md`)
- **요청**: `pages/sections/ai-assistant/active-recall-tutor.md`의 `## 💡 왜 Active Recall 방식으로 공부할까요?` 카드를 형광펜 공부 착각 도입, 에빙하우스(1885) 망각곡선, 로디거·카피케(2006) 일주일 뒤 역전 실험, AI 코치 3가지 작동 방식을 담은 스토리 소개 카드로 교체(`humanize-korean` 윤문 적용).
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/ai-assistant/active-recall-tutor.md` (`+13 -10`): 두 번째 카드(`## ‘능동 회상(Active Recall)’은 어디서 나온 공부법인가요?`) 교체. Frontmatter·상단 제목 카드·서비스별 등록 가이드·프롬프트 조립기 필드 및 템플릿 무변경.
  - `agent-logs/story-enrichment-checklist.md`: `1-2` 완료(`[x]`) 표시.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `a984b75e-b8e1-443e-b5f1-b8c2759af651` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/ai-assistant/active-recall-tutor/index.html`: 변경된 `.practice-step-card` 분리 렌더링 및 하단 독립 `.prompt-item__source` 정상 확인

---

## 후속 작업 · 추가 보강 [1-3] 역할 부여하기 · Persona (`persona.md`)
- **요청**: `pages/sections/prompt-patterns/persona.md` 상단에 친구 vs 채용 담당자 일상 비교, 고대 로마 연극 가면(`Persona`)·`person` 어원, 칼 융 심리학·마케팅 활용, 2023년 밴더빌트대 줄스 화이트 논문 배경을 담은 독립 소개 카드 신설(`humanize-korean` 윤문 적용).
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-patterns/persona.md` (`+12 -0`): 최상단 독립 카드(`## ‘페르소나(Persona)’는 어디서 나온 말인가요?` + `---`) 신설. Frontmatter·`상황:` 카드·1~6단계 실습·해설·예제·프롬프트 무변경.
  - `agent-logs/story-enrichment-checklist.md`: `1-3` 완료(`[x]`) 표시.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `4be00e3c-c283-429f-89ec-216242f4ca01` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/prompt-patterns/persona/index.html`: 최상단 `.practice-step-card` 분리 렌더링 및 하단 독립 `.prompt-item__source` 정상 확인

---

## 후속 작업 · 추가 보강 [1-4] 역질문 유도하기 · Flipped Interaction (`flipped-interaction.md`)
- **요청**: `pages/sections/prompt-patterns/flipped-interaction.md` 상단에 병원 의사 문진 비유, 질문·답변 역할 뒤집기 원리, 2023년 밴더빌트대 줄스 화이트 논문 배경, 종료 기준의 중요성을 담은 독립 소개 카드 신설(`humanize-korean` 윤문 적용).
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-patterns/flipped-interaction.md` (`+12 -0`): 최상단 독립 카드(`## ‘역질문 유도하기(Flipped Interaction)’는 어디서 나온 말인가요?` + `---`) 신설. Frontmatter·`상황:` 카드·1~6단계 실습·해설·예제·하단 유사 용어 구분 카드 무변경.
  - `agent-logs/story-enrichment-checklist.md`: `1-4` 완료(`[x]`) 표시 — **추가 보강 1그룹(4/4) 완주**.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `74e17107-786c-43cf-a816-dacb7136374a` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/prompt-patterns/flipped-interaction/index.html`: 최상단 `.practice-step-card` 분리 렌더링 및 하단 독립 `.prompt-item__source` 정상 확인

---

## 후속 작업 · 추가 보강 [2-1] 팔레트 나이프 임파스토 유화 (`palette-knife-impasto.md`)
- **요청**: `pages/sections/image-ai/palette-knife-impasto.md` 상단 소개 카드와 꿀팁 카드 사이에 케이크 생크림 비유, 임파스토(‘반죽’·파스타) 어원, 렘브란트·반 고흐 유래, 팔레트 나이프(버터 바르듯) 설명을 담은 독립 스토리 카드 신설(`humanize-korean` 윤문 적용).
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/image-ai/palette-knife-impasto.md` (`+12 -0`): 소개 카드 아래·꿀팁 카드 위에 독립 카드(`## ‘임파스토(Impasto)’와 ‘팔레트 나이프’는 어디서 나온 말인가요?` + `---`) 신설. Frontmatter·미리보기·소개 카드·꿀팁 카드(`.practice-step-card--tips`)·프롬프트 본문 무변경.
  - `agent-logs/story-enrichment-checklist.md`: `2-1` 완료(`[x]`) 표시.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `497d5ceb-009a-481f-9486-ce474c5ff991` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/image-ai/palette-knife-impasto/index.html`: 신설 `.practice-step-card`, 꿀팁 `.practice-step-card--tips`, 최하단 독립 `.prompt-item__source` 모두 정상 확인

---

## 후속 작업 · 추가 보강 [2-2] 글자 조각 콜라주 만들기 (`paper-collage.md`)
- **요청**: `pages/sections/image-ai/paper-collage.md` 상단 소개 카드와 꿀팁 카드 사이에 어린 시절 색종이 기억, 프랑스어 ‘풀로 붙이다(coller)’ 어원, 1912년 피카소·브라크 현대 미술 전환점, 다다이즘 글자·사진 포스터 이야기를 담은 독립 스토리 카드 신설(`humanize-korean` 윤문 적용).
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/image-ai/paper-collage.md` (`+12 -0`): 소개 카드 아래·꿀팁 카드 위에 독립 카드(`## ‘콜라주(Collage)’는 어디서 나온 말인가요?` + `---`) 신설. Frontmatter·미리보기·소개 카드·꿀팁 카드(`.practice-step-card--tips`)·프롬프트 본문 무변경.
  - `agent-logs/story-enrichment-checklist.md`: `2-2` 완료(`[x]`) 표시.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `77cab610-d032-4289-aa9e-b5d3b2ade352` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/image-ai/paper-collage/index.html`: 신설 `.practice-step-card`, 꿀팁 `.practice-step-card--tips`, 최하단 독립 `.prompt-item__source` 모두 정상 확인

---

## 후속 작업 · 추가 보강 [2-3] 모던 레시피 인포그래픽 생성 (`recipe-infographic.md`)
- **요청**: `pages/sections/image-ai/recipe-infographic.md` 상단 소개 카드와 꿀팁 카드 사이에 지하철 노선도·비행기 안전 카드 예시, 정보+그래픽 어원, 플레이페어(1786)·나이팅게일(1858)·오토 노이라트(1920년대) 이야기를 담은 독립 스토리 카드 신설(`humanize-korean` 윤문 및 시제·번역투 재윤문 반영).
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/image-ai/recipe-infographic.md` (`+12 -0`): 소개 카드 아래·꿀팁 카드 위에 독립 카드(`## ‘인포그래픽(Infographic)’은 어디서 나온 말인가요?` + `---`) 신설. Frontmatter·미리보기·소개 카드·꿀팁 카드(`.practice-step-card--tips`)·조립기 필드 및 템플릿 무변경.
  - `agent-logs/story-enrichment-checklist.md`: `2-3` 완료(`[x]`) 표시.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `d2fd0487-7e9e-4f5f-9b69-29dd4101d8a0` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/image-ai/recipe-infographic/index.html`: 신설 `.practice-step-card`, 꿀팁 `.practice-step-card--tips`, 최하단 독립 `.prompt-item__source` 모두 정상 확인

---

## 후속 작업 · 추가 보강 [2-4] 나는 어떤 색일까? (`color-portrait.md`)
- **요청**: `pages/sections/image-ai/color-portrait.md` 상단 소개 카드와 꿀팁 카드 사이에 노을·노란색 일상 감정 도입, 바실리 칸딘스키 추상 회화, 1950년대 마크 로스코 색면 회화 이야기를 담은 독립 스토리 카드 신설(`humanize-korean` 윤문 적용).
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/image-ai/color-portrait.md` (`+12 -0`): 소개 카드 아래·꿀팁 카드 위에 독립 카드(`## ‘추상 회화’와 ‘색면 회화’는 어디서 나온 말인가요?` + `---`) 신설. Frontmatter·미리보기 6장·소개 카드·꿀팁 카드(`.practice-step-card--tips`)·조립기 필드 6종 및 템플릿 무변경.
  - `agent-logs/story-enrichment-checklist.md`: `2-4` 완료(`[x]`) 표시.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `ab5e8acb-e8f4-45cc-bc90-7887dd9af624` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/image-ai/color-portrait/index.html`: 신설 `.practice-step-card`, 꿀팁 `.practice-step-card--tips`, 최하단 독립 `.prompt-item__source` 모두 정상 확인

---

## 후속 작업 · 추가 보강 [2-5] 크레용 여행 포스터 (`crayon-travel-poster.md`)
- **요청**: `pages/sections/image-ai/crayon-travel-poster.md` 상단 소개 카드와 꿀팁 카드 사이에 그림일기 질감 도입, 프랑스어 ‘분필’ 어원, 1903년 비니·스미스 및 크레욜라(Crayola) 작명 일화, 1925년 오일 파스텔(크레파스) 이야기를 담은 독립 스토리 카드 신설(`humanize-korean` 윤문 적용).
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/image-ai/crayon-travel-poster.md` (`+12 -0`): 소개 카드 아래·꿀팁 카드 위에 독립 카드(`## ‘크레용(Crayon)’ 그림은 어디서 나온 말인가요?` + `---`) 신설. Frontmatter·미리보기 5장·소개 카드·꿀팁 카드(`.practice-step-card--tips`)·프롬프트 본문 무변경.
  - `agent-logs/story-enrichment-checklist.md`: `2-5` 완료(`[x]`) 표시 — **추가 보강 2그룹(5/5) 완주 (누적 1~2그룹 9곳 완료)**.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `e89e9b71-9f15-4e71-9e8e-c07a0c937ad8` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/image-ai/crayon-travel-poster/index.html`: 신설 `.practice-step-card`, 꿀팁 `.practice-step-card--tips`, 최하단 독립 `.prompt-item__source` 모두 정상 확인

---

## 후속 작업 · 추가 보강 [3-1] 하위 질문으로 쪼개기 · Cognitive Verifier (`cognitive-verifier.md`)
- **요청**: `pages/sections/prompt-patterns/cognitive-verifier.md` 상단에 큰 질문의 한계 도입, ‘인지 검증자’ 직역 뜻, 2023년 밴더빌트대 줄스 화이트 논문 배경과 수학 서술형 소문제 비유, 역질문 유도하기와의 차이를 담은 독립 소개 카드 신설(`humanize-korean` 윤문 적용).
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-patterns/cognitive-verifier.md` (`+12 -0`): 최상단 독립 카드(`## ‘하위 질문으로 쪼개기(Cognitive Verifier)’는 어디서 나온 말인가요?` + `---`) 신설. Frontmatter·`상황:` 카드·1~6단계 실습·해설·예제·프롬프트 무변경.
  - `agent-logs/story-enrichment-checklist.md`: `3-1` 완료(`[x]`) 표시.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `8e13eb33-4639-478d-ac5c-3093faf1b65b` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/prompt-patterns/cognitive-verifier/index.html`: 최상단 `.practice-step-card` 분리 렌더링 및 하단 독립 `.prompt-item__source` 정상 확인

---

## 후속 작업 · 추가 보강 [3-2] 나만의 단축어 만들기 · Meta Language Creation (`meta-language-creation.md`)
- **요청**: `pages/sections/prompt-patterns/meta-language-creation.md` 상단에 단골 카페 한마디 비유, 그리스어 ‘메타(Meta)’ 어원과 논리학·컴퓨터 과학의 약속 기호 체계, 2023년 밴더빌트대 줄스 화이트 논문 배경을 담은 독립 소개 카드 신설(`humanize-korean` 윤문 적용).
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-patterns/meta-language-creation.md` (`+12 -0`): 최상단 독립 카드(`## ‘메타 언어 만들기(Meta Language Creation)’는 어디서 나온 말인가요?` + `---`) 신설. Frontmatter·`상황:` 카드·1~6단계 실습·해설·예제·프롬프트 무변경.
  - `agent-logs/story-enrichment-checklist.md`: `3-2` 완료(`[x]`) 표시.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `c16a8868-84dc-4f0d-8b3a-9bf48fc307ba` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/prompt-patterns/meta-language-creation/index.html`: 최상단 `.practice-step-card` 분리 렌더링 및 하단 독립 `.prompt-item__source` 정상 확인

---

## 후속 작업 · 추가 보강 [3-3] 스스로 점검하게 하기 · Reflection (`reflection.md`)
- **요청**: `pages/sections/prompt-patterns/reflection.md` 상단에 시험 검산 비유, 거울 ‘반사(Reflection)’ 어원, 존 듀이(1910 《How We Think》) 성찰 개념, 2023년 밴더빌트대 줄스 화이트 논문 배경을 담은 독립 소개 카드 신설(`humanize-korean` 윤문 적용).
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-patterns/reflection.md` (`+12 -0`): 최상단 독립 카드(`## ‘스스로 점검하게 하기(Reflection)’는 어디서 나온 말인가요?` + `---`) 신설. Frontmatter·`상황:` 카드·1~6단계 실습·해설·예제·프롬프트 무변경.
  - `agent-logs/story-enrichment-checklist.md`: `3-3` 완료(`[x]`) 표시.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `347e5261-de8d-474d-93ee-a2cef205c7c0` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/prompt-patterns/reflection/index.html`: 최상단 `.practice-step-card` 분리 렌더링 및 하단 독립 `.prompt-item__source` 정상 확인

---

## 후속 작업 · 추가 보강 [3-4] 도표·그림 입력 생성하기 · Visualization Generator (`visualization-generator.md`)
- **요청**: `pages/sections/prompt-patterns/visualization-generator.md` 상단에 줄글 vs 순서도 일상 장면, 2023년 밴더빌트대 줄스 화이트 논문 배경, 글 AI와 도표 도구의 역할 분담, 머메이드(Mermaid)·그래프비즈(Graphviz) 활용을 담은 독립 소개 카드 신설(`humanize-korean` 윤문 적용).
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-patterns/visualization-generator.md` (`+12 -0`): 최상단 독립 카드(`## ‘도표·그림 입력 생성하기(Visualization Generator)’는 어디서 나온 말인가요?` + `---`) 신설. Frontmatter·`상황:` 카드·1~6단계 실습·해설·예제·프롬프트 무변경.
  - `agent-logs/story-enrichment-checklist.md`: `3-4` 완료(`[x]`) 표시 — **추가 보강 3그룹(4/4) 완주 (누적 1~3그룹 13곳 완료)**.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `5f1e2e20-49fe-4cc8-a85a-a55160c838ae` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/prompt-patterns/visualization-generator/index.html`: 최상단 `.practice-step-card` 분리 렌더링 및 하단 독립 `.prompt-item__source` 정상 확인

---

## 후속 작업 · 추가 보강 [4-1] 영화·드라마 분석 도우미 (`film-analysis.md`)
- **요청**: `pages/sections/ready-to-use/film-analysis.md` 최상단에 조명·소품으로 분위기를 읽는 일상 장면, 프랑스 연극 ‘무대 위에 올려놓기(Mise-en-scène)’ 어원, 1950년대 《카이에 뒤 시네마》 비평가들의 영화 용어 확산 배경을 담은 독립 스토리 카드 신설(`humanize-korean` 윤문 적용).
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/ready-to-use/film-analysis.md` (`+12 -0`): 최상단 독립 카드(`## ‘미장센(Mise-en-scène)’은 어디서 나온 말인가요?` + `---`) 신설. Frontmatter·기존 제목·소개·프롬프트 본문·실전 팁 무변경.
  - `agent-logs/story-enrichment-checklist.md`: `4-1` 완료(`[x]`) 표시.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `f11eb546-fc80-47ff-bbfc-1921bae7f2cf` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/ready-to-use/film-analysis/index.html`: 최상단 `.practice-step-card` 분리 렌더링 및 하단 독립 `.prompt-item__source` 정상 확인

---

## 후속 작업 · 추가 보강 [4-2] 사진 분석 도우미 (`photo-analysis.md`)
- **요청**: `pages/sections/ready-to-use/photo-analysis.md` 최상단에 스마트폰 카메라 9칸 격자 도입, 1797년 존 토머스 스미스(《Remarks on Rural Scenery》) 삼분할 구도, 1952년 앙리 카르티에-브레송 ‘결정적 순간’ 이야기를 담은 독립 스토리 카드 신설(`humanize-korean` 윤문 적용).
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/ready-to-use/photo-analysis.md` (`+12 -0`): 최상단 독립 카드(`## ‘삼분할 구도’와 ‘결정적 순간’은 어디서 나온 말인가요?` + `---`) 신설. Frontmatter·기존 제목·소개·프롬프트 본문·실전 팁 무변경.
  - `agent-logs/story-enrichment-checklist.md`: `4-2` 완료(`[x]`) 표시.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `b098ebf5-4655-40ba-b0f3-61b727290e30` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/ready-to-use/photo-analysis/index.html`: 최상단 `.practice-step-card` 분리 렌더링 및 하단 독립 `.prompt-item__source` 정상 확인

---

## 후속 작업 · 추가 보강 [4-3] 할루시네이션 최소화 (`hallucination-minimizer.md`)
- **요청**: `pages/sections/ai-assistant/hallucination-minimizer.md` 최상단에 사전 안전장치 필요성(시험 모르는 문제 별표 비유)과 `/prompt-snippets/reduce-hallucination/` 연결 링크를 담은 독립 소개 카드 신설(`humanize-korean` 윤문 적용).
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/ai-assistant/hallucination-minimizer.md` (`+12 -0`): 최상단 독립 카드(`## 왜 대화 시작 전에 ‘할루시네이션(Hallucination)’을 막아야 하나요?` + `---`) 신설. Frontmatter·기존 본문·프롬프트 무변경.
  - `agent-logs/story-enrichment-checklist.md`: `4-3` 완료(`[x]`) 표시.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `24907e27-ef35-4d52-9d4e-90aa013cf0e4` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/ai-assistant/hallucination-minimizer/index.html`: 최상단 `.practice-step-card` 분리 렌더링, 내부 링크 정상, 하단 독립 `.prompt-item__source` 정상 확인

---

## 후속 작업 · 추가 보강 [4-4] 아이디어 확장 (`multi-angle-expansion.md`) & 놓친 부분 찾기 (`find-missing.md`)
- **요청**: 두 페이지 최상단에 각각 수평적 사고(드 보노 1967)·벨크로 발명(드 메스트랄 1941)·이종 결합(쾨슬러 1964) 및 자동차 사각지대·조하리의 창(루프트·잉엄 1955) 이야기를 담은 독립 소개 카드 신설(`humanize-korean` 윤문 적용).
- **위험도**: 중간 위험 (2개 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-snippets/multi-angle-expansion.md` (`+12 -0`): 최상단 독립 카드(`## ‘수평적 사고’와 ‘다른 분야에서 빌려오기’는 어디서 나온 말인가요?` + `---`) 신설.
  - `pages/sections/prompt-snippets/find-missing.md` (`+12 -0`): 최상단 독립 카드(`## 왜 혼자 세운 계획에는 늘 ‘사각지대’가 남을까요?` + `---`) 신설.
  - `agent-logs/story-enrichment-checklist.md`: `4-4` 완료(`[x]`) 표시 — **추가 보강 1~4그룹 전체(18개 페이지) 완주**.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `f960f417-c21b-4838-9a8f-fbcef06a965b` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - 두 생성 HTML 모두 최상단 `.practice-step-card` 분리 렌더링 및 최하단 독립 `.prompt-item__source` 정상 확인

## 최종 체크포인트 · 추가 보강 1~4그룹(18개 페이지) 전체 완주
- **미커밋 완료분 (총 18개 콘텐츠 페이지 + 체크리스트 + 진행 로그)**:
  - 1그룹(4): `experience-to-asset.md`, `active-recall-tutor.md`, `persona.md`, `flipped-interaction.md`
  - 2그룹(5): `palette-knife-impasto.md`, `paper-collage.md`, `recipe-infographic.md`, `color-portrait.md`, `crayon-travel-poster.md`
  - 3그룹(4): `cognitive-verifier.md`, `meta-language-creation.md`, `reflection.md`, `visualization-generator.md`
  - 4그룹(5): `film-analysis.md`, `photo-analysis.md`, `hallucination-minimizer.md`, `multi-angle-expansion.md`, `find-missing.md`
- **다음 대기 사항**: 사용자 지시 시 커밋 및 원격 `git push` 실행. -> `Georges de Mestral` 보정 후 `1d2f286` 커밋 및 `e2a14c1..1d2f286` `origin/main` 푸시 완료.

---

## 후속 작업 · 추가 보강 [5-1] 손금 인포그래픽 (`palmistry-infographic.md`)
- **요청**: 체크리스트 5그룹(11곳) 등록 및 `pages/sections/image-ai/palmistry-infographic.md` 상단 소개 카드 아래에 손바닥 맞대기 일상 도입, 동양 수상(手相)·서양 파미스트리(Palmistry, palm) 어원, 재미 삼아 즐기는 성격과 `/image-ai/recipe-infographic/` 링크를 담은 독립 스토리 카드 신설(`humanize-korean` 윤문 적용).
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/image-ai/palmistry-infographic.md` (`+12 -0`): 소개 카드 아래·준비 사항 위에 독립 카드(`## ‘손금 보기(Palmistry)’는 어디서 나온 문화인가요?` + `---`) 신설. Frontmatter·소개 카드·준비 사항·프롬프트 본문 무변경.
  - `agent-logs/story-enrichment-checklist.md`: 5그룹 11개 항목 추가 및 `5-1` 완료(`[x]`) 표시.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `313e696b-ebf7-4bb3-a093-4f0a244570ea` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/image-ai/palmistry-infographic/index.html`: 신설 `.practice-step-card` 분리 렌더링 및 내부 링크(`/image-ai/recipe-infographic/`) 정상 확인

---

## 후속 작업 · 추가 보강 [5-2] 출력 틀 지정하기 · Template (`template.md`)
- **요청**: `pages/sections/prompt-patterns/template.md` 상단에 쿠키 틀 비유, 건축·목공 ‘본·거푸집’ 어원, 2023년 밴더빌트대 줄스 화이트 논문 배경을 담은 독립 소개 카드 신설(`humanize-korean` 윤문 적용).
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-patterns/template.md` (`+12 -0`): 최상단 독립 카드(`## ‘출력 틀 지정하기(Template)’는 어디서 나온 말인가요?` + `---`) 신설. Frontmatter·`상황:` 카드·1~6단계 실습·해설·예제·프롬프트 무변경.
  - `agent-logs/story-enrichment-checklist.md`: `5-2` 완료(`[x]`) 표시.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `70732176-aacc-4085-ae1e-665bbd0634f1` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/prompt-patterns/template/index.html`: 최상단 `.practice-step-card` 분리 렌더링 및 하단 독립 `.prompt-item__source` 정상 확인

---

## 후속 작업 · 추가 보강 [5-3] 중간 단계 채우기 · Recipe (`recipe.md`)
- **요청**: `pages/sections/prompt-patterns/recipe.md` 상단에 시작과 끝만 아는 계획 고민, 라틴어 처방전(‘받으라’) 레시피 어원, 2023년 밴더빌트대 줄스 화이트 논문 배경을 담은 독립 소개 카드 신설(`humanize-korean` 윤문 적용).
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-patterns/recipe.md` (`+12 -0`): 최상단 독립 카드(`## ‘중간 단계 채우기(Recipe)’는 어디서 나온 말인가요?` + `---`) 신설. Frontmatter·`상황:` 카드·1~6단계 실습·해설·예제·프롬프트 무변경.
  - `agent-logs/story-enrichment-checklist.md`: `5-3` 완료(`[x]`) 표시.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `c28765b2-9ef3-4804-9b87-97a895a9ec6c` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/prompt-patterns/recipe/index.html`: 최상단 `.practice-step-card` 분리 렌더링 및 하단 독립 `.prompt-item__source` 정상 확인

---

## 후속 작업 · 추가 보강 [5-4] 질문 다듬기 · Question Refinement (`question-refinement.md`) & `recipe.md` 1글자 보정
- **요청**: `pages/sections/prompt-patterns/question-refinement.md` 상단에 흐릿한 질문의 한계, ‘정련(Refinement)’ 어원, 2023년 밴더빌트대 줄스 화이트 논문 배경, 채택 전 확인 절차를 담은 독립 소개 카드 신설(`humanize-korean` 윤문 적용) 및 `recipe.md` 12행 `그사이 5주` → `그사이 6주` 보정.
- **위험도**: 중간 위험 (단일 페이지 소개 카드 신설 + 1글자 보정)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-patterns/question-refinement.md` (`+12 -0`): 최상단 독립 카드(`## ‘질문 다듬기(Question Refinement)’는 어디서 나온 말인가요?` + `---`) 신설.
  - `pages/sections/prompt-patterns/recipe.md` (`+1 -1`, L12): `그사이 5주` → `그사이 6주` 보정.
  - `agent-logs/story-enrichment-checklist.md`: `5-4` 완료(`[x]`) 표시.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `446dd23e-63e5-48ec-8ef4-5f9618075ad9` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/prompt-patterns/question-refinement/index.html` 및 `recipe/index.html`: 렌더링 정상 확인

---

## 후속 작업 · 추가 보강 [5-5] 다른 방법 비교하기 · Alternative Approaches (`alternative-approaches.md`)
- **요청**: `pages/sections/prompt-patterns/alternative-approaches.md` 상단에 ‘터널 시야’ 경험, 시킨 길만 파는 AI 성향, ‘얼터너티브’ 어원과 2023년 밴더빌트대 줄스 화이트 논문 배경을 담은 독립 소개 카드 신설(`humanize-korean` 윤문 적용).
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-patterns/alternative-approaches.md` (`+12 -0`): 최상단 독립 카드(`## ‘다른 방법 비교하기(Alternative Approaches)’는 어디서 나온 말인가요?` + `---`) 신설. Frontmatter·`상황:` 카드·1~6단계 실습·해설·예제·프롬프트 무변경.
  - `agent-logs/story-enrichment-checklist.md`: `5-5` 완료(`[x]`) 표시.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `e5bbaad8-6ccb-43d3-bf89-c29435e01fe4` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/prompt-patterns/alternative-approaches/index.html`: 최상단 `.practice-step-card` 분리 렌더링 및 하단 독립 `.prompt-item__source` 정상 확인

---

## 후속 작업 · 추가 보강 [5-6] 사실 확인 목록 뽑기 · Fact Check List (`fact-check-list.md`)
- **요청**: `pages/sections/prompt-patterns/fact-check-list.md` 상단에 조종사 체크리스트·1920년대 미국 잡지(《타임》·《뉴요커》) 팩트체크 유래, 2023년 밴더빌트대 줄스 화이트 논문 배경, 검증 목록 추출 원리를 담은 독립 소개 카드 신설(`humanize-korean` 윤문 적용).
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-patterns/fact-check-list.md` (`+12 -0`): 최상단 독립 카드(`## ‘사실 확인 목록 뽑기(Fact Check List)’는 어디서 나온 말인가요?` + `---`) 신설. Frontmatter·`상황:` 카드·1~6단계 실습·해설·예제·프롬프트 무변경.
  - `agent-logs/story-enrichment-checklist.md`: `5-6` 완료(`[x]`) 표시.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `b1ac58ae-b2a8-49f4-94db-05e1cc75467b` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/prompt-patterns/fact-check-list/index.html`: 최상단 `.practice-step-card` 분리 렌더링 및 하단 독립 `.prompt-item__source` 정상 확인

---

## 후속 작업 · 추가 보강 [5-7] 대화 맥락 지정하기 · Context Manager (`context-manager.md`)
- **요청**: `pages/sections/prompt-patterns/context-manager.md` 상단에 책상 위 잡동사니 비유, 라틴어 ‘함께 짜다(Context)’·‘Text’ 어원, 2023년 밴더빌트대 줄스 화이트 논문 배경을 담은 독립 소개 카드 신설(`humanize-korean` 윤문 적용).
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-patterns/context-manager.md` (`+12 -0`): 최상단 독립 카드(`## ‘대화 맥락 지정하기(Context Manager)’는 어디서 나온 말인가요?` + `---`) 신설. Frontmatter·`상황:` 카드·1~6단계 실습·해설·예제·프롬프트 무변경.
  - `agent-logs/story-enrichment-checklist.md`: `5-7` 완료(`[x]`) 표시.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `899bdc54-63e6-4963-a566-a5a282a97a82` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/prompt-patterns/context-manager/index.html`: 최상단 `.practice-step-card` 분리 렌더링 및 하단 독립 `.prompt-item__source` 정상 확인


---

## 후속 작업 · 추가 보강 [5-8] 게임처럼 연습하기 · Game Play (`game-play.md`)
- **요청**: `pages/sections/prompt-patterns/game-play.md` 상단에 자전거 연습 비유, 조종사 모의훈련·닉 펠링(2002 게이미피케이션), 2023년 밴더빌트대 줄스 화이트 논문 배경을 담은 독립 소개 카드 신설(`humanize-korean` 윤문 적용).
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-patterns/game-play.md` (`+12 -0`): 최상단 독립 카드(`## ‘게임처럼 연습하기(Game Play)’는 어디서 나온 말인가요?` + `---`) 신설. Frontmatter·`상황:` 카드·1~6단계 실습·해설·예제·프롬프트 무변경.
  - `agent-logs/story-enrichment-checklist.md`: `5-8` 완료(`[x]`) 표시.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `1a6f1b13-4f6c-4155-b38b-39cc907b4d63` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/prompt-patterns/game-play/index.html`: 최상단 `.practice-step-card` 분리 렌더링 및 하단 독립 `.prompt-item__source` 정상 확인


---

## 후속 작업 · 추가 보강 [5-9 ~ 5-11] 프롬프트 패턴 최종 3종 일괄 반영 (`infinite-generation.md`, `output-automater.md`, `refusal-breaker.md`)
- **요청**: 5그룹 잔여 3종 상단에 각각 독립 배경 스토리 카드 신설(`humanize-korean` 윤문 적용) 및 5그룹 전체(11곳) 커밋·푸시.
  - `5-9` (`infinite-generation.md`): Infinite/Generation 어원, 컨베이어·소프트웨어 Generator 비유, 2023년 밴더빌트대 줄스 화이트 논문(Interaction) 배경
  - `5-10` (`output-automater.md`): 고대 그리스어 Automatos·1940년대 후반 포드 공장 오토메이션 유래, 2023년 밴더빌트대 줄스 화이트 논문 배경 및 안전 조건
  - `5-11` (`refusal-breaker.md`): 안내 데스크 비유, Refusal Breaker 직역 오해 해소, 2023년 밴더빌트대 줄스 화이트 논문(Prompt Improvement) 배경 (기존 안전 고지 카드 원형 보존)
- **위험도**: 중간 위험 (3개 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 사용자 명시적 승인 후 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-patterns/infinite-generation.md` (`+12 -0`): 최상단 독립 카드 + `---` 신설.
  - `pages/sections/prompt-patterns/output-automater.md` (`+12 -0`): 최상단 독립 카드 + `---` 신설 (재검증 과정에서 14행 `영어 ‘자동화...’` → `‘자동화...’` 다듬기 반영).
  - `pages/sections/prompt-patterns/refusal-breaker.md` (`+12 -0`): 최상단 독립 카드 + `---` 신설 (1차 독립 검증에서 B-1 `(Refusal Breaker)` 중복 지적 → 14행 괄호 영문 제거 후 재빌드·재검증 PASS).
  - `agent-logs/story-enrichment-checklist.md`: `5-1`~`5-11` 전체 완료(`[x]`) 및 5그룹 11/11 마감 표시.
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `cb4c41c5-fe49-40cc-8db7-d78601120cf8` 재검증 PASS + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/prompt-patterns/{infinite-generation,output-automater,refusal-breaker}/index.html`: 최상단 `.practice-step-card` 분리 렌더링 및 하단 독립 `.prompt-item__source` 정상 확인


---

## 후속 작업 · 상단 헤더 설명문(`.page-description`) 조기 줄바꿈 레이아웃 개선 (`assets/css/site.css`)
- **요청**: 오른쪽 콘텐츠 상단 헤더(`.page-intro`)의 제목 아래 설명(`.page-description`)이 카드 가로폭의 절반 지점에서 일찍 줄바꿈되어 오른쪽 여백이 과도하게 비어 보이는 레이아웃 이상 점검 및 개선.
- **원인**: `assets/css/site.css:701-710`의 `.page-description`에 `text-wrap: balance;`가 적용되어 있어, 좌측 정렬 카드에서 2줄로 넘어가는 설명문(전체 156페이지 중 55자 이상 66개 페이지)이 약 50:50으로 강제 균등 분할됨.
- **위험도**: 높음 (High) - 공통 스타일시트(`assets/css/site.css`) 수정으로 전체 페이지 상단 헤더에 영향
- **승인 상태**: 사전 원인·범위·검증 계획 보고 후 사용자 명시적 승인("진행해") 획득하여 반영 완료
- **변경 내역**:
  - `assets/css/site.css` (`+1 -1`, line 709): `.page-description`의 `text-wrap: balance;` → `text-wrap: pretty;` 변경 (`.page-title`의 `text-wrap: balance;`는 현행 유지).
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `cd399dea-27cf-47c6-ab4e-b8c02b6d9560` + 로컬 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 92 tests`, `OK (skipped=3)`)
  - `dist/assets/css/site.css` 일치 및 해시 확인: `sha256[:8]` = `7b0a48ea`, `dist/` 전체 157개 HTML 파일(`dist/prompt-patterns/refusal-breaker/index.html` 포함)에서 `site.css?v=7b0a48ea` 참조 확인
  - 정적 CSS 사이드 이펙트 검토: `.page-description` 단일 정의, 테마/미디어쿼리 충돌 없음 확인
  - 브라우저 실시간 스크린샷 검증: `미확인(Unverified)` (Chrome 원격 디버깅 `DevToolsActivePort` 비활성화 및 Python 환경 내 Playwright 미설치로 자동 캡처 불가)


---

## 후속 작업 · 이미지 메뉴 6종 보충 설명 하단 참고사항 이동 및 `prompt-builder` Source 하단 정렬
- **요청**: `image-ai` 메뉴 6개 페이지의 중간 보충 설명(유래/배경 스토리 카드)을 최하단 참고사항 카드로 이동해 메뉴 전체 흐름(`미리보기 → 소개 → 꿀팁 → 프롬프트`)을 일관되게 맞추고, `prompt-builder` 유형도 `static-prompt`와 동일하게 `Source` 띠가 맨 하단에 오도록 정렬.
- **위험도**: 높음 (High) - 6개 마크다운 페이지 본문 이동 외에 공통 렌더러(`core/renderers/prompt_builder.py`)의 `Source` 배치 로직 수정 포함
- **승인 상태**: 사전 모델 적합성 점검, 수정 범위, 검증 계획 보고 후 사용자 명시적 승인("진행하라") 획득하여 반영 완료
- **변경 내역**:
  - `pages/sections/image-ai/palette-knife-impasto.md` (`+12 -12`): 유래 카드를 프롬프트 하단(`---`)으로 이동, 제목 `## 참고 · ...` 적용, 끝 문장 `아래` → `위` 수정
  - `pages/sections/image-ai/paper-collage.md` (`+12 -12`): 유래 카드를 프롬프트 하단(`---`)으로 이동, 제목 `## 참고 · ...` 적용, 끝 문장 `아래` → `위` 수정
  - `pages/sections/image-ai/crayon-travel-poster.md` (`+12 -12`): 유래 카드를 프롬프트 하단(`---`)으로 이동, 제목 `## 참고 · ...` 적용, 끝 문장 `아래` → `위` 수정
  - `pages/sections/image-ai/palmistry-infographic.md` (`+12 -12`): 유래 카드를 프롬프트 하단(`---`)으로 이동, 제목 `## 참고 · ...` 적용, 끝 문장 `아래` → `위` 수정
  - `pages/sections/image-ai/color-portrait.md` (`+12 -12`): 유래 카드를 조립기 하단(`---`)으로 이동, 제목 `## 참고 · ...` 적용, 끝 문장 `아래` → `위` 수정
  - `pages/sections/image-ai/recipe-infographic.md` (`+12 -12`): 유래 카드를 조립기 하단(`---`)으로 이동, 제목 `## 참고 · ...` 적용, 끝 문장 `아래` → `위` 수정
  - `core/renderers/prompt_builder.py` (`+9 -7`): `has_placeholders`가 참일 때 `PromptBuilderComponent` 내부 `prompt_source_html`을 비우고, `body_html_content` 최하단(하단 카드 뒤)에 `source_html`을 배치하도록 정렬 (`has_placeholders=False` 분기 유지)
  - `tests/test_page_renderers.py` (`+40 -0`): `test_prompt_builder_source_placed_after_trailing_card` 단위 테스트 추가
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `39039ee8-f40c-4fd9-b36a-9918e817a5bd` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 156`, `Assets: 86`, `Routes: 156`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0` (`Audited 156 markdown pages and 76 image assets`)
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 93 tests`, `OK (skipped=3)`)
  - 정적 HTML DOM 대조: `dist/image-ai/` 6종(`프롬프트/조립기 → 참고 · ... 카드 → Source 띠`, `palmistry-infographic`은 `source` 없음 정상) 및 기존 `prompt-builder` 2종(`dist/ai-assistant/{language-tutor-guide,active-recall-tutor}/index.html`, 회귀 없음) 확인
  - 브라우저 실시간 스크린샷 검증: `미확인(Unverified)` (Chrome 원격 디버깅 `DevToolsActivePort` 비활성화로 브라우저 서브에이전트 접속 불가)
- **차기 참고 메모 (비차단)**: `color-portrait`·`recipe-infographic` 등 `prompt-builder` 페이지에서는 기존 렌더러 동작대로 조립기와 하단 참고 카드 사이에 `step-flow-arrow` (`↓`)가 유지됩니다. 브라우저 확인 후 불필요하다고 느껴지면 별도 조정 가능합니다.


---

## 후속 작업 · 프롬프트 패턴 연습 `🧩 확장 · 실전 응용` 7종 신설 (`humanize-korean` 적용)
- **요청**: `프롬프트 패턴 연습`의 `🚀 심화` 그룹 아래에 밴더빌트대학교 줄스 화이트(Jules White) 연구진의 Coursera 확장 패턴 5종과 2차 후속 논문(`arXiv:2303.07839`) 일반 업무 응용 패턴 2종을 `🧩 확장 · 실전 응용` 그룹(총 7종)으로 보강하고, `humanize-korean` 스킬을 적용해 자연스러운 한국어 문체로 작성.
- **위험도**: 높음 (High) - 신규 정적 라우트 7개 추가, `data/navigation.json` · `data/page-registry.json` 데이터 등록, 허브 페이지 갱신
- **승인 상태**: 사전 모델 적합성 점검, 7종 구성안, 수정·검증 계획 보고 후 사용자 명시적 승인("진행하고 에이아이가 글쓴티 없도록 스킬 적용할 것") 획득하여 반영 완료
- **변경 내역**:
  - 신규 패턴 7종 (`pages/sections/prompt-patterns/*.md`, 6단계 전후 비교 실습 + 상단 스토리 소개 카드 + `humanize-korean` Fast 모드 적용):
    - `audience-persona.md` (`청중 지정하기 · Audience Persona`, Coursera 2023)
    - `outline-expansion.md` (`개요부터 펼쳐 쓰기 · Outline Expansion`, Coursera 2023)
    - `menu-actions.md` (`메뉴 명령으로 제어하기 · Menu Actions`, Coursera 2023)
    - `tail-generation.md` (`답변 끝 문장 고정하기 · Tail Generation`, Coursera 2023)
    - `semantic-filter.md` (`의미 기준으로 걸러 내기 · Semantic Filter`, Coursera 2023)
    - `specification-disambiguation.md` (`모호한 조건 짚어내기 · Specification Disambiguation`, `arXiv:2303.07839` v1, 2023-03-11)
    - `change-request-simulation.md` (`변경 영향 미리 보기 · Change Request Simulation`, `arXiv:2303.07839` v1, 2023-03-11)
  - `pages/sections/prompt-patterns.md` (`+19 -9`): 허브 설명(`23개 프롬프트 패턴`), 1차 논문 16종 + Coursera·2차 후속 논문 확장 7종 출처 안내, `🧩 확장 · 실전 응용 (7개)` 패턴 지도 추가
  - `data/navigation.json` (`+53 -1`): `prompt-patterns` 섹션 설명 동기화 및 `🧩 확장 · 실전 응용` 그룹 7개 항목 등록
  - `data/page-registry.json` (`+92 -1`): `prompt-patterns` 설명 동기화 및 신규 7개 라우트(`order: 141~147`) 등록
  - 중간 수정 이력: 1차 빌드 후 정적 HTML DOM 점검에서 `menu-actions.md`(`'[요약]'` 대괄호), `tail-generation.md`(2단계 예시 대괄호), `semantic-filter.md`(`'[비공개]'`)의 대괄호가 인라인 입력 칩(`.itc`)으로 오파싱되는 결함을 사전 포착해 따옴표·소괄호 표기로 보완 후 재빌드 완료
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `516cad07-bbf4-40cd-a997-d47d04766fb1` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 163`, `Assets: 86`, `Routes: 163`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0` (`Audited 163 markdown pages and 76 image assets`)
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 93 tests`, `OK (skipped=3)`)
  - `humanize-korean` Fast 모드 기준 점검: 신규 7종 기준 S1 AI 티 패턴 0건, 비인용 C-11 연결어미 쉼표 0건, 중복 영어 괄호 병기(B-1) 0건, 불필요한 `**` 볼드 0건, em dash(`U+2014`) 0건
  - 정적 HTML 및 사이트맵 검증: 신규 7개 페이지 모두 1·2단계 정적 복사(`.itc=0`, 미리보기 없음) / 5단계 동적 콤보박스·미리보기 / 최하단 카드 외부 독립 `.prompt-item__source` 1건 확인, 내부 링크 56건 깨짐 0건, `dist/sitemap.xml` 163개 경로 반영 확인
  - 브라우저 실시간 스크린샷 검증: `미확인(Unverified)` (Chrome 원격 디버깅 `DevToolsActivePort` 비활성화로 정적 HTML DOM 대조로 대체)


---

## 후속 작업 · 사이트 파비콘 및 상단 헤더 브랜드 아이콘 B안(프롬프트 작업실) 교체
- **요청**: 브라우저 탭 파비콘(`assets/favicon.svg`) 및 좌측 상단 헤더 브랜드 아이콘(`templates/partials/site-header.html`)을 B안(웜 페이퍼 `#F3F1ED` 프레임 + 딥 슬레이트 블루 `#2E516F` 화면 + `#FAF8F4`/`#E6AD4F` 프롬프트 커서 `>_`)으로 통일 교체.
- **위험도**: 높음 (High) - 공통 헤더 템플릿(`templates/partials/site-header.html`) 수정으로 전체 164개 정적 HTML에 영향
- **승인 상태**: 4종 시각 시안 비교 및 수정·검증 계획 보고 후 사용자 명시적 승인("승인") 획득하여 추천안(2번: 파비콘 + 헤더 브랜드 아이콘 함께 통일) 반영 완료
- **변경 내역**:
  - `assets/favicon.svg` (`+4 -5`): 64×64 viewBox B안 SVG로 교체 (`role="img"`, `aria-hidden="true"`)
  - `templates/partials/site-header.html` (`+6 -3`): `.site-brand__icon`을 기존 집(Home) 선 아이콘에서 22×22 B안 SVG로 교체 (`assets/css/site.css` 무변경)
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `288605e1-0ba2-4e17-bc9e-2ef9a4e24a30` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 163`, `Assets: 86`, `Routes: 163`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 93 tests`, `OK (skipped=3)`)
  - 산출물 대조: `dist/assets/favicon.svg`와 `assets/favicon.svg` 바이트 단위 일치(`536 bytes`), `dist/**/*.html` 전체 164개 파일 모두 신규 `.site-brand__icon` 포함 및 구형 홈 아이콘 0건 확인, XML/SVG 파싱 정상
  - 브라우저 실시간 스크린샷 검증: `미확인(Unverified)` (Chrome 원격 디버깅 비활성화로 정적 HTML·SVG·CSS 규칙 대조로 대체)


---

## 후속 작업 · 파비콘(`assets/favicon.svg`) B-2 (얇은 흰 외곽선 + 안쪽 꽉 채움) 조정
- **요청**: 상단 헤더 브랜드 아이콘(`templates/partials/site-header.html`)은 현행 배지 형태를 유지하고, 브라우저 탭·주소창 파비콘(`assets/favicon.svg`)만 두꺼운 여백을 없앤 B-2(얇은 `#FAF8F4` 외곽선 `2.5` + 딥 슬레이트 블루 `#2E516F` 꽉 채움 + 확대 `>_` 커서)로 교체.
- **위험도**: 중간 위험 (단일 정적 아이콘 파일 수정, 공통 헤더 템플릿 무변경)
- **승인 상태**: 비교 시안 확인 및 수정·검증 계획 보고 후 사용자 명시적 승인("승인") 획득하여 반영 완료
- **변경 내역**:
  - `assets/favicon.svg` (`+3 -5`): B-2 SVG 적용 (`409 bytes`, `sha256: 2b754888...`, `templates/partials/site-header.html` 미수정)
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `a6a63876-c79a-4bce-88e9-b081b5bd32be` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 163`, `Assets: 86`, `Routes: 163`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 93 tests`, `OK (skipped=3)`)
  - `dist/assets/favicon.svg` 바이트·SHA-256 일치 및 XML/뷰박스 클리핑 없음 검증 완료
  - 브라우저 실시간 스크린샷 검증: `미확인(Unverified)` (Chrome 원격 디버깅 비활성화로 SVG 좌표·XML·바이트 대조로 대체)


---

## 후속 작업 · 상단 헤더 브랜드 아이콘(`templates/partials/site-header.html`)도 파비콘과 동일한 B-2로 통일
- **요청**: 좌측 상단 헤더 브랜드 아이콘(`.site-brand__icon`)도 현재 파비콘(`assets/favicon.svg`)과 완전히 동일한 B-2(얇은 `#FAF8F4` 외곽선 `2.5` + 딥 슬레이트 블루 `#2E516F` 꽉 채움 + 확대 `>_` 커서)로 통일하고 커밋·푸시까지 완료.
- **위험도**: 높음 (High) - 공통 헤더 템플릿(`templates/partials/site-header.html`) 수정으로 전체 164개 정적 HTML에 영향
- **승인 상태**: 사전 수정·검증·배포 계획 보고 후 사용자 명시적 승인("승인") 획득하여 반영 완료
- **변경 내역**:
  - `templates/partials/site-header.html` (`+3 -5`): `.site-brand__icon`(22×22px)을 B-2 SVG로 교체 (`assets/favicon.svg` · `assets/css/site.css` 무변경)
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `6cf8648d-091e-43c1-8d25-024aa6487fda` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 163`, `Assets: 86`, `Routes: 163`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 93 tests`, `OK (skipped=3)`)
  - `dist/**/*.html` 164개 파일 전수 B-2 `.site-brand__icon` 반영 및 이전 배지 아이콘 잔존 0건, `assets/favicon.svg`와 좌표·색상·선 굵기 100% 일치 확인
  - 브라우저 실시간 스크린샷 검증: `미확인(Unverified)` (Chrome 원격 디버깅 비활성화로 정적 HTML·SVG 전수 대조로 대체)


---

## 후속 작업 · 프롬프트 한 스푼 `만다라트` 페이지 신설 (`mandalart.md`, `humanize-korean` 적용)
- **요청**: `프롬프트 한 스푼`의 `🧭 아이디어 & 판단` 그룹에 만다라트(Mandal-Art) 기법 페이지를 추가하고, `humanize-korean` Fast 모드 기준을 적용해 자연스러운 문체로 작성.
- **위험도**: 높음 (High) - 신규 정적 라우트 1개 추가, `data/navigation.json` · `data/page-registry.json` 등록, 섹션 허브 갱신
- **승인 상태**: 사전 모델 적합성 점검, 페이지 구성안, 수정·검증 계획 보고 후 사용자 명시적 승인("승인") 획득하여 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-snippets/mandalart.md` (신규 143줄): 상단 유래 스토리 카드(1979 마쓰무라 야스오 · 1987 이마이즈미 히로아키 · 오타니 쇼헤이 고교 목표표), 바로 붙여 쓰는 한 줄(정적), 9×9 구조·실전 예제 4종, 대표 프롬프트(64칸 설계), 추가 프롬프트 2종(맞춤형 설계기 · 주간 핵심 습관 압축), 활용 TIP 구성 (`humanize-korean` Fast 모드 적용)
  - `data/navigation.json` (`+8 -0`): `🧭 아이디어 & 판단` 그룹(`backward-planning` 뒤)에 `prompt-snippets-mandalart` 등록 (`featured: true`)
  - `data/page-registry.json` (`+13 -0`): `order: 148`, `/prompt-snippets/mandalart/` 라우트 등록
  - `pages/sections/prompt-snippets.md` (`+1 -1`): 가이드맵 `🧭 아이디어 & 판단` 항목에 `[만다라트](/prompt-snippets/mandalart/)` 연결 추가
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `ccdce84e-9f6d-44fd-b118-28d295faf6dc` + 로컬 Python `3.12.13` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 164`, `Assets: 86`, `Routes: 164`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0` (`Audited 164 markdown pages and 76 image assets`)
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 93 tests`, `OK (skipped=3)`)
  - `humanize-korean` 및 규격 점검: S1 AI 티 패턴 `0건`, 비인용 C-11 연결어미 쉼표 `0건`, 불필요한 `**` 볼드 `0건`, em dash `0건`, `"[자유 입력]"` `0건`, 내부 링크 누락 `0건`
  - 정적 HTML·사이트맵 확인: `dist/prompt-snippets/mandalart/index.html`의 1번 정적 복사(미리보기 없음) · 2~4번 동적 칩/미리보기 · 카드 외부 최하단 독립 `.prompt-item__source` 1건 및 `dist/sitemap.xml` 164개 경로 반영 확인
  - 브라우저 실시간 스크린샷 검증: `미확인(Unverified)` (Chrome 원격 디버깅 비활성화로 정적 HTML DOM 대조로 대체)


---

## 후속 작업 · 파레토 법칙(`pareto-priority.md`) 상단 소개 문단 연결성 보강
- **요청**: `pages/sections/prompt-snippets/pareto-priority.md` 상단 소개 카드(`## ‘파레토 법칙(80/20)’은 어디서 나온 말인가요?`) 4개 문단의 문장·문단 간 연결고리 약화 지점을 보완한 수정본 반영.
- **위험도**: 중간 위험 (단일 페이지 마크다운 본문 및 정적 HTML 생성 결과 변경)
- **승인 상태**: 현상 파악·수정 범위·검증 계획 보고 후 사용자 명시적 승인("승인") 획득하여 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-snippets/pareto-priority.md` (`+4 -4`, 12~18행):
    - 1문단 끝에 `‘파레토 법칙’ 또는 ‘80/20 법칙’` 명칭을 명시해 2문단 `이 이름은` 지시 대상을 연결
    - 2문단 토지 통계와 완두콩 일화 사이에 `이런 편중은 경제 통계에만 그치지 않아` 전환 연결 추가
    - 3문단 도입을 앞 문장('관찰')에 맞물리도록 다듬고 2·3번째 문장의 중복 서술을 경위 설명으로 정돈
    - 4문단 도입에 역사에서 실무 적용으로 넘어가는 전환 표현 및 마지막 프롬프트 안내 연결 문구 보강
    - Frontmatter(`registry_id`, `title`, `description`, `type`, `source`) 및 하단 섹션 무변경 보존
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `b7c056cb-49b3-4b22-b9a6-f0e5285a5043` + 로컬 Python `3.12.16` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 164`, `Assets: 86`, `Routes: 164`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0` (`Audited 164 markdown pages and 76 image assets`)
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 93 tests in 7.145s`, `OK (skipped=3)`)
  - 정적 HTML 확인: `dist/prompt-snippets/pareto-priority/index.html`에 수정된 4개 `<p>` 단락 반영 및 카드 외부 최하단 독립 `.prompt-item__source` 정상 유지 확인
  - 브라우저 실시간 스크린샷 검증: `미확인(Unverified)` (텍스트 문단 교체 작업으로 정적 HTML 렌더링 대조로 확인)


---

## 후속 작업 · 외부 스킬 기반 체크리스트 생성 및 `🎯 목표 & 실행` 그룹 신설 (`0-1`)
- **요청**: `AI_Problem_Solving_Project/.skills` 아이디어 기반 장기 콘텐츠 작업 체크리스트(`agent-logs/toolkit-content-checklist.md`) 생성 및 1그룹 착수 전 선결 작업으로 `프롬프트 한 스푼`에 `🎯 목표 & 실행` 그룹 신설·기존 4종 이동.
- **위험도**: 높음 (High) - `data/navigation.json` 변경으로 전체 164개 정적 페이지 사이드바 메뉴 구조에 영향 + `agent-logs/` 신규 체크리스트 생성
- **승인 상태**: 체크리스트 전문·사이드바 그룹 재편안·가이드맵 수정안(`humanize-korean` 및 전문 용어 원어/한자 병기 원칙 반영) 공동 검토 후 사용자 명시적 승인("승인") 획득하여 반영 완료
- **변경 내역**:
  - `agent-logs/toolkit-content-checklist.md` (신규): 합의 작성 원칙(함께 검토 사이클, 웹 AI 복붙형 재가공, `humanize-korean` 쉬운·친절한 톤, 전문 용어 괄호 원어/한자 병기, 원전 확인 독립 재작성) + 선결 작업 `0-1`(`[x]`) + 5개 그룹 14개 항목 체크리스트 생성
  - `data/navigation.json` (`+29 -29`): `🧭 아이디어 & 판단` 21개 중 4종(`pareto-priority`, `eisenhower-matrix`, `backward-planning`, `mandalart`)을 `🧭 아이디어 & 판단`(17개)과 `🪞 회고 & 자산화`(4개) 사이에 **`🎯 목표 & 실행`** (4개) 연속 블록으로 분리 (`id`·`label`·`description`·`route`·`featured` 무변경)
  - `pages/sections/prompt-snippets.md` (`+2 -1`): 목적별 가이드맵에서 `🧭 아이디어 & 판단`과 `🎯 목표 & 실행`을 2개 항목으로 분리하고 `humanize-korean` 기준(연결어미 뒤 쉼표 C-11 제거, 쉬운 일상 안내 톤) 적용
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `546020ea-68ba-431a-91f5-f0e95eb6e5f4` + 로컬 Python `3.12.16` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 164`, `Assets: 86`, `Routes: 164`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0` (`Audited 164 markdown pages and 76 image assets`)
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 93 tests in 6.741s`, `OK (skipped=3)`)
  - 정적 HTML 확인: `dist/prompt-snippets/index.html` 및 `dist/prompt-snippets/mandalart/index.html`에서 사이드바 7개 `.sub-nav-group-title` 중복 없이 순서대로 렌더링, 4개 항목 `🎯 목표 & 실행` 소속 및 가이드맵 11개 링크 무결성 확인
  - 브라우저 실시간 스크린샷 검증: `미확인(Unverified)` (정적 HTML 사이드바·가이드맵 DOM 대조로 확인)


---

## 후속 작업 · 체크리스트 `1-1` `WOOP & 실행 의도 (If-Then)` 페이지 신설 (`woop-if-then.md`)
- **요청**: `agent-logs/toolkit-content-checklist.md`의 `1-1` 항목(`WOOP & 실행 의도`)을 `프롬프트 한 스푼` > `🎯 목표 & 실행` 그룹에 신설 (`humanize-korean`, 쉬운·친절한 안내 톤, 전문 용어 괄호 원어/한자 병기 원칙 적용).
- **위험도**: 높음 (High) - 신규 정적 라우트 1건 추가, `data/navigation.json` · `data/page-registry.json` 등록, 섹션 허브 및 체크리스트 갱신
- **승인 상태**: 전체 마크다운 초안·배치 계획 공동 검토 후 사용자 명시적 승인("진횅") 획득하여 반영 완료 (반영 직전 `연구를 통해`→`연구에서` A-2 제거 및 프롬프트 본문 내 안내용 대괄호를 소괄호/`'확인 필요'`로 정돈해 오작동 칩 생성 예방)
- **변경 내역**:
  - `pages/sections/prompt-snippets/woop-if-then.md` (신규): 상단 유래 스토리 카드(가브리엘 외팅겐 `Rethinking Positive Thinking` 2014 · 심적 대조 · 피터 골위처 `Implementation Intentions` 1999 · 실행 의도), 바로 붙여 쓰는 한 줄(정적), WOOP 4단계·실전 예제 3종, 대표 프롬프트(WOOP 4단계 카드 + 외부 조건 분리), 추가 프롬프트 2종(상황별 맞춤형 WOOP · If-Then 단독 규칙), 활용 TIP 구성
  - `data/navigation.json` (`+8 -0`): `🎯 목표 & 실행` 그룹(`mandalart` 뒤)에 `prompt-snippets-woop-if-then` 등록 (`featured: true`)
  - `data/page-registry.json` (`+13 -0`): `order: 149`, `/prompt-snippets/woop-if-then/` 라우트 등록
  - `pages/sections/prompt-snippets.md` (`+1 -1`): 가이드맵 `🎯 목표 & 실행` 항목에 `[WOOP & 실행 의도](/prompt-snippets/woop-if-then/)` 연결 추가
  - `agent-logs/toolkit-content-checklist.md` (`+1 -1`): `1-1` 항목 `[x]` 완료 표시
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `03eecc23-82e1-4acc-bd8b-2baec112044d` + 로컬 Python `3.12.16` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 165`, `Assets: 86`, `Routes: 165`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0` (`Audited 165 markdown pages and 76 image assets`)
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 93 tests in 8.057s`, `OK (skipped=3)`)
  - `humanize-korean` 및 규격 점검: S1 AI 티 패턴 `0건`, 비인용 C-11 연결어미 쉼표 `0건`, 불필요한 `**` 볼드 `0건`, em dash `0건`, `"[자유 입력]"` `0건`, 내부 링크 4건 모두 유효
  - 정적 HTML·사이트맵 확인: `dist/prompt-snippets/woop-if-then/index.html` 1번 정적 복사(미리보기 없음)·2~4번 의도된 칩 6개 및 실시간 미리보기·카드 외부 최하단 독립 `.prompt-item__source` 1건, `dist/sitemap.xml` 반영 확인
  - 브라우저 실시간 스크린샷 검증: `미확인(Unverified)` (정적 HTML DOM 대조로 확인)


---

## 후속 작업 · 체크리스트 `1-2` `SMART 목표` 페이지 신설 (`smart-goals.md`)
- **요청**: `agent-logs/toolkit-content-checklist.md`의 `1-2` 항목(`SMART 목표`)을 `프롬프트 한 스푼` > `🎯 목표 & 실행` 그룹에 신설 (`humanize-korean`, 쉬운·친절한 안내 톤, 전문 용어 괄호 원어 병기 원칙 적용).
- **위험도**: 높음 (High) - 신규 정적 라우트 1건 추가, `data/navigation.json` · `data/page-registry.json` 등록, 섹션 허브 및 체크리스트 갱신
- **승인 상태**: 전체 마크다운 초안·배치 계획 공동 검토 후 사용자 명시적 승인("승인") 획득하여 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-snippets/smart-goals.md` (신규): 상단 유래 스토리 카드(조지 도란 1981 `Management Review` · SMART 5요소 · 결과 지표/후행 지표 vs 실천 지표/선행 지표), 바로 붙여 쓰는 한 줄(정적), SMART 5기준·실전 예제 3종, 대표 프롬프트(SMART 변환 + 결과·실천 지표), 추가 프롬프트 2종(분야별 맞춤형 SMART · 기존 목표 진단), 활용 TIP 구성
  - `data/navigation.json` (`+8 -0`): `🎯 목표 & 실행` 그룹(`woop-if-then` 뒤)에 `prompt-snippets-smart-goals` 등록 (`featured: true`)
  - `data/page-registry.json` (`+13 -0`): `order: 150`, `/prompt-snippets/smart-goals/` 라우트 등록
  - `pages/sections/prompt-snippets.md` (`+1 -1`): 가이드맵 `🎯 목표 & 실행` 항목에 `[SMART 목표](/prompt-snippets/smart-goals/)` 연결 추가
  - `agent-logs/toolkit-content-checklist.md` (`+1 -1`): `1-2` 항목 `[x]` 완료 표시
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `0e5851b0-1a6a-4dac-8a61-752e3785e5b5` + 로컬 Python `3.12.16` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 166`, `Assets: 86`, `Routes: 166`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0` (`Audited 166 markdown pages and 76 image assets`)
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 93 tests in 7.083s`, `OK (skipped=3)`)
  - `humanize-korean` 및 규격 점검: S1 AI 티 패턴 `0건`, `C-11` 연결어미 쉼표 `0건`, 불필요한 `**` 볼드 `0건`, em dash `0건`, `"[자유 입력]"` `0건`, 내부 링크 4건 모두 유효
  - 정적 HTML·사이트맵 확인: `dist/prompt-snippets/smart-goals/index.html` 1번 정적 복사(미리보기 없음)·2~4번 의도된 칩 6개 및 실시간 미리보기·카드 외부 최하단 독립 `.prompt-item__source` 1건, `dist/sitemap.xml` 반영 확인
  - 브라우저 실시간 스크린샷 검증: `미확인(Unverified)` (정적 HTML DOM 대조로 확인)


---

## 후속 작업 · 체크리스트 `1-3` `개인용 OKR` 페이지 신설 (`personal-okr.md`)
- **요청**: `agent-logs/toolkit-content-checklist.md`의 `1-3` 항목(`개인용 OKR`)을 `프롬프트 한 스푼` > `🎯 목표 & 실행` 그룹에 신설 (`humanize-korean`, 쉬운·친절한 안내 톤, 전문 용어 괄호 원어 병기 원칙 적용).
- **위험도**: 높음 (High) - 신규 정적 라우트 1건 추가, `data/navigation.json` · `data/page-registry.json` 등록, 섹션 허브 및 체크리스트 갱신
- **승인 상태**: 전체 마크다운 초안·배치 계획 공동 검토 후 사용자 명시적 승인("진행") 획득하여 반영 완료 (반영 직전 `강하고,` C-11 연결어미 쉼표 제거)
- **변경 내역**:
  - `pages/sections/prompt-snippets/personal-okr.md` (신규): 상단 유래 스토리 카드(앤디 그로브 1970년대 인텔·1983 `High Output Management` · 존 도어 1999 구글·2018 `Measure What Matters` · 핵심 결과 vs 실행 과제 구분), 바로 붙여 쓰는 한 줄(정적), OKR 3층 구조·실전 예제 3종, 대표 프롬프트(3층 구조 설계), 추가 프롬프트 2종(상황별 맞춤형 OKR · 할 일 목록을 핵심 결과로 변환), 활용 TIP(SMART와의 차이 포함) 구성
  - `data/navigation.json` (`+8 -0`): `🎯 목표 & 실행` 그룹(`smart-goals` 뒤)에 `prompt-snippets-personal-okr` 등록 (`featured: true`)
  - `data/page-registry.json` (`+13 -0`): `order: 151`, `/prompt-snippets/personal-okr/` 라우트 등록
  - `pages/sections/prompt-snippets.md` (`+1 -1`): 가이드맵 `🎯 목표 & 실행` 항목에 `[개인용 OKR](/prompt-snippets/personal-okr/)` 연결 추가
  - `agent-logs/toolkit-content-checklist.md` (`+1 -1`): `1-3` 항목 `[x]` 완료 표시
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `cb80750a-67f9-413c-a84f-d99761f49d86` + 로컬 Python `3.12.16` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 167`, `Assets: 86`, `Routes: 167`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0` (`Audited 167 markdown pages and 76 image assets`)
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 93 tests in 7.857s`, `OK (skipped=3)`)
  - `humanize-korean` 및 규격 점검: S1 AI 티 패턴 `0건`, `C-11` 연결어미 쉼표 `0건`, 불필요한 `**` 볼드 `0건`, em dash `0건`, `"[자유 입력]"` `0건`, 내부 링크 4건 모두 유효
  - 정적 HTML·사이트맵 확인: `dist/prompt-snippets/personal-okr/index.html` 1번 정적 복사(미리보기 없음)·2~4번 의도된 칩 6개 및 실시간 미리보기·카드 외부 최하단 독립 `.prompt-item__source` 1건, `dist/sitemap.xml` 반영 확인
  - 브라우저 실시간 스크린샷 검증: `미확인(Unverified)` (정적 HTML DOM 대조로 확인)



---

## 후속 작업 · 체크리스트 `1-4` `학습 목표 (Learning Goal)` 페이지 신설 (`learning-goal.md`)
- **요청**: `agent-logs/toolkit-content-checklist.md`의 `1-4` 항목(`배우는 목표` → `학습 목표 (Learning Goal)`)을 `프롬프트 한 스푼` > `🎯 목표 & 실행` 그룹에 신설. 사용자 피드백에 따라 타이틀(페이지 제목·메뉴 라벨·소제목·프롬프트 제목·가이드맵 링크)에 전문·번역 용어가 들어가는 경우 원문 병행 표기를 필수 원칙으로 확정 반영.
- **위험도**: 높음 (High) - 신규 정적 라우트 1건 추가, `data/navigation.json` · `data/page-registry.json` 등록, 섹션 허브 및 체크리스트 갱신
- **승인 상태**: 구성안·초안 공동 검토 및 타이틀 원문 병기 수정안 확인 후 사용자 명시적 승인("승인") 획득하여 반영 완료
- **변경 내역**:
  - `pages/sections/prompt-snippets/learning-goal.md` (신규): 상단 유래 스토리 카드(Gerard H. Seijts & Gary P. Latham 2005 `Academy of Management Executive` · 목표 설정 이론 · 성과 목표 vs 학습 목표), 바로 붙여 쓰는 한 줄(정적), 성과 목표 vs 학습 목표 비교·실전 예제 3종, 대표 프롬프트(성과 목표를 학습 목표로 전환), 추가 프롬프트 2종(상황별 맞춤형 학습 목표·단계 진단), 활용 TIP 구성
  - `data/navigation.json` (`+8 -0`): `🎯 목표 & 실행` 그룹(`personal-okr` 뒤)에 `prompt-snippets-learning-goal` 등록 (`featured: true`)
  - `data/page-registry.json` (`+13 -0`): `order: 152`, `/prompt-snippets/learning-goal/` 라우트 등록
  - `pages/sections/prompt-snippets.md` (`+1 -1`): 가이드맵 `🎯 목표 & 실행` 항목에 `[학습 목표 (Learning Goal)](/prompt-snippets/learning-goal/)` 연결 추가
  - `agent-logs/toolkit-content-checklist.md` (`+2 -2`): 기본 원칙에 타이틀 전문·번역 용어 원문 병행 표기 필수 조항 추가 및 `1-4` 항목 `[x]` 완료 표시
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `65203e84-f86f-4196-8183-477748496e21` 1차 `FAIL` → Prompt 2 제목에 `'성과 목표 (Performance Goal)'` 원문 병기 보완 후 재빌드·재검증 `PASS` + 로컬 Python `3.12.16` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 168`, `Assets: 86`, `Routes: 168`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0` (`Audited 168 markdown pages and 76 image assets`)
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 93 tests in 7.193s`, `OK (skipped=3)`)
  - `humanize-korean` 및 규격 점검: S1 AI 티 패턴 `0건`, `C-11` 연결어미 쉼표 `0건`, 불필요한 `**` 볼드 `0건`, em dash `0건`, `"[자유 입력]"` `0건`, 내부 링크 6건 모두 유효
  - 정적 HTML·사이트맵 확인: `dist/prompt-snippets/learning-goal/index.html` 1번 정적 복사(미리보기 없음)·2~4번 의도된 칩 6개(텍스트 3 + 드롭다운 3) 및 실시간 미리보기 3건·카드 외부 최하단 독립 `.prompt-item__source` 1건, `dist/sitemap.xml` 반영 확인
  - 브라우저 실시간 스크린샷 검증: `미확인(Unverified)` (정적 HTML DOM 대조로 확인)



---

## 후속 작업 · 체크리스트 `1-5` `습관 설계 3종` 페이지 신설 (`habit-design.md`)
- **요청**: `agent-logs/toolkit-content-checklist.md`의 `1-5` 항목(`습관 설계 3종: 해빗 스태킹 (Habit Stacking) · 유혹 묶기 (Temptation Bundling) · 새 출발 효과 (Fresh Start Effect)`)을 `프롬프트 한 스푼` > `🎯 목표 & 실행` 그룹에 신설. 모든 타이틀·소제목·메뉴·프롬프트 제목·가이드맵 링크에 3종 원문 병행 표기 및 `humanize-korean` 적용.
- **위험도**: 높음 (High) - 신규 정적 라우트 1건 추가, `data/navigation.json` · `data/page-registry.json` 등록, 섹션 허브 및 체크리스트 갱신
- **승인 상태**: 구성안·초안 공동 검토 후 사용자 명시적 승인("진행") 획득하여 반영 완료 (체크리스트 `[x]`는 독립 검증 `PASS` 확인 후 최종 갱신)
- **변경 내역**:
  - `pages/sections/prompt-snippets/habit-design.md` (신규): 상단 유래 스토리 카드(Dai·Milkman·Riis 2014 `Management Science` 새 출발 효과 · BJ Fogg 2019 / S.J. Scott 2014 / James Clear 2018 해빗 스태킹 · Milkman·Minson·Volpp 2014 `Management Science` 유혹 묶기), 바로 붙여 쓰는 한 줄(정적), 3종 한눈에 보기·실전 예제 3종, 대표 프롬프트(습관 설계 3종 통합 세트), 추가 프롬프트 2종(상황별 해빗 스태킹 & 유혹 묶기 조합 · 흐지부지된 습관 새 출발 재시작), 활용 TIP 구성
  - `data/navigation.json` (`+8 -0`): `🎯 목표 & 실행` 그룹(`learning-goal` 뒤)에 `prompt-snippets-habit-design` 등록 (`featured: true`)
  - `data/page-registry.json` (`+13 -0`): `order: 153`, `/prompt-snippets/habit-design/` 라우트 등록
  - `pages/sections/prompt-snippets.md` (`+1 -1`): 가이드맵 `🎯 목표 & 실행` 항목에 `[습관 설계 3종 (Habit Stacking · Temptation Bundling · Fresh Start Effect)](/prompt-snippets/habit-design/)` 연결 추가
  - `agent-logs/toolkit-content-checklist.md` (`+1 -1`): 독립 검증 `PASS` 확인 후 `1-5` 항목 `[x]` 완료 표시
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `73e84092-c490-4cd7-a3c9-258af4af5f8e` 원샷 `PASS` + 로컬 Python `3.12.16` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 169`, `Assets: 86`, `Routes: 169`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0` (`Audited 169 markdown pages and 76 image assets`)
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 93 tests in 7.654s`, `OK (skipped=3)`)
  - `humanize-korean` 및 규격 점검: S1 AI 티 패턴 `0건`, `C-11` 연결어미 쉼표 `0건`, 불필요한 `**` 볼드 `0건`, em dash `0건`, `"[자유 입력]"` `0건`, 내부 링크 5건 모두 유효
  - 정적 HTML·사이트맵 확인: `dist/prompt-snippets/habit-design/index.html` 1번 정적 복사(미리보기 없음)·2~4번 의도된 칩 6개(텍스트 3 + 드롭다운 3) 및 실시간 미리보기 3건·카드 외부 최하단 독립 `.prompt-item__source` 1건, `dist/sitemap.xml` 반영 확인
  - 브라우저 실시간 스크린샷 검증: `미확인(Unverified)` (정적 HTML DOM 대조로 확인)



---

## 후속 작업 · 체크리스트 `1-6` `GROW 코칭 대화` 페이지 신설 (`grow-coaching.md`)
- **요청**: `agent-logs/toolkit-content-checklist.md`의 `1-6` 항목(`GROW 코칭 대화 (Goal · Reality · Options · Will)`)을 `프롬프트 한 스푼` > `🎯 목표 & 실행` 그룹에 신설하여 1그룹(6개) 완결. 모든 타이틀·소제목·메뉴·프롬프트 제목·가이드맵 링크에 `(Goal · Reality · Options · Will)` 원문 병행 표기 및 `humanize-korean` 적용.
- **위험도**: 높음 (High) - 신규 정적 라우트 1건 추가, `data/navigation.json` · `data/page-registry.json` 등록, 섹션 허브 및 체크리스트 갱신
- **승인 상태**: 구성안·초안 공동 검토 후 사용자 명시적 승인("승인") 획득하여 반영 완료 (체크리스트 `[x]`는 독립 검증 `PASS` 확인 후 최종 갱신)
- **변경 내역**:
  - `pages/sections/prompt-snippets/grow-coaching.md` (신규): 상단 유래 스토리 카드(1980년대 영국 Graham Alexander · Alan Fine · John Whitmore · Timothy Gallwey *Inner Game* · 1992 *Coaching for Performance*), 바로 붙여 쓰는 한 줄(정적), GROW 4단계 한눈에 보기·실전 예제 3종, 대표 프롬프트(1:1 질문 대화 시작), 추가 프롬프트 2종(상황별 맞춤형 GROW 대화 · 긴 고민 메모 4칸 분류), 활용 TIP 구성
  - `data/navigation.json` (`+8 -0`): `🎯 목표 & 실행` 그룹(`habit-design` 뒤, 총 10종 완성)에 `prompt-snippets-grow-coaching` 등록 (`featured: true`)
  - `data/page-registry.json` (`+13 -0`): `order: 154`, `/prompt-snippets/grow-coaching/` 라우트 등록
  - `pages/sections/prompt-snippets.md` (`+1 -1`): 가이드맵 `🎯 목표 & 실행` 항목에 `[GROW 코칭 대화 (Goal · Reality · Options · Will)](/prompt-snippets/grow-coaching/)` 연결 추가
  - `agent-logs/toolkit-content-checklist.md` (`+1 -1`): 독립 검증 `PASS` 확인 후 `1-6` 항목 `[x]` 완료 표시
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `4e423793-d81f-4e87-a426-b235cc9b4064` 원샷 `PASS`, 결함·제안 0건 + 로컬 Python `3.12.16` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 170`, `Assets: 86`, `Routes: 170`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0` (`Audited 170 markdown pages and 76 image assets`)
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 93 tests in 7.335s`, `OK (skipped=3)`)
  - `humanize-korean` 및 규격 점검: S1 AI 티 패턴 `0건`, `C-11` 연결어미 쉼표 `0건`, 불필요한 `**` 볼드 `0건`, em dash `0건`, `"[자유 입력]"` `0건`, 내부 링크 4건 모두 유효
  - 정적 HTML·사이트맵 확인: `dist/prompt-snippets/grow-coaching/index.html` 1번 정적 복사(미리보기 없음)·2~4번 의도된 칩 6개(텍스트 3 + 드롭다운 3) 및 실시간 미리보기 3건·카드 외부 최하단 독립 `.prompt-item__source` 1건, `dist/sitemap.xml` 반영 확인
  - 브라우저 실시간 스크린샷 검증: `미확인(Unverified)` (정적 HTML DOM 대조로 확인)



---

## 후속 작업 · 체크리스트 `1-6` 연계 `GROW 코칭 파트너` 프로젝트·스킬 지침서 신설 (`grow-coach.md`)
- **요청**: `1-6` GROW 코칭 대화를 `나만의 AI 만들기` (`ai-assistant`)의 ChatGPT/Claude Projects · Gemini 스킬(Skills)용 상시 프로젝트 지침서(`GROW 코칭 파트너 (Goal · Reality · Options · Will)`)로 추가 신설.
- **위험도**: 높음 (High) - 신규 정적 라우트 1건 추가, `data/navigation.json` · `data/page-registry.json` 등록, 체크리스트 연계 갱신
- **승인 상태**: 기존 `ai-assistant` 구조 확인 후 초안·배치 계획 공동 검토 및 사용자 명시적 승인("진행") 획득하여 반영 완료
- **변경 내역**:
  - `pages/sections/ai-assistant/grow-coach.md` (신규): 상단 도입 카드(프로젝트 지침으로 쓰는 이유 + `prompt-snippets/grow-coaching` · `ai-assistant/self-development-coach` 역할 연결), 지침서 핵심 특징, ChatGPT/Claude Projects 및 Gemini 스킬 등록 안내, 순수 정적 통복사 시스템 프롬프트(1문 1답 Stop 조건 · 첫 대화 규칙 · G·R·O·W 4단계 · 안전 주의 · 마크다운 표 요약 출력), 활용 팁 구성
  - `data/navigation.json` (`+7 -0`): `ai-assistant` 섹션 내 `현실적인 자기계발 코치` 바로 뒤에 `ai-assistant-grow-coach` 등록 (`featured: true`)
  - `data/page-registry.json` (`+13 -0`): `order: 155`, `/ai-assistant/grow-coach/` 라우트 등록
  - `agent-logs/toolkit-content-checklist.md` (`+1 -1`): 독립 검증 `PASS` 확인 후 `1-6` 항목에 `pages/sections/ai-assistant/grow-coach.md` 연계 완료 표기
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `3ff1dc9f-c412-482b-acb6-b4c03d32ecee` 원샷 `PASS` + 로컬 Python `3.12.16` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 171`, `Assets: 86`, `Routes: 171`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0` (`Audited 171 markdown pages and 76 image assets`)
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 93 tests in 7.736s`, `OK (skipped=3)`)
  - `humanize-korean` 및 규격 점검: S1 AI 티 패턴 `0건`, `C-11` 연결어미 쉼표 `0건`, 불필요한 `**` 볼드 `0건`, em dash `0건`, 내부 링크 4건 모두 유효
  - 정적 HTML·사이트맵 확인: `dist/ai-assistant/grow-coach/index.html` 순수 정적 통복사 프롬프트 1건(칩 `0`, 미리보기 `0`)·카드 외부 최하단 독립 `.prompt-item__source` 1건, `dist/sitemap.xml` 반영 확인
  - 브라우저 실시간 스크린샷 검증: `미확인(Unverified)` (정적 HTML DOM 대조로 확인)



---

## 후속 작업 · 1그룹 타이틀·부연설명 카드 원문 병기 규칙 정교화 및 정비
- **요청**: 사용자와 확정된 기준(영문 약어 `WOOP·SMART·OKR·GROW`는 제목에서 간결하게 약어 유지하고 본문에서 풀네임 해설, 한국어 번역·다의어 용어 `실행 의도·만다라트` 등은 제목·카드 헤딩에 짧은 원문/한자어 병기)에 맞춰 오늘 추가분 일괄 정비.
- **위험도**: 높음 (High) - `data/navigation.json` · `data/page-registry.json` 3건 타이틀 동기화 및 연관 마크다운 9개 파일 수정
- **승인 상태**: 변경 목록 공유 후 사용자 명시적 승인("진행") 획득하여 반영 완료 (`grow-coaching.md`의 사용자 직접 편집분 `L9`·예제 빈 줄 보존)
- **변경 내역**:
  - `pages/sections/prompt-snippets/grow-coaching.md`, `pages/sections/ai-assistant/grow-coach.md`: 제목·헤딩·프롬프트 제목·링크에서 긴 `(Goal · Reality · Options · Will)` 제거 (본문·프롬프트 지시문 풀네임 해설 유지)
  - `pages/sections/prompt-snippets/woop-if-then.md`: 제목에 `(If-Then)` 추가, L10 카드 헤딩을 `## ‘WOOP(우프)’과 ‘실행 의도(實行 意圖 · If-Then)’는 어디서 나온 말인가요?`로 보강, 연관 6개 페이지(`smart-goals`, `personal-okr`, `learning-goal`, `habit-design`, `grow-coaching`, `grow-coach`) 링크 텍스트 동기화
  - `pages/sections/prompt-snippets/mandalart.md`: L10 카드 헤딩을 `## ‘만다라트(Mandal-Art)’는 어디서 나온 말인가요?`로 보강
  - `data/navigation.json`, `data/page-registry.json`, `pages/sections/prompt-snippets.md`, `agent-logs/toolkit-content-checklist.md`: 3개 타이틀 동기화 및 정교화된 용어 병기 원칙 반영
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `5334a73b-517e-4e26-aae5-1c992f0f6acf` 1차 `FAIL` → `grow-coaching.md:146`·`habit-design.md:137` TIP 내 `[WOOP & 실행 의도]` 2건 동기화 보완 후 재빌드·재검증 `PASS` + 로컬 Python `3.12.16` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 171`, `Assets: 86`, `Routes: 171`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0` (`Audited 171 markdown pages and 76 image assets`)
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 93 tests in 7.551s`, `OK (skipped=3)`)
  - 브라우저 실시간 스크린샷 검증: `미확인(Unverified)` (정적 HTML DOM 대조로 확인)



---

## 후속 작업 · 전체 저장소 이전 작업본 16개 페이지 부연설명 카드 원문 병기 일괄 보완
- **요청**: 전체 171개 페이지(부연설명 카드 71개) 전수 조사에서 확인된 이전 작업본 16개 페이지의 부연설명 카드 H2 제목에 본문 기준 영어/한자 원문을 일괄 보완하고, 연관 회귀 테스트 문자열 1줄 동기화.
- **위험도**: 중간~높음 (다중 마크다운 16개 파일 및 단위 테스트 1줄 수정 → 빌드·감사·단위 테스트 + 독립 검증 `PASS` 확인)
- **승인 상태**: 16개 목록 공유 후 "일괄 보안" 명시적 승인 + 테스트 1줄 동기화 및 커밋·푸시 명시적 승인("승인") 획득하여 완료
- **변경 내역**:
  - `pages/sections/prompt-snippets/` (13개, 각 1줄 H2 보완): `backward-planning.md`, `change-level.md`, `circle-of-competence.md`, `decision-journal.md`, `eisenhower-matrix.md`, `evaluate-tradeoff.md`, `experience-to-asset.md`, `follow-incentives.md`, `hammer-bias.md`, `margin-of-safety.md`, `multi-angle-expansion.md`, `pareto-priority.md`, `thought-experiment.md`
  - `pages/sections/ready-to-use/photo-analysis.md` (1줄 H2 보완): `Rule of Thirds`, `The Decisive Moment`
  - `pages/sections/image-ai/` (2개, 각 1줄 H2 보완): `color-portrait.md` (`Abstract Painting`, `Color Field Painting`), `palette-knife-impasto.md` (`Palette Knife`)
  - `tests/test_page_renderers.py` (`L242`, `+1 -1`): `color-portrait.md` 변경된 H2 문자열 동기화 (검증 강도 동일 유지)
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `d874c8c9-926b-4dc7-9a17-aae5755d1d7e` 원샷 `PASS`, 결함·제안 0건 + 로컬 Python `3.12.16` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 171`, `Assets: 86`, `Routes: 171`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0` (`Audited 171 markdown pages and 76 image assets`)
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 93 tests in 7.368s`, `OK (skipped=3)`)
  - 브라우저 실시간 스크린샷 검증: `미확인(Unverified)` (정적 HTML DOM 16개 페이지 전수 대조로 확인)



---

## 후속 작업 · 체크리스트 `2-1` `공식 자료 vs 외부 평가 분리 리서치 브리핑` 페이지 신설 (`research-briefing.md`)
- **요청**: `agent-logs/toolkit-content-checklist.md`의 `2-1` 항목(`공식 자료 vs 외부 평가 분리 리서치 브리핑`)을 `프롬프트 한 스푼` > `🔍 검토 & 문제 찾기` 그룹에 신설 (`humanize-korean`, 정교화된 용어 원문 병기 원칙 적용).
- **위험도**: 높음 (High) - 신규 정적 라우트 1건 추가, `data/navigation.json` · `data/page-registry.json` 등록, 섹션 허브 및 체크리스트 갱신
- **승인 상태**: 배치 제안·초안 공동 검토 후 사용자 명시적 승인("승인") 획득하여 반영 완료 (체크리스트 `[x]`는 독립 검증 `PASS` 확인 후 최종 갱신)
- **변경 내역**:
  - `pages/sections/prompt-snippets/research-briefing.md` (신규): 상단 유래 스토리 카드(Sam Wineburg & Sarah McGrew 2017/2019 `Teachers College Record` · 1차 자료 vs 2차 자료 · 수평적 읽기), 바로 붙여 쓰는 한 줄(정적), 출처 계층 4단계·실전 예제 3종, 대표 프롬프트(출처·기준일 밝히는 분리 브리핑), 추가 프롬프트 2종(목적별 맞춤형 비교 브리핑 · 직접 모은 자료에서 공식 사실과 외부 평가 갈라내기), 활용 TIP 구성
  - `data/navigation.json` (`+8 -0`): `🔍 검토 & 문제 찾기` 그룹(`margin-of-safety` 뒤)에 `prompt-snippets-research-briefing` 등록 (`featured: true`)
  - `data/page-registry.json` (`+13 -0`): `order: 156`, `/prompt-snippets/research-briefing/` 라우트 등록
  - `pages/sections/prompt-snippets.md` (`+1 -1`): 가이드맵 `🔍 검토 & 문제 찾기` 항목에 `[공식 자료 vs 외부 평가 분리 리서치 브리핑](/prompt-snippets/research-briefing/)` 연결 추가
  - `agent-logs/toolkit-content-checklist.md` (`+1 -1`): 독립 검증 `PASS` 확인 후 `2-1` 항목 `[x]` 완료 표시
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `7f9cf44b-cf05-420a-89cd-17b209aa1050` 1차 `FAIL` → TIP 2건: `3번째 프롬프트` → `마지막 프롬프트(...)` 수정 및 `쓰고,` C-11 쉼표 제거 후 재빌드·재검증 `PASS` + 로컬 Python `3.12.16` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 172`, `Assets: 86`, `Routes: 172`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0` (`Audited 172 markdown pages and 76 image assets`)
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 93 tests in 7.719s`, `OK (skipped=3)`)
  - `humanize-korean` 및 규격 점검: S1 AI 티 패턴 `0건`, `C-11` 연결어미 쉼표 `0건`, 불필요한 `**` 볼드 `0건`, em dash `0건`, `"[자유 입력]"` `0건`, 내부 링크 4건 모두 유효
  - 정적 HTML·사이트맵 확인: `dist/prompt-snippets/research-briefing/index.html` 1번 정적 복사(미리보기 없음)·2~4번 의도된 칩 6개(텍스트 3 + 드롭다운 3) 및 실시간 미리보기 3건·카드 외부 최하단 독립 `.prompt-item__source` 1건, `dist/sitemap.xml` 반영 확인
  - 브라우저 실시간 스크린샷 검증: `미확인(Unverified)` (정적 HTML DOM 대조로 확인)



---

## 후속 작업 · 체크리스트 `2-2` `문서·표 주장과 수치 대조하기` 페이지 신설 (`cross-check-docs.md`)
- **요청**: `agent-logs/toolkit-content-checklist.md`의 `2-2` 항목(`문서·표 주장과 수치 대조하기`)을 `프롬프트 한 스푼` > `🔍 검토 & 문제 찾기` 그룹에 신설하여 2그룹(자료 조사 & 팩트 대조, 2개) 완결.
- **위험도**: 높음 (High) - 신규 정적 라우트 1건 추가, `data/navigation.json` · `data/page-registry.json` 등록, 섹션 허브 및 체크리스트 갱신
- **승인 상태**: 구성안·초안 공동 검토 후 사용자 명시적 승인("진행") 획득하여 반영 완료 (체크리스트 `[x]`는 독립 검증 `PASS` 확인 후 최종 갱신)
- **변경 내역**:
  - `pages/sections/prompt-snippets/cross-check-docs.md` (신규): 상단 유래 스토리 카드(Norman K. Denzin 1970 `The Research Act` · 삼각 검증/자료 삼각 검증 · 기간/단위/결정 상태 구분), 바로 붙여 쓰는 한 줄(정적), 3분류 한눈에 보기·실전 예제 3종, 대표 프롬프트(두 문서·표 3분류 정밀 대조), 추가 프롬프트 2종(문서 종류별 맞춤형 교차 대조표 · 보고서 초안 숫자와 단정 표현을 원본 표로 검수), 활용 TIP 구성
  - `data/navigation.json` (`+8 -0`): `🔍 검토 & 문제 찾기` 그룹(`research-briefing` 뒤, 총 12종)에 `prompt-snippets-cross-check-docs` 등록 (`featured: true`)
  - `data/page-registry.json` (`+13 -0`): `order: 157`, `/prompt-snippets/cross-check-docs/` 라우트 등록
  - `pages/sections/prompt-snippets.md` (`+1 -1`): 가이드맵 `🔍 검토 & 문제 찾기` 항목에 `[문서·표 주장과 수치 대조하기](/prompt-snippets/cross-check-docs/)` 연결 추가
  - `agent-logs/toolkit-content-checklist.md` (`+1 -1`): 독립 검증 `PASS` 확인 후 `2-2` 항목 `[x]` 완료 표시
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `909aef64-f172-4029-84b1-c2f135219de5` 원샷 `PASS` + 로컬 Python `3.12.16` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 173`, `Assets: 86`, `Routes: 173`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0` (`Audited 173 markdown pages and 76 image assets`)
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 93 tests in 7.721s`, `OK (skipped=3)`)
  - `humanize-korean` 및 규격 점검: S1 AI 티 패턴 `0건`, `C-11` 연결어미 쉼표 `0건`, 불필요한 `**` 볼드 `0건`, em dash `0건`, `"[자유 입력]"` `0건`, 내부 링크 4건 모두 유효
  - 정적 HTML·사이트맵 확인: `dist/prompt-snippets/cross-check-docs/index.html` 1번 정적 복사(미리보기 없음)·2~4번 의도된 칩 8개(텍스트 5 + 드롭다운 3) 및 실시간 미리보기 3건·카드 외부 최하단 독립 `.prompt-item__source` 1건, `dist/sitemap.xml` 반영 확인
  - 브라우저 실시간 스크린샷 검증: `미확인(Unverified)` (정적 HTML DOM 대조로 확인)



---

## 후속 작업 · 체크리스트 `3-1` `상황별 1장 기획서 작성 도우미` 페이지 신설 (`one-page-planner.md`)
- **요청**: `agent-logs/toolkit-content-checklist.md`의 `3-1` 항목(`상황별 1장 기획서 작성 도우미`)을 `바로 써보기` (`ready-to-use`) 섹션에 신설 (`humanize-korean`, 정교화된 용어 원문 병기 원칙, `'확인 필요'` 사실·가설 가드레일 적용).
- **위험도**: 높음 (High) - 신규 정적 라우트 1건 추가, `data/navigation.json` · `data/page-registry.json` 등록, 체크리스트 갱신
- **승인 상태**: 구성안·초안 공동 검토 후 사용자 명시적 승인("진행") 획득하여 반영 완료 (체크리스트 `[x]`는 독립 검증 `PASS` 확인 후 최종 갱신)
- **변경 내역**:
  - `pages/sections/ready-to-use/one-page-planner.md` (신규): 상단 유래 스토리 카드(도요타 A3 보고서 · John Shook 2008 `Managing to Learn` · Durward K. Sobek II & Art Smalley 2008 `Understanding A3 Thinking`), 5가지 기획 유형별 핵심, 메인 완성형 프롬프트(5유형·독자·도입방식·분량 드롭다운 4개 + 자유 입력 2개 + 사실/가설/'확인 필요' 가드레일), 추가 프롬프트(대상자·실무자·결정권자 3관점 사전 점검), 활용 팁 구성
  - `data/navigation.json` (`+7 -0`): `ready-to-use` 섹션 맨 끝에 `ready-to-use-one-page-planner` 등록 (`featured: true`)
  - `data/page-registry.json` (`+13 -0`): `order: 158`, `/ready-to-use/one-page-planner/` 라우트 등록
  - `agent-logs/toolkit-content-checklist.md` (`+1 -1`): 독립 검증 `PASS` 확인 후 `3-1` 항목 `[x]` 완료 표시
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `2ba6113f-1e7e-47c4-8d13-880338e88af1` 1차 `FAIL` → L85 인라인 백틱 4개 제거 후 재빌드·재검증 `PASS` + 로컬 Python `3.12.16` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 174`, `Assets: 86`, `Routes: 174`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0` (`Audited 174 markdown pages and 76 image assets`)
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 93 tests in 8.099s`, `OK (skipped=3)`)
  - `humanize-korean` 및 규격 점검: S1 AI 티 패턴 `0건`, `C-11` 연결어미 쉼표 `0건`, 불필요한 `**` 볼드 `0건`, em dash `0건`, 인라인 백틱 누출 `0건`, 내부 링크 3건 모두 유효
  - 정적 HTML·사이트맵 확인: `dist/ready-to-use/one-page-planner/index.html` 프롬프트 2건·의도된 칩 8개(드롭다운 5 + 텍스트 3)·실시간 미리보기 2건·카드 외부 최하단 독립 `.prompt-item__source` 1건, `dist/sitemap.xml` 반영 확인
  - 브라우저 실시간 스크린샷 검증: `미확인(Unverified)` (정적 HTML DOM 대조로 확인)



---

## 후속 작업 · 체크리스트 `3-2` `거절·일정 조율 공식 (확인-사유-대안)` 페이지 신설 (`positive-no.md`)
- **요청**: `agent-logs/toolkit-content-checklist.md`의 `3-2` 항목(`거절·일정 조율 공식 (확인-사유-대안)`)을 `프롬프트 한 스푼` > `📣 설득 & 말하기·쓰기 공식` 그룹(`sbi-feedback` 뒤)에 신설하여 3그룹(실전 기획 & 협업 글쓰기, 2개) 완결.
- **위험도**: 높음 (High) - 신규 정적 라우트 1건 추가, `data/navigation.json` · `data/page-registry.json` 등록, 섹션 허브 및 체크리스트 갱신
- **승인 상태**: 구성안·초안 공동 검토 후 사용자 명시적 승인("진행") 획득하여 반영 완료 (체크리스트 `[x]`는 독립 검증 `PASS` 확인 후 최종 갱신)
- **변경 내역**:
  - `pages/sections/prompt-snippets/positive-no.md` (신규): 상단 유래 스토리 카드(William Ury 2007 `The Power of a Positive No` · 하버드 협상 프로젝트 · Yes-No-Yes 3단계), 바로 붙여 쓰는 한 줄(정적), 확인-사유-대안 3단계·실전 예제 3종, 대표 프롬프트(2가지 톤 비교 + 권리·임의약속 가드레일), 추가 프롬프트 2종(상황·상대·채널별 맞춤 초안 · 미안해서 길어진 초안 교정), 활용 TIP 구성
  - `data/navigation.json` (`+8 -0`): `📣 설득 & 말하기·쓰기 공식` 그룹(`sbi-feedback` 뒤, 총 8종)에 `prompt-snippets-positive-no` 등록 (`featured: true`)
  - `data/page-registry.json` (`+13 -0`): `order: 159`, `/prompt-snippets/positive-no/` 라우트 등록
  - `pages/sections/prompt-snippets.md` (`+1 -1`): 가이드맵 `📣 설득 & 말하기·쓰기 공식` 항목에 `[SBI 피드백 공식](/prompt-snippets/sbi-feedback/)` 및 `[거절·일정 조율 공식 (확인-사유-대안)](/prompt-snippets/positive-no/)` 연결 추가
  - `agent-logs/toolkit-content-checklist.md` (`+1 -1`): 독립 검증 `PASS` 확인 후 `3-2` 항목 `[x]` 완료 표시
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `09a68cd2-dc64-48cd-bed6-bba52fe71320` 원샷 `PASS`, 결함·제안 0건 + 로컬 Python `3.12.16` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 175`, `Assets: 86`, `Routes: 175`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0` (`Audited 175 markdown pages and 76 image assets`)
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 93 tests in 8.060s`, `OK (skipped=3)`)
  - `humanize-korean` 및 규격 점검: S1 AI 티 패턴 `0건`, `C-11` 연결어미 쉼표 `0건`, 불필요한 `**` 볼드 `0건`, em dash `0건`, 인라인 백틱 누출 `0건`, 내부 링크 4건 모두 유효
  - 정적 HTML·사이트맵 확인: `dist/prompt-snippets/positive-no/index.html` 1번 정적 복사(미리보기 없음)·2~4번 의도된 칩 6개(텍스트 3 + 드롭다운 3) 및 실시간 미리보기 3건·카드 외부 최하단 독립 `.prompt-item__source` 1건, `dist/sitemap.xml` 반영 확인
  - 브라우저 실시간 스크린샷 검증: `미확인(Unverified)` (정적 HTML DOM 대조로 확인)



---

## 후속 작업 · 체크리스트 4그룹 (`4-1` `친화도법` · `4-2` `갭 분석`) 2종 페이지 신설
- **요청**: `agent-logs/toolkit-content-checklist.md`의 4그룹 2종(`친화도법 (Affinity Diagram)`, `갭 분석 (Gap Analysis)`)을 `프롬프트 한 스푼` > `🧭 아이디어 & 판단` 그룹에 연속 신설하고 이상 없을 시 커밋·푸시까지 완료.
- **위험도**: 높음 (High) - 신규 정적 라우트 2건 추가, `data/navigation.json` · `data/page-registry.json` 등록, 섹션 허브 및 체크리스트 갱신
- **승인 상태**: 두 페이지 구성안·초안 전문 공동 검토 후 사용자 명시적 승인("모두 작업 진행 이상없으면 커밋 푸쉬") 획득하여 완료 (체크리스트 `[x]`는 독립 검증 `PASS` 확인 후 최종 갱신)
- **변경 내역**:
  - `pages/sections/prompt-snippets/affinity-diagram.md` (신규, `order: 160`, `/prompt-snippets/affinity-diagram/`): 가와기타 지로 1967 《発想法(발상법)》 KJ법·친화도법 유래 카드, 바로 붙여 쓰는 한 줄(정적), 4단계·실전 예제 3종, 대표 프롬프트(메모 묶기 + 'AI 제안' 구분), 추가 프롬프트 2종(상황별 맞춤형 묶기 · 고객 후기 반복 패턴/소수 의견 분리), 활용 TIP
  - `pages/sections/prompt-snippets/gap-analysis.md` (신규, `order: 161`, `/prompt-snippets/gap-analysis/`): 이고르 앤소프 1965 《Corporate Strategy》·As-Is/To-Be 갭 분석 유래 카드, 바로 붙여 쓰는 한 줄(정적), 3단계·실전 예제 3종, 대표 프롬프트(As-Is/To-Be/Gap 비교표 + '가능성'/'확인 필요' 구분), 추가 프롬프트 2종(분야별 맞춤형 갭 분석 · 채용 공고 vs 내 경험 차이 짚기), 활용 TIP
  - `data/navigation.json` (`+16 -0`): `🧭 아이디어 & 판단` 그룹(`lollapalooza-check` 뒤)에 2종 등록 (`featured: true`)
  - `data/page-registry.json` (`+26 -0`): `order: 160`·`161` 등록
  - `pages/sections/prompt-snippets.md` (`+1 -1`): 가이드맵 `🧭 아이디어 & 판단` 항목에 2종 링크 연결 추가
  - `agent-logs/toolkit-content-checklist.md` (`+2 -2`): 독립 검증 `PASS` 확인 후 `4-1`·`4-2` `[x]` 완료 표시
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `99084b42-43b0-4b0d-84e1-d753754f79ce` 원샷 `PASS` + 로컬 Python `3.12.16` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 177`, `Assets: 86`, `Routes: 177`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0` (`Audited 177 markdown pages and 76 image assets`)
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 93 tests in 7.966s`, `OK (skipped=3)`)
  - `humanize-korean` 및 규격 점검: 양 페이지 S1 AI 티 패턴 `0건`, `C-11` 연결어미 쉼표 `0건`, 불필요한 `**` 볼드 `0건`, em dash `0건`, 인라인 백틱 누출 `0건`, 내부 링크 12건 모두 유효
  - 정적 HTML·사이트맵 확인: `affinity-diagram`(칩 6개·미리보기 3건) · `gap-analysis`(칩 8개·미리보기 3건) 모두 1번 정적 복사·카드 외부 최하단 독립 `.prompt-item__source`·`dist/sitemap.xml` 반영 확인
  - 브라우저 실시간 스크린샷 검증: `미확인(Unverified)` (정적 HTML DOM 대조로 확인)



---

## 후속 작업 · 상단 헤더 제목(`.page-title`) 조기 줄바꿈 UI 개선 (`assets/css/site.css`)
- **요청**: 상단 배너(`.page-intro`) 안에서 긴 페이지 제목이 가로 절반 지점에서 조기 줄바꿈되는 UI 이슈 원인 파악 및 수정.
- **위험도**: 높음 (High) - 공통 CSS `assets/css/site.css` 1줄 수정 (전체 177개 페이지 상단 헤더 적용 → 빌드·단위 테스트 + 실제 브라우저 데스크톱/모바일 교차 점검 + 독립 검증 `PASS` 확인)
- **승인 상태**: 원인 분석(`text-wrap: balance;`) 및 수정 계획 보고 후 사용자 명시적 승인("승인") 획득하여 반영 완료
- **변경 내역**:
  - `assets/css/site.css` (`L698`, `+1 -1`): `.page-title`의 `text-wrap: balance;` → `text-wrap: pretty;`로 변경 (기존 `.page-description` L709와 통일)
- **검증 결과**: PASS (브라우저 서브에이전트 `f038a50a-ea99-43f9-b7f2-e90215d08628` 데스크톱/모바일 교차 점검 PASS + 독립 상위 검증 서브에이전트 `8b230d8a-c0b1-43ba-a758-2cec88b56b99` 원샷 `PASS` + 로컬 Python `3.12.16` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 177`, `Assets: 86`, `Routes: 177`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 93 tests in 7.909s`, `OK (skipped=3)`)
  - 자산 동기화: `assets/css/site.css` == `dist/assets/css/site.css` (SHA-256 `41545566ab562471d102c16a404798d9e0a710a8252bb026dd1179b000a5fa7d` 일치)
  - 브라우저 실제 렌더링 교차 검증 (`http://localhost:8765`, 검증 완료 후 로컬 서버 종료):
    - 데스크톱(1280×800 · 1440×900): `/prompt-snippets/positive-no/` 1줄 가로 99% 채움(`거절·일정 조율 공식 (확인-사유-대안): 관계 상하지 않게` / `선 긋기`, `(확인-사유-대안):` 온전히 유지), `/prompt-snippets/habit-design/` 1~2줄 90~92% 채움, `/ai-assistant/grow-coach/` 및 `/` 1줄 정상, 가로 오버플로 0
    - 모바일(390×844): 4개 페이지 모두 자연스러운 줄바꿈 및 가로 오버플로 0 (`scrollWidth === 390`)



---

## 후속 작업 · 장문 페이지 제목 6종 1줄 맞춤 축약 (`data/` + 9개 마크다운 동기화)
- **요청**: 전체 177개 페이지 제목 길이 전수 조사 결과, 데스크톱 1280px 1줄 폭(`w ≈ 53~55`)을 초과하는 상위 6개 장문 제목을 추천안대로 간결하게 축약하고 메타데이터·연관 링크 동기화.
- **위험도**: 높음 (High) - `data/navigation.json` · `data/page-registry.json` 6건 타이틀 변경 및 9개 마크다운 파일 동기화
- **승인 상태**: 상위 6개 축약 표 제안 후 사용자 명시적 승인("친구 추천으로 전부 다듬어줘") 획득하여 반영 완료
- **변경 내역 (11개 파일, `+27 -27`)**:
  - `habit-design`: `습관 설계 3종: 시작·연결·즐거움으로 습관 만들기` (`w=115` → `w=43`)
  - `affinity-diagram`: `친화도법 (Affinity Diagram): 비슷한 생각끼리 묶어 추리기` (`w=73` → `w=53`)
  - `gap-analysis`: `갭 분석 (Gap Analysis): 바라는 모습과 현재 차이 보기` (`w=69` → `w=50`)
  - `learning-goal`: `학습 목표 (Learning Goal): 성과 부담 내려놓기` (`w=63` → `w=45`)
  - `positive-no`: `거절·일정 조율 공식: 관계 상하지 않게 선 긋기` (`w=63` → `w=45`)
  - `woop-if-then`: `WOOP & 실행 의도 (If-Then): 작심삼일 막는 대응 계획` (`w=60` → `w=53`)
  - 동기화 파일: `data/navigation.json`, `data/page-registry.json`, 위 6개 `.md` + 연관 링크 3개 `.md`(`grow-coaching.md`, `personal-okr.md`, `smart-goals.md`)
- **검증 결과**: PASS (독립 상위 검증 서브에이전트 `84e367ca-97bb-47fe-84a9-79e8112ece6d` 원샷 `PASS`, 잔존 옛 제목 `0`건 + 로컬 Python `3.12.16` 실행 검증)
  - `python3 scripts/build.py`: Exit code `0` (`Pages: 177`, `Assets: 86`, `Routes: 177`)
  - `python3 scripts/build.py --check`: Exit code `0`
  - `python3 scripts/audit_prompts.py --strict`: Exit code `0` (`Audited 177 markdown pages and 76 image assets`)
  - `python3 -m unittest discover -s tests`: Exit code `0` (`Ran 93 tests in 7.978s`, `OK (skipped=3)`)
  - 브라우저 실시간 스크린샷 검증: `미확인(Unverified)` (직전 `.page-title` `text-wrap: pretty` 브라우저 검증 + 정적 HTML 6종 전수 대조로 확인)
