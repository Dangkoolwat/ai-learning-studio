# 2026-12-26 작업 로그 (Gemini Neon)

## 작업 개요
- 요청: `@sauryalogs` X 게시물("HOW TO PROTECT YOUR BRAIN IN THE AGE OF AI") 검토 결과에 따른 1·2·3순위 콘텐츠 전체 보강 및 `humanize-korean` 윤문 적용.
- 승인 범위: 신규 3건(`ai-delegation-matrix.md`, `think-refine-validate.md`, `trv-thinking-partner.md`), 수정 5건(`metacognition-sycophancy.md`, `references.md`, `prompt-snippets.md`, `data/navigation.json`, `data/page-registry.json`) + 독립 검증에서 발견된 건수 동기화 누락 1건(`pages/sections/thinking-with-ai.md:267`, `68건` -> `75건`).

## 주요 변경 내역
1. **1순위 (신규 스니펫 2종)**
   - `pages/sections/prompt-snippets/ai-delegation-matrix.md` (`prompt-snippets-ai-delegation-matrix`, `order: 233`, 그룹: `🎯 목표 & 실행`)
   - `pages/sections/prompt-snippets/think-refine-validate.md` (`prompt-snippets-think-refine-validate`, `order: 234`, 그룹: `🔍 검토 & 문제 찾기`)
2. **2순위 (메타인지 07강 · 출처 최신화)**
   - `pages/sections/thinking-with-ai/metacognition-sycophancy.md`: 2025~2026 실증 연구(Bastani 외 2025, Shen & Tamkin 2026, Lee 외 2025, Cheng 외 2026)와 프리프린트/연구 한계(Kosmyna 외 2025), 억지 반론 방지 단서 및 신규 페이지 상호 링크 추가.
   - `pages/sections/thinking-with-ai/references.md`: 1차 문헌 `[69]`~`[75]` 7편 추가(총 75건).
   - `pages/sections/thinking-with-ai.md:267`: `참고 문헌 68건` -> `75건` 동기화.
3. **3순위 (신규 AI 지침서 1종)**
   - `pages/sections/ai-assistant/trv-thinking-partner.md` (`ai-assistant-trv-thinking-partner`, `order: 235`)
4. **허브 및 데이터 동기화**
   - `pages/sections/prompt-snippets.md`, `data/navigation.json`, `data/page-registry.json`

## `humanize-korean` 윤문 점검 요약
- 쉬운 일상어 우선, 전문 용어 첫 등장 시 괄호 원어 병기, 불필요한 볼드(`**`) 최소화.
- 잔존 S1 AI 티 패턴 0건, em/en 대시(`—`, `–`, `―`) 0건.
- 1차 검증 수치·서지·고유명사·프롬프트 인라인 칩 문법 100% 보존.

## 검증 결과
- 정적 빌드: `python3 scripts/build.py` (exit 0, `Pages: 251`, `Assets: 132`, `Routes: 251`)
- 프롬프트 감사: `python3 scripts/audit_prompts.py` 및 `--strict` (exit 0, 251 markdown pages, 122 image assets, 0 errors, 0 warnings)
- 테스트 스위트: `python3 -m unittest discover -s tests` (exit 0, `Ran 97 tests ... OK (skipped=3)`)
- 브라우저 교차 점검: 5개 페이지 모두 HTTP 200, 콘솔 에러 없음, `.practice-step-card` 및 `.prompt-item__source` 분리 정상, `references` `[69]`~`[75]` 정상, `span.itc` 인라인 스마트 칩 정상(`ai-delegation-matrix`: 5개, `think-refine-validate`: 4개, `metacognition-sycophancy`: 2개).
- 독립 읽기 전용 검증: 초회 검증에서 `pages/sections/thinking-with-ai.md:267` 건수 불일치(`68건` vs `75건`) 1건 탐지 → 즉시 수정 후 `build.py` 재실행 완료.
- Git 커밋/푸시: 미실행 (사용자 지시 없음).

