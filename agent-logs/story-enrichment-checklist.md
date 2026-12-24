# 콘텐츠 스토리 보충 체크리스트

> 사이트 내 인물·기법·용어 배경 스토리 보강 작업 대장입니다.  
> 완료된 항목은 `[x]`로 표시하며, 상세 빌드·검증 로그는 날짜별 `agent-logs/YYYY-MM-DD-*/progress-log.md`에 기록합니다.

## 기본 작성 원칙 (합의 기준)
- 어린 학생도 술술 읽히는 쉬운 일상 장면 도입 + 담백한 사실 중심 서술 (기름기·과장·`수업` 표현 제외)
- 역사·인물 일화는 자연스러운 전언 어미(`~했다고 합니다`, `~전해집니다`) 사용, 미확인 사실·번역서 제목 추측 금지
- 모든 초안은 제시 전 `humanize-korean` Fast 모드 기준 점검 (`그가`/`그는` 대명사·번역투·연결어미 뒤 쉼표 C-11·불필요한 `**` 볼드·이모지 0건)
- 항목별 사용자 사전 승인 후 수정 → `build.py` · `--check` · `audit_prompts.py --strict` · `unittest` · 독립 검증 `PASS` 확인

---

## 선행 완료분
- [x] `thinking-with-ai/mental-models.md` — 찰리 멍거 소개 보강 (`0eb9fcf`)
- [x] `prompt-snippets/` 1번 그룹 7종 (`edd85ba`)
- [x] `prompt-snippets/` 2번 그룹 24종 (`fb5f69d`, `f1fbf2b`, `0d11156`, `8e593db`, `7e25eed`)

---

## 추가 보강 · 1그룹: 핵심 우선순위 (4곳)
- [x] **1-1.** `pages/sections/prompt-snippets/experience-to-asset.md` — 나발 라비칸트(Naval Ravikant) · 고유 지식·레버리지 (2026-12-24 완료)
- [x] **1-2.** `pages/sections/ai-assistant/active-recall-tutor.md` — Active Recall(능동 회상) · 망각곡선·인출 연습 (2026-12-24 완료)
- [x] **1-3.** `pages/sections/prompt-patterns/persona.md` — 페르소나(Persona) 패턴 · 연극 가면 어원 (2026-12-24 완료)
- [x] **1-4.** `pages/sections/prompt-patterns/flipped-interaction.md` — 뒤집힌 대화(Flipped Interaction) 패턴 (2026-12-24 완료)

## 추가 보강 · 2그룹: 이미지 AI 미술·디자인 이야기 (5곳)
- [x] **2-1.** `pages/sections/image-ai/palette-knife-impasto.md` — 임파스토(Impasto) · 팔레트 나이프 (2026-12-24 완료)
- [x] **2-2.** `pages/sections/image-ai/paper-collage.md` — 콜라주(Collage) · 피카소·브라크 (2026-12-24 완료)
- [x] **2-3.** `pages/sections/image-ai/recipe-infographic.md` — 인포그래픽(Infographic) (2026-12-24 완료)
- [x] **2-4.** `pages/sections/image-ai/color-portrait.md` — 추상 색면·색채 초상 (2026-12-24 완료)
- [x] **2-5.** `pages/sections/image-ai/crayon-travel-poster.md` — 크레용화 유래 (2026-12-24 완료)

## 추가 보강 · 3그룹: 프롬프트 패턴 주요 낯선 패턴 (4곳)
- [x] **3-1.** `pages/sections/prompt-patterns/cognitive-verifier.md` — 인지 검증자(Cognitive Verifier) (2026-12-24 완료)
- [x] **3-2.** `pages/sections/prompt-patterns/meta-language-creation.md` — 메타 언어(Meta Language) (2026-12-24 완료)
- [x] **3-3.** `pages/sections/prompt-patterns/reflection.md` — 성찰(Reflection) (2026-12-24 완료)
- [x] **3-4.** `pages/sections/prompt-patterns/visualization-generator.md` — 시각화 생성(Visualization Generator) (2026-12-24 완료)

## 추가 보강 · 4그룹: 기타 선택 후보 (5곳)
- [x] **4-1.** `pages/sections/ready-to-use/film-analysis.md` — 미장센(Mise-en-scène) (2026-12-24 완료)
- [x] **4-2.** `pages/sections/ready-to-use/photo-analysis.md` — 삼분할 구도(Rule of Thirds) (2026-12-24 완료)
- [x] **4-3.** `pages/sections/ai-assistant/hallucination-minimizer.md` — 할루시네이션 안내 보강/연결 (2026-12-24 완료)
- [x] **4-4.** `pages/sections/prompt-snippets/multi-angle-expansion.md` / `find-missing.md` — 수평적 사고·사각지대 (2026-12-24 완료)

## 추가 보강 · 5그룹: 손금 인포그래픽 & 프롬프트 패턴 잔여 10종 (11곳)
- [x] **5-1.** `pages/sections/image-ai/palmistry-infographic.md` — 손금 보기(Palmistry) & 인포그래픽 (2026-12-24 완료)
- [x] **5-2.** `pages/sections/prompt-patterns/template.md` — 출력 틀 지정하기(Template) (2026-12-24 완료)
- [x] **5-3.** `pages/sections/prompt-patterns/recipe.md` — 중간 단계 채우기(Recipe) (2026-12-24 완료)
- [x] **5-4.** `pages/sections/prompt-patterns/question-refinement.md` — 질문 다듬기(Question Refinement) (2026-12-24 완료)
- [x] **5-5.** `pages/sections/prompt-patterns/alternative-approaches.md` — 다른 방법 제안받기(Alternative Approaches) (2026-12-24 완료)
- [x] **5-6.** `pages/sections/prompt-patterns/fact-check-list.md` — 사실 확인 목록 뽑기(Fact Check List) (2026-12-24 완료)
- [x] **5-7.** `pages/sections/prompt-patterns/context-manager.md` — 대화 맥락 지정하기(Context Manager) (2026-12-24 완료)
- [x] **5-8.** `pages/sections/prompt-patterns/game-play.md` — 게임으로 연습하기(Game Play) (2026-12-24 완료)
- [x] **5-9.** `pages/sections/prompt-patterns/infinite-generation.md` — 계속 생성하기(Infinite Generation) (2026-12-24 완료)
- [x] **5-10.** `pages/sections/prompt-patterns/output-automater.md` — 실행 스크립트 자동화(Output Automater) (2026-12-24 완료)
- [x] **5-11.** `pages/sections/prompt-patterns/refusal-breaker.md` — 거절 원인 파악하기(Refusal Breaker) (2026-12-24 완료)
