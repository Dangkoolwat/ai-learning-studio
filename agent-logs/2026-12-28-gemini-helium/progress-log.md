# 작업 로그 (2026-12-28 / Gemini Helium)

## 대상 및 요청
- 파일: `pages/sections/prompt-snippets/catch-up-strategy.md`
- 요청: 이근 교수 소개·업적, 추격 사이클(4단계·3가지 기회의 창·기술주기와 우회 전략), AI 시대 개인·기업 학습/성장 전략 응용 내용을 기존 내용에 보강 (자연스럽고 쉬운 한국어, 기존 톤 유지)

## 위험도
- **Low** (단일 마크다운 콘텐츠 보강, 템플릿·CSS·스키마·빌드 계약 변경 없음)

## 주요 변경 내용
1. `source` 메타데이터에 기존 출처 보존 + 추가 저서(《Schumpeterian Analysis of Economic Catch-up》, 《경제추격의 본질》, 《슘페터적 경제추격론》, 《혁신이 없으면 추격도 없다》) 병기
2. 이근(Keun Lee, 1960년생) 교수 직함 현행화(중앙대학교 경제학부 석학교수, 서울대 명예교수, 사단법인 경제추격연구소 이사장) 및 학문적 위상·주요 약력·대표 저서 요약 추가
3. 추격 사이클(Catch-up Cycle) 4단계 표, 3가지 기회의 창(기술적·수요적·제도/정책적), 기술주기(TCT)와 우회 전략(Detour) 보강
4. AI 시대 개인·기업 학습과 성장 응용 섹션 및 요약 체크리스트 표 신설
5. `## 상황별 추가 프롬프트` 섹션 신설 및 프롬프트 4종 추가 (AI 시대 우회 전략 2단계 설계, 세 가지 기회의 창 포착 점검, 선발자의 함정 자가 진단, 짧은 기술주기 vs 긴 기술주기 시간 배분)
6. 입문자 이해도 점검 및 일상 예제 대폭 보강 (카페·유선전화→스마트폰·작업 공간형 카페, 휴대폰 시장 4단계 표, 3가지 기회의 창 구체 예시, 스포츠 vs 신작 게임 비유 및 TCT 비교표, 직장인·1인 창작자·학생·기존 실무자 실전 예제 표)
7. 이근 교수의 최근 기고·전망서 논조 기반 AI 시대 관점 섹션(`## 이근 교수가 바라보는 AI 시대 · 따라가기에서 새 길 열기로`) 추가 (과거식 추격의 한계, 피지컬 AI·전 산업 생산성, 전략 순서와 제3의 공급처, AI 실업 공포 반박 및 재교육·안전망)
8. 제목(`추격·도약의 세 가지 경로 (이근)`) 동기화 및 `featured: true`(`추천` 배지) 반영 (`catch-up-strategy.md`, `data/page-registry.json`, `data/navigation.json`)
9. `blue-ocean-errc.md` 기준 `---` 카드 구분 재정비 (이론·AI 시대 관점·실전 예제·사용 시점·프롬프트 6종·함께 쓰면 좋은 프롬프트·`💡 AI 활용 TIP` 독립 카드화, 링크 문단 오삽입 `##` 제거, `AI 활용 TIP` 내용 보강)
10. 기존 `description`, `registry_id`, `type`, 세 가지 경로 해설, 사례, 대표 프롬프트 2종, AI 활용 TIP 핵심 내용 보존

## `humanize-korean` 윤문 점검 (Fast 모드 수동/자체 점검)
- `gap-analysis.md`, `pre-mortem.md` 등 기존 `prompt-snippets/` 문서의 친근한 설명체(`~습니다`, `~해요`, `~세요`)에 맞춰 전체 본문 어조 통일
- 번역투(`~에 대해`, `~를 통해`), 영어식 완료형(`~해 왔습니다`), 연결어미 뒤 불필요한 쉼표, 콜론 부제 헤딩(`경로추종: ...` → `경로추종 · ...`), 과도한 강조 어휘, 3인칭 대명사(`그는`·`그의`) 제거
- 기존 `title`, `description`, `registry_id`, `type`, 대표 프롬프트 2종, `AI 활용 TIP` 내용 그대로 보존

