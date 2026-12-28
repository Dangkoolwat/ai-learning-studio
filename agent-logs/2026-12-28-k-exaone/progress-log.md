# 진행 기록 · 2026-12-28

## 목표

`prompt-snippets` 섹션에 후발기업의 추격 전략을 다루는 한국어 `static-prompt` 페이지 `추격·도약의 세 가지 경로`를 추가하고, 내비게이션·페이지 레지스트리를 동기화한 뒤 빌드 검증과 커밋까지 진행한다.

## 변경 범위

- 신규 페이지: `pages/sections/prompt-snippets/catch-up-strategy.md`
- 내비게이션: `data/navigation.json`의 `prompt-snippets` 섹션, 갭 분석 다음에 신규 항목 추가
- 페이지 레지스트리: `data/page-registry.json`에 동일 제목·설명·경로로 등록

본문은 이근 교수의 두 저서와 추격 주기 연구의 문제의식을 소개하되, 세 가지 경로는 하나의 공식으로 단정하지 않고 비교 가능한 분석 틀로 제시한다. 쿠쿠홈시스 사례, 산업용 부품사와 장비 제조사의 가상 예제를 함께 배치했다.

## 검증

- `python3 scripts/build.py`: 완료. 291개 페이지, 291개 경로 렌더링.
- `python3 scripts/audit_prompts.py`: 완료. 291개 마크다운 페이지와 131개 이미지 자산 감사 통과.
- `git diff --check`: 통과.
- JSON 파싱 및 내비게이션·레지스트리 메타데이터 일치 확인: 통과.
- 생성 HTML의 내부 링크(`gap-analysis`, `catch-up-strategy`, `pre-mortem`, `blue-ocean-errc`) 확인: 통과.
- 본문의 금지 3인칭 대명사 및 em dash 표현 점검: 해당 없음.
