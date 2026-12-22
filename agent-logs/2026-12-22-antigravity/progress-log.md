# 작업 로그 (2026-12-22)

## 작업 개요
- **요청 내용**: AI Learning Studio 메인 랜딩 페이지(`pages/index.md`) 방향성을 "AI를 활용한 일의 효율"과 "AI 도움을 받아 내 이해도와 실력을 업데이트하는 성장" 두 축으로 확장 개편 및 `humanize-korean` 기반 윤문 적용.
- **위험도**: Low (랜딩 페이지 문구 및 메타 `description` 2개 파일 수정, 레이아웃/CSS/렌더러 변경 없음).

## 변경 내역
- [pages/index.md](../../pages/index.md)
  - 홈 `description` 및 도입부 문구를 "일의 효율 + 나를 계속 업데이트하는 법" 방향으로 개편 (사용자 확정 2번 문장 반영).
  - `여기서 할 수 있는 일`에 쉬운 비유·예시 이해 및 실력 점검 항목 추가.
  - `어디서 시작하면 좋나요?`를 두 가지 목적별 하위 섹션으로 재구성하고, 메뉴명(`프롬프트 단계별 체험하기`, `바로 써보기`, `나만의 AI 만들기`, `이미지 만들기`)과 `Gemini 스킬(Skills)` 표기를 현행화.
  - `처음 방문한 분께`에 학습용 추천 페이지(`/prompt-snippets/change-level/`, `/ai-assistant/active-recall-tutor/`) 링크 추가.
- [data/page-registry.json](../../data/page-registry.json)
  - `home` 페이지 `description`을 `pages/index.md`와 동기화.

## 검증 결과
- `python3 scripts/build.py`: **PASS** (exit code 0, 16/16 단계 통과, Pages: 141 / Assets: 86 / Routes: 141).

## 2차 윤문 반영 (번역투·수동태 전면 제거)
- **요청 내용**: 전체 문장에서 피동형(`준비된`, `완성되는`, `관련된`, `~해집니다`) 및 영어식 번역투·관형절 어순을 전면 제거하고, 사용자 확정 문구(`AI와 함께 일은 더 수월하게 처리하고...`)로 통일.
- **변경 파일**:
  - [pages/index.md](../../pages/index.md): 전 문장 능동태 및 한국어 자연 어순으로 교정 반영.
  - [data/page-registry.json](../../data/page-registry.json): `home` 페이지 `description` 동기화.
- **검증 결과**: `python3 scripts/build.py` 재실행 검증 완료.

## 3차 문단 다듬기 반영
- **요청 내용**: 도입부 마지막 두 문장을 학습자 시점의 자연스러운 흐름(`...확실히 이해하고 넘어갈 때 큰 도움이 됩니다. 더불어 이곳에서는 AI를 활용해 일의 효율을 높이는 법과 나를 계속 업데이트하는 법을 함께 배울 수 있습니다.`)으로 수정.
- **변경 파일**: [pages/index.md](../../pages/index.md)
- **검증 결과**: `python3 scripts/build.py` 실행 검증 완료.

## 4차 사이트 본래 기획 의도 및 확장 방향 반영
- **요청 내용**: 사이트 본래 출발점(강의 외 스스로 프롬프트를 다듬고 연습하는 실습 공간, 일상 편리함·업무 효율 향상)과 확장 방향(`'해 줘'` 의존이 아닌 생각하는 힘·학습법 향상)을 능동태 문장으로 반영한 제안 문구 전체 적용.
- **변경 파일**:
  - [pages/index.md](../../pages/index.md): 상단 `description` 및 도입부 2개 문단 업데이트.
  - [data/page-registry.json](../../data/page-registry.json): `home` 페이지 `description` 동기화.
- **검증 결과**: `python3 scripts/build.py` 실행 검증 완료.

## 5차 예제 프롬프트 활용 효과 4가지 추가 (방식 A 반영)
- **요청 내용**: 정의 부분(`# AI Learning Studio`)에 다양한 예제 프롬프트를 내 상황에 맞게 바꿔 써 볼 때 얻는 4가지 실제 효과(질문의 기준 세우기, 막막함 없이 바로 응용하기, 생각의 주도권 쥐기, AI 활용 시야 넓히기)를 방식 A(4줄 항목형)로 반영.
- **변경 파일**: [pages/index.md](../../pages/index.md)
- **검증 결과**: `python3 scripts/build.py` 실행 검증 완료.

## 6차 `여기서 할 수 있는 일` 섹션 업데이트 (안 2 반영)
- **요청 내용**: 하단 메뉴 설명과의 문구 중복을 제거하고 현재 사이트의 전체 학습 범위(패턴 전후 비교, 문장 속 선택지 조립, 내 눈높이 학습, 사고력 훈련, 나만의 전담 AI 세팅, 이미지 프롬프트 완성)를 능동태 `항목: 설명` 형식으로 개편.
- **변경 파일**: [pages/index.md](../../pages/index.md)
- **검증 결과**: `python3 scripts/build.py` 실행 검증 완료.

## 7차 `여기서 할 수 있는 일` 간결형(안 1)으로 전환
- **요청 내용**: 상·하단 `항목: 설명` 블록과의 호흡 중복을 피하고 더 간결하게 읽히도록 `여기서 할 수 있는 일`을 안 1(한 줄 행동형)으로 변경.
- **변경 파일**: [pages/index.md](../../pages/index.md)
- **검증 결과**: `python3 scripts/build.py` 실행 검증 완료.

## 8차 도입부 첫 문단 연결 다듬기 (안 1 반영)
- **요청 내용**: 도입부 첫 두 문장을 한 문단·한 문장(`~실습 공간으로, 처음에는...`)으로 연결하면서 `프롬프트를 다듬으며 / 직접 고쳐 보며` 표현 중복과 `4가지` 띄어쓰기 정리.
- **변경 파일**: [pages/index.md](../../pages/index.md)
- **검증 결과**: `python3 scripts/build.py` 실행 검증 완료.
