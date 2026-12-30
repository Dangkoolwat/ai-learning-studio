# 진행 로그 — 2026-12-30 (Gemini Helium)

## 작업 개요
- 요청: `프롬프트 한 스푼: 한국·중국 유래 기법 추가 백로그`의 **P3. 손자병법 오사칠계(五事七計) 승산 진단** 페이지 초안 작성 및 첨부 이미지 2장 WebP 변환·연결 (`humanize-korean` 윤문 + 주요 개념 한자·영어 원어 병행 표기)
- 위험도: 중간 (Medium)
- 검증 모드: 단일 세션 보상 검증 (`Self Compensatory`) — 브라우저 렌더링·실제 복사 버튼 동작은 미확인

## 변경 파일 목록
- 신규: `pages/sections/prompt-snippets/sunzi-five-factors.md`
- 신규: `assets/images/prompt-snippets/sunzi-five-factors/concept.webp` (`1400×787`, `46.5 KB`, Pillow WebP q=88, method=6)
- 신규: `assets/images/prompt-snippets/sunzi-five-factors/overview-banner.webp` (`1400×787`, `55.3 KB`, Pillow WebP q=88, method=6)
- 수정: `data/navigation.json` (`prompt-snippets` → `⚖️ 의사결정 & 비즈니스 전략` 그룹 항목 추가)
- 수정: `data/page-registry.json` (`order: 279`, 제목·설명문 navigation과 동기화)
- 수정: `docs/prompt-snippets-kr-cn-techniques.md` (P3 완료 체크 및 진행 현황 표 갱신)
- 수정: `docs/prompt-snippets-visual-checklist.md` (문서 108개, 이미지 반영 89개 페이지/93장, 체크리스트 외 46개 갱신)

## 출처 및 원문 검증
- 손무(孫武), 《손자병법(孫子兵法)》 제1편 시계편(始計篇) 오사(五事: 道·天·地·將·法)·칠계(七計: 主孰有道·將孰有能·天地孰得·法令孰行·兵衆孰強·士卒孰練·賞罰孰明)
- 제4편 군형편(軍形篇) 선승구전(「勝兵先勝而後求戰，敗兵先戰而後求勝」)
- 제3편 모공편(謀攻篇) 지피지기(「知彼知己，百戰不殆」)
- `humanize-korean` 스킬 적용: 초안 내 연결어미 뒤 쉼표 1건(`낮고, 도입 뒤`) 수정 완료, 3인칭 대명사 0건, 번역투 0건, 프롬프트 내 불필요 볼드 0건, `"[자유 입력]"` 0건 확인

## 검증 결과
- `python3 scripts/build.py`: **PASS** (종료 코드 `0`, `Pages: 296`, `Assets: 227`, `Routes: 296`)
- `python3 scripts/audit_prompts.py`: **PASS** (종료 코드 `0`, 296개 마크다운·217개 이미지 감사 통과)
- `python3 -m unittest tests/test_image_assets.py`: **PASS** (6 tests `OK`, `og-cover.png` `103.5K` 손상 없음)
- HTML 구조 대조(`sunzi-five-factors` vs `hwajaeng-mediation`): `prompt-item__source` 2개, `<img>` width/height(`1400×787`) 2장 정상 출력, `has_preview_box: True` 일치

## 미확인 / 참고 사항
- `[미확인(Unverified)]` 브라우저 실화면(데스크톱·390px 모바일) 렌더링과 프롬프트 복사 버튼·인라인 콤보박스 동작은 이번 세션에서 브라우저 미실행으로 미확인.
- 첨부 원본 2장 우하단에 미세한 Gemini 반짝이 워터마크가 남아 있음 (원본 훼손 방지를 위해 별도 크롭/리터칭 없이 변환).
- `git commit` 및 `git push`는 사용자 지시 없으므로 미실행.
- 후속 수정: 본문 렌더러가 `>` 인용문과 인라인 백틱을 변환하지 않고 원문(`&gt;`, `` ` ``)으로 노출하는 문제 4곳 수정 완료 (`sunzi-five-factors.md`).

## 추가 작업: 뗏목의 비유(筏喩) 등록 및 아이디어 문서 정리
- 신규: `pages/sections/prompt-snippets/raft-simile.md`, `assets/images/prompt-snippets/raft-simile/concept.webp` (`1400×787`, `42.5 KB`), `overview-banner.webp` (`1400×787`, `52.6 KB`)
- 신규: `docs/buddhist-thinking-ideas.md`, `docs/chinese-classics-life-wisdom-ideas.md`
- 수정: `data/navigation.json`, `data/page-registry.json` (`order: 281`, 한강 항목 미스테이징 유지), `docs/prompt-snippets-visual-checklist.md` (109개 문서, 90개 페이지 / 95장, 체크리스트 외 47개)
- 출처 검증(웹 검색 기준): 《중부》 제22경 〈뱀의 비유 경(MN 22)〉, 《금강경》 제6품 〈정신희유분〉(`汝等比丘 知我說法 如筏喩者 法尙應捨 何況非法`), 《상응부》 〈화살의 경(SN 36.6)〉, 《장부》 〈대반열반경(DN 16)〉. 리뷰 5항목 반영 및 문장 다듬기 완료.

## 추가 작업: 제목·메뉴 라벨 가이드라인 수립 및 11건 통일 정비
- 수정: `docs/content-guidelines.md` (`5. 제목 및 메뉴 라벨 작성 가이드라인` 추가)
- 수정: `뗏목의 비유(筏喩) · 도구 점검 (불교)` 포함 11개 항목 제목 통일 (`data/navigation.json`, `data/page-registry.json`, 관련 `pages/` 및 `docs/` 총 24개 파일, `build.py`·`audit_prompts.py` 재검증 완료)

## 추가 작업: AI 시대 바둑 2부작 (이세돌·신진서 9단) 반영
- 신규: `pages/sections/prompt-snippets/lee-sedol-move-78.md`, `assets/images/prompt-snippets/lee-sedol-move-78/concept.webp` (`37.3 KB`) · `overview-banner.webp` (`54.9 KB`)
- 신규: `pages/sections/prompt-snippets/shin-jinseo-ai-study.md`, `assets/images/prompt-snippets/shin-jinseo-ai-study/concept.webp` (`35.9 KB`) · `overview-banner.webp` (`54.9 KB`)
- 신규: `docs/baduk-thinking-ideas.md`, `docs/recommended-figures-ideas.md`
- 수정: `data/navigation.json` (이세돌: `💡 발상 전환 & 아이디어`, 신진서: `🧠 인지 편향 & 메타인지`), `data/page-registry.json` (`order: 282`, `283`), `docs/prompt-snippets-visual-checklist.md` (111개 문서, 92개 페이지 / 99장, 체크리스트 외 49개)