## 검증 결과 (최종)
- 제목 단계 경고(`HEADING_LEVEL_SKIP`: `h2 -> h4`) 발견 후 `### 이근 교수의 학문적 위상과 저서` → `##`, 추가 프롬프트 4종 라벨(`###` → `**...**`)로 수정
- `python3 scripts/build.py`: exit code `0` (Pages: 291, Assets: 141, Routes: 291)
- `python3 scripts/audit_prompts.py`: exit code `0` (경고 0건, 291개 마크다운 페이지·131개 이미지 에셋 통과)
- 미수정: 공통 템플릿·CSS·JS (최종 단계에서 `page-registry.json`, `navigation.json` 제목·`featured` 동기화 반영)

## 추가 작업: ‘해봤어?’ 병목 우회 (정주영) 신규 페이지 생성
- 신규 파일: `pages/sections/prompt-snippets/tanker-bypass.md` (`type: static-prompt`, `registry_id: prompt-snippets-tanker-bypass`)
- 메타데이터 동기화: `data/page-registry.json` (`order: 163`), `data/navigation.json` (`프롬프트 한 스푼` → `⚖️ 의사결정 & 비즈니스 전략`, `"featured": true`)
- 사실 확인: `워터바야호` → `워터베이호(Clear Water Bay)` 정정, 22만 6,000톤급(길이 322m·폭 45m·높이 27m), 1984년 서산 A지구 마지막 270m, 초속 8m 급류, 45개월 → 9개월, 약 280억 원 절감, “해봤어?” 세부 어록은 회고·구술 전승으로 구분 표기
- 구성: `---` 독립 카드 분리(서산 간척지 스토리, 3원리 비교표, AI 시대 일상 예제 표, 균형 잡힌 주의점, 언제 사용할까, 대표 프롬프트 2종, 추가 프롬프트 2종, 함께 쓰면 좋은 프롬프트, `💡 AI 활용 TIP`)

## 추가 작업: 개념도 2종 제작·WebP 최적화·삽입 + 가이드 업데이트
- `assets/images/prompt-snippets/tanker-bypass/concept.webp` (39.2KB): 정면 돌파(초속 8m 급류) vs 병목 우회(유조선 공법) 2단 비교 도해
- `assets/images/prompt-snippets/catch-up-strategy/concept.webp` (46.9KB): 경로추종 · 경로생략 · 경로창출 3카드 도해
- `tanker-bypass.md`: 직접 인용문 서술형 수정, 참고 문구 겸손하게 완화, 프롬프트 4종 `[핵심 원리]`·`[작성 규칙]` 보강
- `docs/prompt-page-guidelines.md`: 4절에 프롬프트 내부 `[핵심 원리]`·`[작성 규칙]` 명시 원칙(의무) 추가
- `docs/prompt-snippets-kr-cn-techniques.md`: 이근 교수 항목 `[x]` 체크
- `optimize_images.py --replace` 실행 중 함께 변환된 `assets/images/og-cover.png`는 `core/build_pipeline.py:490` 참조 보호를 위해 즉시 원상 복구 (`og-cover.webp` 삭제)

## 1차 배치(10개 페이지 · 38개 프롬프트) `[핵심 원리]`·`[작성 규칙]` 보강 완료
- 대상: `hwajaeng-mediation`, `jingbirok-postmortem`, `baduk-51-percent`, `anseol-research-analysis`, `frame-reversal-reply`, `saganwon-red-teaming`, `gi-seung-jeon-gyeol`, `change-level`, `scamper`, `detect-biases`
- 검증: `python3 scripts/build.py` (exit code 0, Pages 292, Assets 143, Routes 292), `python3 scripts/audit_prompts.py` (exit code 0, 경고 0건)
- 커버리지: `[핵심 원리]` 38/38 (100%), 명시적 규칙 헤더 37/38 (`gi-seung-jeon-gyeol` 4번은 번호 목록 1~3으로 구성됨)

