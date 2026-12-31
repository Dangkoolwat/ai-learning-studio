# 작업 진행 로그 (2027-01-01)

## 작업 개요
- **목표**: `AGENTS.md` 및 `docs/` 가이드라인 문서의 토큰 소모 절감(Thin Router 재압축, SSOT 단일 정본화, 기계적 금지 규칙의 `audit_prompts.py` 이관) 및 전/후 정량 비교
- **위험도**: 고위험 (High) — 정책 문서(`AGENTS.md`, `docs/agent-policy/model-routing.md`) 및 공용 검증 스크립트 변경
- **사전 승인**: 사용자 명시 승인(`진행해`) 확인 후 착수

## 변경 파일 (승인 범위 7개 파일)
1. `AGENTS.md`: v5.1-Thin-Router 재압축 (7절 중복 제거, 6.4절 축약, 1.5·1.6·5절 중복 통합, 2절 표에 `prompt-writing-guide.md`·`diagram-style-guide.md` 등재)
2. `docs/content-guidelines.md`: 1절 58줄 정적 디렉토리 트리 → 4줄 역할 요약 압축; 마크다운 금지 문법·한글 윤문/금지어·WebP·제목 규칙 SSOT 유지
3. `docs/prompt-page-guidelines.md`: 타 정본 중복 항목을 링크 참조로 정리; 페이지 5종 유형·미리보기 철칙·인라인 콤보박스·원어 병기·`git log -p -n 3` 선조사·Source 독립 UI 규격 집중
4. `docs/prompt-writing-guide.md`: 다중 AI 모델 일관성 4대 가드(고정 출력·Stop Gate·창작 금지·과잉 긍정 방지) 및 원리 1:1 대응을 SSOT로 통합
5. `docs/agent-policy/model-routing.md`: 위험도 3단계·사전 게이트·독립/보상 검증 분리·스코프 잠금·이진 판정 3기준 보존하며 중복 서술·장문 템플릿 압축
6. `scripts/audit_prompts.py`: 코드 펜스 외부 `BOLD_WRAPPED_LINK` (`**[text](url)**`) 및 `UNSUPPORTED_BLOCKQUOTE` (`> `) 자동 `ERROR` 검사 추가
7. `tests/test_audit_prompts.py`: 신규 감사 규칙 2종의 실패/통과 단위 테스트 4건 추가

## 전/후 토큰 비교 (UTF-8 바이트 기준 근사 `bytes / 3`)

| 파일 | 변경 전 (줄 / B / 추정 토큰) | 변경 후 (줄 / B / 추정 토큰) | 절감 (토큰 / 비율) |
| :--- | ---: | ---: | ---: |
| `AGENTS.md` | 139 / 13,962 B / ~4,654 | 55 / 6,136 B / ~2,045 | -2,609 (**-56.1%**) |
| `docs/content-guidelines.md` | 127 / 9,857 B / ~3,285 | 44 / 4,992 B / ~1,664 | -1,621 (**-49.3%**) |
| `docs/prompt-page-guidelines.md` | 142 / 16,425 B / ~5,475 | 44 / 4,830 B / ~1,610 | -3,865 (**-70.6%**) |
| `docs/prompt-writing-guide.md` | 97 / 6,508 B / ~2,169 | 56 / 3,906 B / ~1,302 | -867 (**-40.0%**) |
| `docs/agent-policy/model-routing.md` | 150 / 12,390 B / ~4,130 | 36 / 4,198 B / ~1,399 | -2,731 (**-66.1%**) |
| **합계 (5개 문서)** | **655 / 59,142 B / ~19,713** | **235 / 24,062 B / ~8,020** | **-11,693 (-59.3%)** |

- **20턴 대화 기준 상시 주입 절감 (`AGENTS.md`)**: ~93,080 → ~40,900 토큰 (**약 52,180 입력 토큰 절약**)

## 검증 결과
- `python3 scripts/build.py`: Exit code 0 (Pages: 319, Assets: 245, Routes: 319)
- `python3 scripts/audit_prompts.py --strict`: Exit code 0 (319 markdown pages, 235 image assets, 0 errors, 0 warnings)
- `python3 -m unittest tests/test_audit_prompts.py -v`: Exit code 0 (Ran 18 tests in 5.996s, OK)
- **독립 상위 검증**: `Independent Higher-Tier PASS` (검증 세션 `6ad93d0e-4e80-422b-8b85-bbc66fa30dbb`, 이진 판정 3기준 모두 `Yes`, 차단 결함 없음)

---

## 2차 작업: 초경량 부트스트랩(v5.2-Micro) + `docs/ROUTER.md` 분리 및 Preserve-First 원칙 도입

