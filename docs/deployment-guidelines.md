# GitHub·Vercel 배포 가이드라인 (SSOT)

배포 흐름: `작업 브랜치 -> PR -> GitHub Actions 검증 -> Vercel Preview -> 사용자 검수 -> main 병합 -> Vercel Production`.
- URL·경로 일관성 규칙(kebab-case, trailing slash `/`, 4-way 일치) → [`docs/content-guidelines.md`](content-guidelines.md) 2절

## 1. 필수 규칙 (MUST)
- **브랜치**: `main`은 Production 기준 브랜치로 무승인 직접 작업 금지. 작업 브랜치 형식은 `agent/YYYY-MM-DD-작업이름` (1브랜치 1목적, 요청 외 리팩터링 금지).
- **PR 필수 항목**: 작업 목적, 주요 변경 파일, 사용자 확정 범위와의 관계, 실행한 빌드·검증, Preview 확인 결과, 미확인 항목, 관련 `agent-logs/` 경로.
- **Vercel 설정**: Framework Preset `Other`, Build Command `python3 scripts/build.py`, Output Directory `dist`, Production Branch `main`, `trailingSlash: true` (실제 스크립트 없이 `ignoreCommand` 선설정 금지).
- **빌드 명령어**:
  - 기본: `python3 scripts/build.py`
  - 운영 도메인 강제 주입: `python3 scripts/build.py --site-url https://my-domain.com`
  - 출판 없는 무결성 점검(Dry-run): `python3 scripts/build.py --check`
- **`dist/` 필수 산출물 및 캐시 버스팅**: `index.html`, `404.html`, `robots.txt`, `sitemap.xml`, `assets/`, `<page-path>/index.html`. `core/build_pipeline.py`가 CSS·JS 내용 해시(`?v=[hash]`)를 자동 주입.
- **환경 변수**: 정적 사이트 기본 무사용 원칙. 신규 필요 시 클라이언트 비노출 필요성·정적 빌드 가능 여부·서버리스 필요성·사용자 승인·Preview/Production 분리를 선확인.
- **작업 로그**: `agent-logs/YYYY-MM-DD-모델이름/progress-log.md`에 브랜치·PR·빌드·Actions·Preview/Production 확인·실패·미확인 항목 기록 (미실행 검증을 통과로 기재 금지).

## 2. 금지 사항 (NEVER)
- `vercel.json`에 모든 경로를 `/index.html`로 보내는 **SPA Catch-all Rewrite** 설정 금지 (정적 HTML·직접 URL·SEO 계약 무효화)
- `dist/` 수동 편집, Git 커밋, `dist/` 밖 원본 문서·로그 공개 금지
- Preview 도메인을 `canonical` 또는 `sitemap.xml` 기준으로 생성 금지
- 빌드 오류를 무시한 배포 강행 금지
- 사용자 승인 없는 Production 환경 변수 추가 및 저장소·JSON·HTML·클라이언트 JS 내 비밀정보 커밋 금지

## 3. 검증 체크리스트 (CHECK)
- **GitHub Actions (PR / `main` push, Python 3.12)**: `python3 scripts/build.py`로 JSON 구문, 필수 필드, 메뉴↔레지스트리↔canonical↔sitemap 일치, 내부 링크, 산출물 존재 검증.
- **Preview 검수 (병합 전)**: Actions 통과, 직접 URL·404, 데스크톱·모바일 레이아웃, 긴 한국어 줄바꿈, 메뉴·프롬프트 복사/생성·테마 전환, SEO 메타데이터, 키보드 포커스.
- **Production 배포 후**: 홈·주요 경로 직접 접속, `canonical`·`robots.txt`·`sitemap.xml`·`404`, CSS/JS 오류 및 캐시 버스팅(`?v=[hash]`), 복사·생성·모바일 메뉴·테마 동작.