## 2차 배치(10개 페이지 · 30개 프롬프트) `[핵심 원리]`·`[작성 규칙]` 보강 완료
- 대상: `lollapalooza-check`, `hammer-bias`, `follow-incentives`, `negative-capability`, `janusian-thinking`, `antifragile-barbell`, `circle-of-competence`, `margin-of-safety`, `outside-view-baserate`, `bayesian-expected-value`
- 검증: `python3 scripts/build.py` (exit code 0, Pages 292, Assets 143, Routes 292), `python3 scripts/audit_prompts.py` (exit code 0, 경고 0건)
- 커버리지: `[핵심 원리]` 30/30 (100%), 명시적 규칙 헤더 30/30 (100%)
- 누적 완료: **22 / 106개 페이지**

## 3차 배치(10개 페이지 · 31개 프롬프트) `[핵심 원리]`·`[작성 규칙]` 보강 완료
- 대상: `hanlons-razor`, `occams-razor`, `steelman`, `self-distancing`, `semantic-tree`, `thought-experiment`, `leverage-points`, `fixes-that-fail`, `power-law-focus`, `question-substitution`
- 검증: `python3 scripts/build.py` (exit code 0, Pages 292, Assets 143, Routes 292), `python3 scripts/audit_prompts.py` (exit code 0, 경고 0건)
- 커버리지: `[핵심 원리]` 31/31 (100%), 명시적 규칙 헤더 31/31 (100%)
- 누적 완료: **32 / 106개 페이지**

## 4차 배치(10개 페이지 · 39개 프롬프트) `[핵심 원리]`·`[작성 규칙]` 보강 완료
- 대상: `blue-ocean-errc`, `dynamic-swot`, `porters-five-forces`, `value-chain-analysis`, `bcg-resource-matrix`, `pyramid-principle`, `scqa-framework`, `mece-breakdown`, `pasona-persuasion`, `fishbone-root-cause`
- 검증: `python3 scripts/build.py` (exit code 0, Pages 292, Assets 143, Routes 292), `python3 scripts/audit_prompts.py` (exit code 0, 경고 0건)
- 커버리지: `[핵심 원리]` 39/39 (100%), 명시적 규칙 헤더 39/39 (100%)
- 누적 완료: **42 / 106개 페이지**

## 5차 배치(10개 페이지 · 40개 프롬프트) `[핵심 원리]`·`[작성 규칙]` 보강 완료
- 대상: `five-whys`, `affinity-diagram`, `mandalart`, `woop-if-then`, `grow-coaching`, `sky-rain-umbrella`, `kpt-retrospective`, `eisenhower-matrix`, `hypothesis-driven`, `iceberg-model`
- 검증: `python3 scripts/build.py` (exit code 0, Pages 292, Assets 143, Routes 292), `python3 scripts/audit_prompts.py` (exit code 0, 경고 0건)
- 커버리지: `[핵심 원리]` 40/40 (100%), 명시적 규칙 헤더 40/40 (100%)
- 누적 완료: **52 / 106개 페이지**

## 6차 배치(10개 페이지 · 32개 프롬프트) `[핵심 원리]`·`[작성 규칙]` 보강 완료
- 대상: `ai-delegation-matrix`, `ai-sycophancy-check`, `anchoring-reset`, `ask-better`, `audit-assumptions`, `bab-storytelling`, `backward-planning`, `beginners-mind`, `change-perspective`, `compare-analyze`
- 검증: `python3 scripts/build.py` (exit code 0, Pages 292, Assets 143, Routes 292), `python3 scripts/audit_prompts.py` (exit code 0, 경고 0건)
- 커버리지: `[핵심 원리]` 32/32 (100%), 명시적 규칙 헤더 32/32 (100%)
- 누적 완료: **62 / 106개 페이지**

## 7차 배치(10개 페이지 · 34개 프롬프트) `[핵심 원리]`·`[작성 규칙]` 보강 완료
- 대상: `confidence-calibration`, `continue-work`, `cross-check-docs`, `decision-journal`, `diagnose-first`, `effective-feedback`, `elevator-pitch`, `evaluate-tradeoff`, `experience-to-asset`, `explanatory-depth-check`
- 검증: `python3 scripts/build.py` (exit code 0, Pages 292, Assets 143, Routes 292), `python3 scripts/audit_prompts.py` (exit code 0, 경고 0건)
- 커버리지: `[핵심 원리]` 34/34 (100%), 명시적 규칙 헤더 34/34 (100%)
- 누적 완료: **72 / 106개 페이지**

