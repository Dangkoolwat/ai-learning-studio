# 데이터 및 콘텐츠 가이드라인

이 문서는 **AI Learning Studio** 프로젝트의 데이터 구조, 파일 배치, 데이터 작성 원칙을 다룹니다.

---

## 1. 디렉토리 및 데이터 구조

```text
data/
├─ navigation.json       # 사이트 전체 내비게이션 메뉴 및 계층 구조
└─ page-registry.json    # 정적 페이지 등록 레지스트리 및 메타데이터

pages/
├─ index.md              # 메인 랜딩 페이지 마크다운
└─ sections/             # 섹션 허브 및 카테고리별 강의/프롬프트 마크다운 (.md)
   ├─ ai-assistant.md    # AI 어시스턴트 섹션 허브
   ├─ ai-assistant/      # AI 어시스턴트 상세 페이지 디렉토리
   ├─ ai-practice.md     # AI 실전 연습 섹션 허브
   ├─ ai-practice/       # AI 실전 연습 상세 페이지 디렉토리
   ├─ image-ai.md        # 이미지 AI 섹션 허브
   ├─ image-ai/          # 이미지 AI 상세 페이지 디렉토리
   ├─ prompt-snippets.md # 프롬프트 모음 섹션 허브
   ├─ prompt-snippets/   # 프롬프트 모음 상세 페이지 디렉토리
   ├─ ready-to-use.md    # 바로 쓰는 실전 프롬프트 섹션 허브
   └─ ready-to-use/      # 바로 쓰는 실전 프롬프트 상세 페이지 디렉토리

templates/
├─ base.html             # 기본 레이아웃 템플릿
└─ partials/             # 공통 부분 템플릿
   ├─ head.html          # 메타태그, 폰트, 공통 에셋 링크
   ├─ site-header.html   # 상단 브랜드 로고, 테마 토글, 햄버거 메뉴
   ├─ navigation.html    # 사이드바 메뉴 및 실시간 검색 입력부
   └─ footer.html        # 하단 푸터

components/              # 렌더러용 재사용 가능 UI 컴포넌트 템플릿
├─ prompt-item.html      # 프롬프트 카드 템플릿
├─ prompt-builder.html   # 프롬프트 조립기 템플릿
├─ prompt-field.html     # 조립기 컨트롤 필드
├─ practice-timeline.html# 타임라인 컨테이너
├─ timeline-step.html    # 타임라인 단계 항목
├─ image-slider.html     # 전/후 이미지 비교 슬라이더
├─ prompt-collection.html# 프롬프트 모음 박스
├─ page-intro.html       # 페이지 소개부
└─ page-body.html        # 본문 영역

assets/
├─ css/site.css          # 공통 스타일시트
├─ js/                   # Vanilla ES 모듈 클라이언트 스크립트
│  ├─ site.js            # 진입점 스크립트
│  ├─ prompt-copy.js     # 프롬프트 복사 및 인라인 칩 제어
│  ├─ prompt-builder.js  # 프롬프트 조립기 제어
│  ├─ navigation.js      # 내비게이션 및 사이드바 제어
│  ├─ theme-toggle.js    # 테마 토글 제어
│  ├─ image-slider.js    # 이미지 비교 슬라이더
│  ├─ image-lightbox.js  # 이미지 라이트박스
│  └─ dom-utils.js       # 공통 DOM/클립보드 유틸리티
├─ images/               # 최적화된 WebP 이미지 리소스
└─ favicon.svg           # 사이트 파비콘
```

---

## 2. 데이터 분리 및 무결성 원칙 (Data First)

- **책임 분리**: 사이트 내비게이션 메뉴와 페이지 등록 정보는 `data/` 하위 JSON(`navigation.json`, `page-registry.json`)으로 관리하고, 본문 콘텐츠는 `pages/` 하위 마크다운(`.md`)으로 작성하여 Python 빌드 시 읽어서 정적 HTML로 합성합니다.
- **순수 데이터 유지**: JSON 내부에는 실행 가능한 JavaScript 함수, 이벤트 핸들러, HTML 마크업 문자열을 포함하지 않습니다.
- **경로 일관성 계약**:
  ```text
  navigation path == page registry path == canonical path == sitemap URL
  ```
  모든 경로는 **소문자 kebab-case**와 **trailing slash (`/`)** 형태를 유지해야 합니다.
- **사실에 기반한 콘텐츠**: 실제 존재하지 않는 무분별한 가짜 강좌, 후기, 작성자 경력, 통계 데이터를 허위 생성하지 않습니다.

---

## 3. 이미지 리소스 관리 규칙 (Image Assets)

- 페이지에서 사용되는 모든 예제 이미지와 리소스는 `assets/images/<상위메뉴이름>/<페이지이름>/` 디렉토리에 저장해야 합니다.
  - 예시: `assets/images/image-ai/typography/example-1.webp`
