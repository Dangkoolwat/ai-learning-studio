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