## 8차 배치(10개 페이지 · 34개 프롬프트) `[핵심 원리]`·`[작성 규칙]` 보강 완료
- 대상: `facts-and-assumptions`, `feedback-loops`, `find-missing`, `find-problem`, `format-clearly`, `framing-flip`, `gap-analysis`, `get-ideas`, `habit-design`, `improve-results`
- 검증: `python3 scripts/build.py` (exit code 0, Pages 292, Assets 143, Routes 292), `python3 scripts/audit_prompts.py` (exit code 0, 경고 0건)
- 커버리지: `[핵심 원리]` 34/34 (100%), 명시적 규칙 헤더 34/34 (100%)
- 누적 완료: **82 / 106개 페이지**

## 9차 배치(10개 페이지 · 31개 프롬프트) `[핵심 원리]`·`[작성 규칙]` 보강 완료
- 대상: `lateral-thinking`, `learning-goal`, `listen-opposing`, `metacognitive-loop`, `multi-angle-expansion`, `multiple-perspectives`, `pareto-priority`, `personal-okr`, `positive-no`, `pre-mortem`
- 검증: `python3 scripts/build.py` (exit code 0, Pages 292, Assets 143, Routes 292), `python3 scripts/audit_prompts.py` (exit code 0, 경고 0건)
- 커버리지: `[핵심 원리]` 31/31 (100%), 명시적 규칙 헤더 31/31 (100%)
- 누적 완료: **92 / 106개 페이지**

## 10차 배치(10개 페이지 · 35개 프롬프트) `[핵심 원리]`·`[작성 규칙]` 보강 완료
- 대상: `prediction-gap-review`, `prep-framework`, `reduce-hallucination`, `refine-text`, `reflect-myself`, `research-briefing`, `reuse-content`, `review-answers`, `sbi-feedback`, `second-order-effect`
- 검증: `python3 scripts/build.py` (exit code 0, Pages 292, Assets 143, Routes 292), `python3 scripts/audit_prompts.py` (exit code 0, 경고 0건)
- 커버리지: `[핵심 원리]` 35/35 (100%), 명시적 규칙 헤더 35/35 (100%)
- 누적 완료: **102 / 106개 페이지**

## 11차 마무리(4개 페이지 · 14개 프롬프트 + `gi-seung-jeon-gyeol` 4번 라벨) 완료
- 대상: `smart-goals`, `star-framework`, `summarize-core`, `think-refine-validate`, `gi-seung-jeon-gyeol`(4번 `[작성 규칙]` 라벨 통일)
- 전체 전수 검증 결과:
  - `TOTAL PAGES`: **106 / 106**
  - `TOTAL PROMPT BLOCKS`: **368**
  - `PRINCIPLE COVERAGE`: **368 / 368 (100.0%)**
  - `RULES COVERAGE`: **368 / 368 (100.0%)**
  - `MISSING ITEMS`: **0**
- `python3 scripts/build.py`: exit code `0` (Pages: 292, Assets: 143, Routes: 292)
- `python3 scripts/audit_prompts.py`: exit code `0` (경고 0건)

## 추가 점검: `거장에게 배우는 글쓰기 원칙` (18개 페이지 · 39개 프롬프트)
- 전체 검토 결과: 대부분 구체적 규칙·금지 사항·출력 기준이 이미 잘 들어가 있어 일괄 보강 불필요
- 실익 있는 2곳만 다듬음:
  - `pages/sections/writing-masters/sejong-hunminjeongeum.md` 2번 (`[핵심 원리]` + `[작성 규칙]` 3각도 질문 명시)
  - `pages/sections/writing-masters/kim-jeonghui-debate-letter.md` 2번 (‘지음의 편지’ `[핵심 원리]` 1줄 추가)
- `python3 scripts/build.py`: exit code `0` (Pages: 292, Assets: 143, Routes: 292)
- `python3 scripts/audit_prompts.py`: exit code `0` (경고 0건)
