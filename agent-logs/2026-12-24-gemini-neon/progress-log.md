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
  - `dist/index.html:997`: 수정 문구 및 `mailto:` 링크 정상 렌더링 확인