## 추가 보완 (비차단 참고 메모 반영)
- `pages/sections/thinking-with-ai/metacognition-sycophancy.md`: 억지 트집 금지·약한 반론 표시 제약을 상단 규칙 줄로 올리고, 4번 출력 항목을 `4. 내가 맞게 잡은 핵심 1가지`로 정리.
- `pages/sections/prompt-snippets/ai-delegation-matrix.md` · `think-refine-validate.md`: "함께 사용하면 좋은 프롬프트"의 자기 자신 링크를 제거하고 보완 페이지 중심으로 정리.

---

## 작업 2: 컨설팅 구조화 분석 모델 콘텐츠 확장 (신규 9종 + 기존 2종 보강)
- 요청: `@Ivybest666` X 게시물("麦肯锡与顶级顾问的结构化分析模型") 검토 결과 반영, `image-ai` 제외 **3번 모두 진행** (Phase 1 신규 4종 + Phase 2 신규 5종 + 기존 2종 보강).
- 승인 범위:
  - 신규 9종 (`pages/sections/prompt-snippets/`, 모두 `type: static-prompt`):
    - `mece-breakdown.md` (`order: 236`, 그룹: `✍️ 정리 & 표현`)
    - `pyramid-principle.md` (`order: 237`, 그룹: `📣 설득 & 말하기·쓰기 공식`)
    - `sky-rain-umbrella.md` (`order: 238`, 그룹: `🔍 검토 & 문제 찾기`)
    - `hypothesis-driven.md` (`order: 239`, 그룹: `🔍 검토 & 문제 찾기`)
    - `fishbone-root-cause.md` (`order: 240`, 그룹: `🔍 검토 & 문제 찾기`)
    - `dynamic-swot.md` (`order: 241`, 그룹: `🧭 아이디어 & 판단`)
    - `porters-five-forces.md` (`order: 242`, 그룹: `🧭 아이디어 & 판단`)
    - `value-chain-analysis.md` (`order: 243`, 그룹: `🧭 아이디어 & 판단`)
    - `bcg-resource-matrix.md` (`order: 244`, 그룹: `🎯 목표 & 실행`)
  - 기존 보강 2종 (기존 `source` 및 frontmatter 보존):
    - `scqa-framework.md`: 결론 선행 도치형 `A-S-C-Q` 추가 프롬프트, 배경(S) 3초 합의 문장 TIP 추가, 자기 자신 링크를 `pyramid-principle`로 교체.
    - `five-whys.md`: 대표 프롬프트 3번 항목을 실수 방지 장치(포카요케) 기준으로 구체화, 피시본 연계 TIP 추가, 자기 자신 링크를 `fishbone-root-cause`로 교체.
  - 동기화: `data/navigation.json`, `data/page-registry.json`, `pages/sections/prompt-snippets.md`.

### 검증 결과
- 정적 빌드: `python3 scripts/build.py` (exit 0, `Pages: 260`, `Assets: 132`, `Routes: 260`)
- 프롬프트 감사: `python3 scripts/audit_prompts.py --strict` (exit 0, 260 markdown pages, 122 image assets, 0 errors, 0 warnings)
- 테스트 스위트: `python3 -m unittest discover -s tests` (exit 0, `Ran 97 tests ... OK (skipped=3)`)
- 마크다운 규격 검사: 11개 파일 em/en 대시 0건, 프롬프트 내 `**` 0건, `자유 입력`/`직접 입력` 0건, 자기 자신 링크 0건 (`hypothesis-driven.md` 한자 오타 `体检` 탐지 후 `점검`으로 즉시 수정·재빌드 완료)
- 브라우저 렌더링 점검 (`http://localhost:8765`, 임시 서버 종료 완료): `mece-breakdown`, `sky-rain-umbrella`, `dynamic-swot`, `hypothesis-driven`, `scqa-framework` 5개 페이지 모두 HTTP 200, 페이지 콘솔 에러 0건, `.prompt-item__source` 카드 바깥 분리 정상, 인라인 스마트 칩(`span.itc`) 및 미리보기 카드 노출 규칙 정상, 가로 스크롤 없음.
- 독립 읽기 전용 검증 (`research` 서브에이전트): **PASS** (3대 이진 판정 전부 통과, `image-ai`/`core/`/`templates/`/`assets/`/`scripts/`/`dist/` 무단 변경 없음).
- Git 커밋/푸시: 미실행 (사용자 지시 없음).
