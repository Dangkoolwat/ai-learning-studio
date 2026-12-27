# 2026-12-27 (Gemini Helium) 작업 로그

## 블루오션 ERRC 그리드 페이지 및 개념도 추가

### 변경 파일
- `pages/sections/prompt-snippets/blue-ocean-errc.md` (신규): `static-prompt` 유형, 김위찬·르네 마보안 《블루오션 전략》(2005/2015) 출처 검증 및 `humanize-korean` 윤문 기준 반영
- `assets/images/prompt-snippets/blue-ocean-errc/concept.webp` (신규): ERRC 4칸 개념도 생성 및 WebP 최적화 (328.2KB → 32.4KB)
- `data/navigation.json`: `prompt-snippets`의 `⚖️ 의사결정 & 비즈니스 전략` 그룹에 `blue-ocean-errc` 추가 (`featured: true`)
- `data/page-registry.json`: `order: 270` 등록 및 제목·설명문 동기화
- `docs/prompt-snippets-kr-cn-techniques.md`: P1 항목 완료 처리 및 진행 현황 표 갱신

### 주의 및 복구 내역
- `python3 scripts/optimize_images.py --replace` 실행 중 기존 `assets/images/og-cover.png`가 의도치 않게 `og-cover.webp`로 변환됨 → `git checkout -- assets/images/og-cover.png` 및 `rm -f assets/images/og-cover.webp`로 즉시 원상 복구 후 재빌드 검증
- 기존 워크트리의 `docs/thinking-with-ai-eastern-ideas.md` 수정분은 건드리지 않음

### 검증 결과
- `python3 scripts/audit_prompts.py`: exit code 0 (286개 마크다운 페이지, 127개 이미지 에셋 통과)
- `python3 scripts/build.py`: exit code 0 (Pages: 286, Routes: 286, Assets: 137)
- `git status --short` 범위 점검: 작업 대상 파일만 변경됨
- 브라우저 시각 확인: `미확인(Unverified)` (로컬 정적 서버 기반 실화면 확인은 별도 미실행; 필요 시 브라우저 확인 가능)

## 후속 보강 (초보 창업자 주의사항 추가)
- `pages/sections/prompt-snippets/blue-ocean-errc.md`: 중간에 `# 처음 사업에 뛰어드는 분이라면 이것만 참고하세요` 섹션(기존 사업자용 도구임과 함정 3가지 + 수요 검증 → 작은 판매 → ERRC 순서)과 `# 💡 AI 활용 TIP` 주의 한 줄 추가

## P4a. 화쟁 중재 분석 (원효대사) 추가
- `pages/sections/prompt-snippets/hwajaeng-mediation.md` (신규): `static-prompt` 유형, 원효대사 존칭 적용, 해골물/일체유심조 및 《십문화쟁론》 스토리텔링 보강, 강철인간 논증·야누스 사고와 역할 구분
- `assets/images/prompt-snippets/hwajaeng-mediation/concept.webp` (신규): 원효대사 화쟁 3단계 중재 흐름 개념도 (WebP 변환, `og-cover.png` 보호 위해 해당 파일만 변환)
- `data/navigation.json`: `⚖️ 의사결정 & 비즈니스 전략` 그룹(`blue-ocean-errc` 직후)으로 이동 (`featured: true`), `화쟁(和諍)`·`《십문화쟁론(十門和諍論)》` 한자 병기 통일
- `data/page-registry.json`: `order: 271` 등록 및 제목·설명문 동기화
- `docs/prompt-snippets-kr-cn-techniques.md`: P4a 항목 완료 처리 및 진행 현황 표 갱신

## 돌부처 이창호 9단 '51%와 두터움' 추가
- `pages/sections/prompt-snippets/baduk-51-percent.md` (신규): `static-prompt` 유형, 《이창호의 부득탐승(不得貪勝)》(라이프맵, 2011) 및 2005년 상하이 대첩 5연승 스토리텔링 반영, 프레임 역전 응수·안전마진과 역할 구분
- `assets/images/prompt-snippets/baduk-51-percent/concept.webp` (신규): 100:0 난전 → 51%·두터움 전환 개념도 (WebP 변환, `og-cover.png` 보호 위해 해당 파일만 변환)
- `data/navigation.json`: `⚖️ 의사결정 & 비즈니스 전략` 그룹(`hwajaeng-mediation` 직후)에 추가 (`featured: true`)
- `data/page-registry.json`: `order: 272` 등록 및 제목·설명문 동기화
- `docs/prompt-snippets-kr-cn-techniques.md`: 해당 항목 완료 처리 및 검증 메모 갱신

## 류성룡 징비록(懲毖錄) 실패 회고 추가
- `pages/sections/prompt-snippets/jingbirok-postmortem.md` (신규): `static-prompt` 유형, 《징비록(懲毖錄)》(1598~1604, 국보 제132호) 및 《시경(詩經)》 「소비편(小毖篇)」 '여기징이비후환(予其懲而毖後患)' 출처 검증 반영, KPT·사전 부검과 역할 구분
- `assets/images/prompt-snippets/jingbirok-postmortem/concept.webp` (신규): 생성 이미지의 `毖` 한자 획 왜곡이 발견되어 Pillow + `AppleSDGothicNeo.ttc`로 정밀 렌더링 (50.6KB)
- `data/navigation.json`: `🪞 회고 & 경험 자산화` 그룹(`prediction-gap-review` 직후)에 추가 (`featured: true`)
- `data/page-registry.json`: `order: 273` 등록 및 제목·설명문 동기화
- `docs/prompt-snippets-kr-cn-techniques.md`: 징비록 항목 및 P4 진행 현황 표 완료 처리

## 기승전결(起承轉結) 4단 구성 추가
- `pages/sections/prompt-snippets/gi-seung-jeon-gyeol.md` (신규): `static-prompt` 유형, 당나라 한시 절구(絶句)·맹호연 《춘효(春曉)》 유래와 '기-승-승-결' 실패 진단, PREP·SCQA·피라미드 원칙과 용도 비교 반영
- `assets/images/prompt-snippets/gi-seung-jeon-gyeol/concept.webp` (신규): Pillow + `AppleSDGothicNeo.ttc`로 정밀 렌더링 (51.9KB, `전(轉)` 카드 강조)
- `data/navigation.json`: `📣 말하기 · 설득 · 응수` 그룹(`frame-reversal-reply` 직후)에 추가 (`featured: true`)
- `data/page-registry.json`: `order: 274` 등록 및 제목·설명문 동기화
- `docs/prompt-snippets-kr-cn-techniques.md`: 기승전결 항목 완료 처리