- 파일명은 소문자와 하이픈(`-`)만을 사용하여 페이지 맥락을 알 수 있도록 명확하게 지정합니다.
- **WebP 포맷 의무 및 최적화**: 웹 성능 및 LCP(Largest Contentful Paint) 최적화를 위해 이미지는 **반드시 WebP 포맷**을 사용해야 합니다.
  - 신규 PNG/JPG 이미지를 추가한 후에는 **`python3 scripts/optimize_images.py --replace`**를 실행하여 WebP 변환 및 대용량 원본 정리를 수행해야 합니다.
  - 모든 바이너리 이미지는 **파일당 최대 1MB 이하**여야 하며, 초과 시 빌드 파이프라인에서 자동으로 차단됩니다.

---

## 4. 한국어 문장 윤문 규칙 (`humanize-korean` 필수)

- **신규 생성·업데이트 전 페이지 의무 적용**: `pages/` 하위 마크다운 페이지를 새로 만들거나 기존 내용을 수정할 때는 예외 없이 `humanize-korean` 스킬(`SKILL.md`)을 거쳐 본문, 제목(`title`), 한 줄 설명(`description`)을 다듬습니다.
- **핵심 점검 대상**: 번역투(`~에 대해`, `~를 통해`, `~에 있어`), 불필요한 피동·이중 피동(`~되어지다`), 영어식 완료형 남발(`~해 왔습니다`), 연결어미 뒤 불필요한 쉼표, `~적인`·형식명사(`~한 것이다`) 반복, 보고서식 명사 끊기를 걷어내고 소리 내어 읽기 편한 우리말로 정리합니다.
- **인물·소개글 3인칭 대명사 금지**: 소개 페이지와 본문에서 `그는`·`그의`·`그가`·`그를`·`그녀는` 같은 번역투 3인칭 대명사를 사용하지 않습니다. 문맥상 자연스럽게 주어를 생략하거나 인물 이름·역할·구체적 명사로 풀어 씁니다.
- **‘태도’ 표현 사용 금지 (전문용어 예외)**: 심리학·학술 정의 등 전문용어인 경우를 제외하고 ‘태도’라는 말은 쓰지 않습니다. 문맥에 따라 방식, 공부법, 마음, 마음가짐, 자세, 시선, 생각, 습관, 다루는 법으로 풀어 씁니다.
- **사실 및 앵커 보존**: 고유명사, 연도, 수치, 출처, 프롬프트 제어 문법(`[옵션]`, `"[자유 입력]"`)은 윤문 과정에서 훼손하지 않습니다.
- **스킬 미설치 환경 예외**: `humanize-korean` 스킬을 불러올 수 없는 환경에서는 위 핵심 점검 항목을 수동 점검하고 작업 로그(`agent-logs/`)에 명시합니다.

---

## 5. 제목 및 메뉴 라벨 작성 가이드라인

사이드바 가독성과 일관성을 위해 페이지 `title`, `navigation.json`의 `label`, `page-registry.json`의 `title`은 아래 기준을 따릅니다.

### 메뉴별 표준 공식
- **`프롬프트 한 스푼` (일반 기법)**: `기법명 · 핵심 용도`
  - 예: `오컴의 면도날 · 가정 덜어내기`, `트레이드오프 · 포기할 것 확인`
- **`프롬프트 한 스푼` (인물·고전·전통 유래)**: `기법명(한자) · 핵심 용도 (출처)`
  - 예: `뗏목의 비유(筏喩) · 도구 점검 (불교)`, `안설 · 원문과 해석 분리 (정약용)`
- **`프롬프트 한 스푼` (기본 작업형 예외)**: 짧은 동작명 허용
  - 예: `먼저 진단받기`, `이어서 작업하기`
- **`거장의 글쓰기`**: `인물(또는 책): 핵심 주제`
  - 예: `박완서: 생생한 일상 장면 쓰기`, `다산 정약용: 초서(抄書)와 안설 글쓰기`

### 구분자·표기 규칙
- **구분자 통일**: ` · ` (앞뒤 한 칸 띄운 가운뎃점)만 사용합니다. 마침표(`.`) 붙여쓰기나 줄표(`—`)는 쓰지 않습니다.
- **출처 위치**: 앞쪽이 아니라 **맨 뒤 `(출처)`**로 통일합니다. (인물명·전통명·책명 중 가장 짧은 대표 1개)
- **한자·영어 병기**: 제목에는 핵심 개념 **한자 1쌍(2~4자)**까지만 허용하고, 영어 병기는 `description`과 본문에 작성합니다. (예외: `SWOT`, `TOWS`, `ERRC`, `SMART`, `OKR`, `PREP`, `SCQA`, `STAR`, `BAB`, `SBI`, `KPT`, `MECE`, `SCAMPER`, `WOOP`, `GROW`, `TRV`, `BCG`, `PASONA`, `AI` 등 고유 약어)
- **길이 권장**: 사이드바 가독성 기준 **공백 포함 24자 이내**를 권장합니다.
- **동기화 의무**: 제목을 수정하면 `pages/.../*.md` frontmatter, `data/navigation.json`, `data/page-registry.json` 3곳을 동시에 맞춥니다 (`core/data_consistency.py` 자동 검증).

### 적용 원칙
- 기존 항목 전체를 한꺼번에 고치기보다 **신규 페이지와 수정 페이지부터 점진 적용**합니다.
- 마침표 붙여쓰기, 공백 누락, 출처 위치 역전, 과도한 길이 등 **가독성을 해치는 명백한 위반 항목**은 별도 승인 후 개별 정리합니다.

