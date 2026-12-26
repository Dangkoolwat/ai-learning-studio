# 2026-12-27 작업 진행 로그 (Gemini Neon)

## 1. `/prompt-snippets/leverage-points/` 설명 보강 및 부연 설명 개편

- **요청 및 승인**: 사용자 요청으로 `/leverage-points/` 페이지의 부연 설명(`description`) 개선안 및 본문 보강안을 제안하고, 사용자 승인("전부 추천으로 업데이트, 브라우저 검증 생략") 후 반영함.
- **변경 파일**:
  - `pages/sections/prompt-snippets/leverage-points.md`
  - `data/page-registry.json` (`description` 동기화)
  - `data/navigation.json` (`description` 동기화)
- **주요 변경 내용**:
  - `description`을 추상적 번역투 문장에서 일상 체감형 문장으로 교체하고 레지스트리·내비게이션 3곳 동기화.
  - 도넬라 메도스 원전 12단계(12위 수치 ~ 1위 틀을 넘어서는 힘)를 실전 4층위로 묶은 매핑 표 추가.
  - 4개 층위별 작동 원리와 대표 사례(회의 쪼개짐·암스테르담 현관 전기 계량기·기본값 규칙·목표 전환 연쇄 효과) 보강.
  - `높은 지렛대일수록 조심할 2가지` 섹션 신설(권한별 출발점과 정책 저항, 반대 방향 밀기 반직관성).
  - 실전 예제 1(주간 회의)을 1층~4층 단계별 비교로 확장.
  - `추가 프롬프트 2: 높은 지렛대 실행 전 부작용·반발 점검하기` 추가(따옴표 자유 입력 칩·프리셋 드롭다운 규격 준수).
  - `humanize-korean` Fast 기준 점검(번역투·3인칭 대명사·불필요 볼드·연결어미 뒤 쉼표 제거 확인).
- **검증 증적**:
  - 검증 모드: 단일 세션 보상 검증 (`Self Compensatory`) — 사용자 요청에 따라 브라우저 검증 및 추가 서브에이전트 호출 생략.
  - 빌드: `python3 scripts/build.py` → Exit code `0` (Pages: 284, Assets: 132, Routes: 284).
  - 프롬프트 감사: `python3 scripts/audit_prompts.py` → Exit code `0` (284 pages, 122 image assets PASS).
  - 단위 테스트: `python3 -m unittest discover -s tests` → Exit code `0` (`Ran 112 tests, OK (skipped=6)`).
  - 정적 HTML 확인: `dist/prompt-snippets/leverage-points/index.html`에서 `.page-description`, `.lesson-table`, 인라인 콤보박스 칩(`data-type="text"`/`combo`), 미리보기 박스 분기, 카드 바깥 독립 `.prompt-item__source` 배치 확인.

## 2. `description` 문구 다듬기 반영

- **변경**: `적은 힘으로 문제를 푸는` → `적은 힘으로 문제를 풀 수 있도록` (`leverage-points.md`, `data/page-registry.json`, `data/navigation.json` 3곳 동기화)
- **검증**: `python3 scripts/build.py` 및 `python3 scripts/audit_prompts.py` 재실행 확인

## 3. `층위`·`1~4층` 표현 일상어(`단계`) 통일

- **변경**: `leverage-points.md` 내 `층위` 및 `1층~4층` 표현 전량 제거 → `원전 12가지` / `실전 4단계` (`1단계~4단계`)로 통일.
- **검증**: 잔여 `층` 0건 확인, `python3 scripts/build.py` 및 `python3 scripts/audit_prompts.py` 통과.

## 4. `multiple-perspectives/`를 `💡 발상 전환 & 아이디어` 최상단으로 이동

- **변경 파일**:
  - `data/navigation.json`: `prompt-snippets-multiple-perspectives`를 `💡 발상 전환 & 아이디어` 그룹 첫 항목으로 이동
  - `pages/sections/prompt-snippets.md`: `💡 발상 전환 & 아이디어` 가이드맵 링크 목록 맨 앞에 `[여러 관점에서 다시 보기](/prompt-snippets/multiple-perspectives/)` 배치
- **검증**: `python3 scripts/build.py`, `python3 scripts/audit_prompts.py`, `dist/prompt-snippets/index.html` 정적 확인 (브라우저 검증 생략)

## 5. `janusian-thinking.md` 정반합(변증법) 비교 내용 복원 및 보강

- **원인 확인**: `git log -p` 대조 결과, 직전 커밋(`b153dcbe`)의 스토리텔링 개편 과정에서 기존 본문에 있던 `정(正)·반(反)·합(合) 변증법`과의 출발점 차이 설명 문단이 누락되었음을 확인.
- **변경 파일**: `pages/sections/prompt-snippets/janusian-thinking.md`
  - `익숙한 '정(正)·반(反)·합(合)' 변증법과는 어떻게 다를까요?` 소절 추가(기존 핵심 문단 복원 + 실전 연결 설명 + 2행 비교표).
- **검증**: `python3 scripts/build.py` 및 `python3 scripts/audit_prompts.py` 통과 (브라우저 검증 생략).