### 변경 파일 (승인 범위 3개 파일)
1. `AGENTS.md`: v5.2-Micro 초경량 부트스트랩으로 축소 (우선순위, 1.5 Approval & Preserve-First Gate, 1.6 자기통제·외부 쓰기 통제, 2절 `docs/ROUTER.md` 병렬 레이지 로드 진입 트리거)
2. `docs/ROUTER.md` (신규): 기존 `AGENTS.md`의 정책 매핑 표(11행), 빌드 계약, 절댓칙 4항목, Preserve-First 4단계 패치 규칙, 위험도·검증·작업 로그 규칙 이관
3. `docs/agent-policy/model-routing.md`: 5절 이진 판정 3번 기준에 "승인된 Remove 목록 외 기존 내용 무단 삭제·축약 부재" 1줄 국소 보강 (기존 35줄 원형 유지)

### 전/후 상시 토큰 비교 (`AGENTS.md`, UTF-8 `bytes / 3` 근사)

| 단계 | 줄 수 | 바이트 | 추정 토큰 (매 턴 상시 주입) | 절감률 |
| :--- | ---: | ---: | ---: | :--- |
| 최초 원본 (`e58341e`) | 139 | 13,962 B | ~4,654 | 기준 |
| 1차 Thin Router (`03051be`) | 55 | 6,136 B | ~2,045 | 원본 대비 -56.1% |
| **2차 Micro-Bootstrap (v5.2)** | **19** | **2,205 B** | **~735** | **1차 대비 -64.1% / 원본 대비 -84.2%** |
| `docs/ROUTER.md` (작업 착수 시 Lazy-Load) | 40 | 5,331 B | ~1,777 | 논의 구간 0토큰 |

### 검증 결과
- `python3 scripts/build.py`: Exit code 0 (Pages: 319, Assets: 245, Routes: 319)
- `python3 scripts/audit_prompts.py --strict`: Exit code 0 (319개 페이지, 235개 이미지, 오류 0·경고 0)
- **독립 상위 검증**: `Independent Higher-Tier PASS` (검증 세션 `4801ae71-06f0-4f7d-94b3-7d5bb909926c`, 이진 판정 3기준 모두 `Yes`, 상대 링크 13/13 실존 확인, 차단 결함 없음)

---

## 3차 작업: 남은 4개 가이드라인 `MUST / NEVER / CHECK` 표준화 및 도구 비의존 정비

### 변경 파일 (승인 범위 4개 파일, Preserve-First 적용)
1. `docs/deployment-guidelines.md`: 344줄 → 28줄 (`MUST / NEVER / CHECK` 3단 압축, 구버전 `agent-log/` 3파일 충돌을 현행 `agent-logs/.../progress-log.md`로 정렬)
2. `docs/design-guidelines.md`: 89줄 → 31줄 (7개 메뉴·2축·단일 테마 원본·9개 공통 컴포넌트·`textContent`·스크린샷 교차 검증 유지)
3. `docs/diagram-style-guide.md`: 148줄 → 140줄 (1~5절 색상·비율·공통 머리말·6종 템플릿·Pillow·`og-cover.png` 경고 100% 원형 보존, 헤더·6절만 국소 정리)
4. `docs/agent-policy/tooling-efficiency.md`: 33줄 → 18줄 (4대 원칙 유지, 클라이언트 전용 도구명을 도구 비의존 표현으로 통일)

### 전/후 토큰 비교 (UTF-8 `bytes / 3` 근사)

| 파일 | 변경 전 (줄 / B / 추정 토큰) | 변경 후 (줄 / B / 추정 토큰) | 절감률 |
| :--- | ---: | ---: | ---: |
| `docs/deployment-guidelines.md` | 344 / 7,347 B / ~2,449 | 28 / 3,100 B / ~1,033 | **-57.8%** |
| `docs/design-guidelines.md` | 89 / 6,186 B / ~2,062 | 31 / 3,292 B / ~1,097 | **-46.8%** |
| `docs/diagram-style-guide.md` | 148 / 8,660 B / ~2,886 | 140 / 8,093 B / ~2,697 | **-6.5%** |
| `docs/agent-policy/tooling-efficiency.md` | 33 / 1,691 B / ~563 | 18 / 1,180 B / ~393 | **-30.2%** |
| **3차 합계 (4개 문서)** | **614 / 23,884 B / ~7,960** | **217 / 15,665 B / ~5,220** | **-34.4%** |

### 전체 누적 절감 (`e58341e` 최초 대비, 정책·가이드라인 전체 13개)
- **전체 13개 문서 합계**: 1,365줄 / 89,529 B (~29,840토큰) → **552줄 / 47,698 B (~15,897토큰)** (**-46.7% / ~13,943토큰 절감**)
- **상시 주입 `AGENTS.md`**: 139줄 (~4,654토큰) → **19줄 (~735토큰)** (**-84.2%**)

### 검증 결과
- `python3 scripts/build.py`: Exit code 0 (Pages: 319, Assets: 245, Routes: 319)
- `python3 scripts/audit_prompts.py --strict`: Exit code 0 (319개 페이지, 235개 이미지, 오류 0·경고 0)
- **독립 상위 검증**: `Independent Higher-Tier PASS` (검증 세션 `713d6fe1-aa59-48c0-a75c-a763ab4fde0d`, 3/3 기준 통과, `diagram-style-guide.md` 1~5절 바이트 무손실 확인, 상대 링크 전수 실존 확인)
