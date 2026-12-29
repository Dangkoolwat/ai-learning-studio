# 작업 로그 (2026-12-29 / Gemini Neon)

## 대상 및 요청
- 파일: `pages/sections/writing-masters/lee-dongjin-evidence-review.md`
- 요청: 리뷰 후 문체 모방 오해 해소(“여기서 배울 세 가지 습관” 명시), 중복 면책 문구 정리, 일상 리뷰 예시 추가, 한글 윤문 및 추가 프롬프트 `[핵심 원리]` 보강

## 주요 변경 내용
1. `# 왜 이동진 평론가의 태도에서 배우나요?` 섹션으로 재구성: 문체·별점 모방이 아님을 한 번 깔끔히 선 긋고, **감상에서 질문으로 옮기기 / 본 것과 내 해석 나누기 / 독자와 목적에 맞는 길이 고르기** 3가지 습관을 뚜렷하게 제시
2. 본문에 4번 반복되던 방어적 면책 문구 정리
3. `## 영화 말고 일상 리뷰에도 이렇게 씁니다` 비교표 추가 (책, 전시·공연, 제품·카페)
4. 한글 윤문 (`humanize-korean`): `~를 통해`, `~해 왔습니다`, `역할을 가진다고도` 등 번역투·완료형 정리, 《영화는 두 번 시작된다》 제목 취지와 도입부 자연 연결
5. 추가 프롬프트 `[핵심 원리]` 1줄 추가 및 `💡 AI 활용 TIP` 마지막 불릿을 출처 중복 안내에서 실전 스포일러·한 줄 평 팁으로 교체

## 검증 결과
- `python3 scripts/build.py`: exit code `0` (Pages: 296, Assets: 148, Routes: 296)
- `python3 scripts/audit_prompts.py`: exit code `0` (경고 0건, 296개 마크다운 페이지·138개 이미지 에셋 통과)

## 추가 작업: `writing-masters/` 내 `태도` 표현 A 그룹(10개 파일 · 16건) 순화
- `lee-dongjin-evidence-review.md`: 제목을 `# 이동진 평론가에게서 배우는 점은 무엇인가요?`로 수정, 본문 `태도` → `방식` (`태도` 0건)
- A 그룹 10개 파일 16건 (`kim-hoon-fact-prose`, `park-wansuh-everyday-detail`, `lee-taejun-munjang-ganghwa`, `eunyu-writing-frontline`, `lee-deokmu-imokgusimseo`, `kim-jeonghui-debate-letter`, `joseon-letter-debate`, `samyeong-daesa-reframing`, `montaigne-thinking-essays`, `park-jiwon-observation`): `원칙 / 방식 / 시선 / 원리 / 관점`으로 교체 (조사 일치 확인)
- B 그룹 8건은 본래 의미가 자연스러워 유지
- 검증: `python3 scripts/build.py` (exit code 0, Pages 296, Assets 148, Routes 296), `python3 scripts/audit_prompts.py` (exit code 0, 경고 0건)
