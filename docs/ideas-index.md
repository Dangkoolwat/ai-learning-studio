# AI Learning Studio · 아이디어 문서 통합 색인

갱신일: 2027-01-02  
대상 문서: 15개 (2,655줄) · 추출 글감: 총 400건 (미착수 307 · 흡수 17 · 완료 76)

> 이 파일은 `python3 scripts/query_ideas.py --write-index`로 자동 생성한 통합 색인입니다.  
> 개별 아이디어는 각 원본 문서를 수정한 뒤 위 명령으로 색인을 다시 생성하세요.

## 빠른 검색·추출 명령어 (토큰 비용 0원)

```bash
# 전체 14개 아이디어 문서 현황 요약
python3 scripts/query_ideas.py

# 키워드 통합 검색 (구조화 항목 + 본문 줄번호)
python3 scripts/query_ideas.py --query "협상"

# 미착수 글감만 목록으로 추출
python3 scripts/query_ideas.py --only-open --list

# 외부 AI(모드 A Pass 2 등)에 붙여 넣을 경량 통합 대조표 출력
python3 scripts/query_ideas.py --export-brief

# 이 통합 색인 문서(docs/ideas-index.md) 최신화
python3 scripts/query_ideas.py --write-index
```

## 1. 아이디어 문서 전체 지도

| 분류 | 문서 | 기준일 | 줄 수 | 추출 항목 (미착수/흡수/완료) | 요약 상태 |
| :--- | :--- | :--- | ---: | :--- | :--- |
| 한 스푼·인물·고전 백로그 | [바둑 사고법·인물 콘텐츠 아이디어 정리](baduk-thinking-ideas.md) | 2026-12-30 | 82 | 8 (6/0/2) | 아이디어 정리 완료 (이세돌·신진서 페이지 반영 완료 · 나머지 항목 작성 전, 1차 검증 필요 · 미확인(Unverified)) |
| 한 스푼·인물·고전 백로그 | [청와대 보고서 작성법 콘텐츠 확장 백로그 (bluehouse-report-ideas)](bluehouse-report-ideas.md) | - | 49 | 8 (5/0/3) | - |
| 한 스푼·인물·고전 백로그 | [불교 철학·사고법 콘텐츠 아이디어 정리](buddhist-thinking-ideas.md) | 2026-12-30 | 67 | 8 (7/0/1) | 아이디어 정리 완료 (2번 뗏목의 비유 등록·반영 완료 · 나머지 항목 페이지 작성 전) |
| 한 스푼·인물·고전 백로그 | [중국 고서 삶의 지혜 콘텐츠 아이디어 정리](chinese-classics-life-wisdom-ideas.md) | 2026-12-30 | 83 | 7 (7/0/0) | 아이디어 정리 완료, 페이지 작성 전 (원문 출처·편명 1차 검증 필요 · 미확인(Unverified)) |
| 한 스푼·인물·고전 백로그 | [글로벌 사상가·작가 아이디어 메모 (달라이 라마 · 파울로 코엘료)](global-thinkers-and-writers-ideas.md) | 2026-12-27 | 55 | 5 (5/0/0) | 아이디어 정리 완료, 페이지 작성 전 (모든 항목 미착수) |
| 글쓰기 거장 | [한강 작가의 글쓰기 · AI 시대 프롬프트 설계 노트](han-kang-writing-notes.md) | 2026-12-27 | 66 | 1 (1/0/0) | 참고 자료 정리 완료, 글쓰기 거장(writing-masters) 페이지 작성 전 (미착수) |
| 신규 섹션 (공부하기) | [AI와 함께 공부하기: 학습 코치 섹션 아이디어 정리](learning-with-ai-ideas.md) | 2026-12-27 | 249 | 62 (62/0/0) | 아이디어 단계 (확정된 것 없음, 사이트 파일 수정 없음) |
| 사고법·차기 코스 | [사고 모델 및 에디토리얼 인포그래픽 확장 체크리스트 (Track A~D)](plans/mental-models-expansion-checklist.md) | - | 189 | 43 (0/0/43) | - |
| 한 스푼·인물·고전 백로그 | [프롬프트 한 스푼: 한국·중국 유래 기법 추가 백로그](prompt-snippets-kr-cn-techniques.md) | 2026-12-27 | 144 | 14 (6/0/8) | 후보 선정 완료, 페이지 작성 전 (모든 항목 미착수) |
| 한 스푼·인물·고전 백로그 | [사이트 기획 맞춤 추천 인물 아이디어 정리](recommended-figures-ideas.md) | 2026-12-30 | 69 | 6 (6/0/0) | 아이디어 정리 완료, 페이지 작성 전 (원문·인용·연도 1차 검증 필요 · 미확인(Unverified)) |
| 한 스푼·인물·고전 백로그 | [사마천 《사기(史記)》 콘텐츠 아이디어 정리](sima-qian-shiji-ideas.md) | 2026-12-30 | 57 | 4 (4/0/0) | 아이디어 정리 완료, 페이지 작성 전 (원전 출처 1차 검증 필요 · 미확인(Unverified)) |
| 사고법·차기 코스 | [직업과 직업 유형으로 보는 사고법: 아이디어 정리](thinking-by-profession-ideas.md) | 2027-01-01 | 160 | 19 (19/0/0) | 아이디어 분화 초안 (확정된 것 없음, 사이트 파일 수정 없음) |
| 사고법·차기 코스 | [AI와 함께 생각하기: 동양 사고법 코스 아이디어 정리](thinking-with-ai-eastern-ideas.md) | 2026-12-27 | 340 | 126 (126/0/0) | 아이디어 단계 (1차 조사 결과 7장에 수록, 검증 전, 확정된 것 없음, 사이트 파일 수정 없음) |
| 사고법·차기 코스 | [AI와 함께 생각하기 · 7코스 이후 시리즈 글감 마스터 카탈로그](thinking-with-ai-next-course-ideas.md) | 2027-01-01 | 959 | 61 (44/17/0) | 아이디어 단계 (확정된 것 없음, 사이트 파일 수정 없음) |
| 글쓰기 거장 | [거장에게 배우는 글쓰기 원칙 · 역대순(시간순) 확장 로드맵](writing-masters-roadmap.md) | 2026-12-29 | 86 | 28 (9/0/19) | 글쓰기 거장 페이지 20편 완료 (해외 5편 + 한국 선조 7편 + 한국 현대 8편) + 관련 상시 지침서 2편 (거장들의 글쓰기 |

## 2. 문서별 핵심 미착수 글감 한눈에 보기

완료(`- [x]`, 반영 완료) 항목은 접고, 아직 만들지 않은 미착수(`open`) 글감만 문서별로 모았습니다.

### [바둑 사고법·인물 콘텐츠 아이디어 정리](baduk-thinking-ideas.md) · 미착수 6건

| ID | 글감 제목 | 핵심 내용·메모 | 위치 |
| :--- | :--- | :--- | :--- |
| - | 선수와 후수 (先手 · 後手) | 3. 바둑 개념 후보 6선 (기존 §10 제외) (추천도: 최상) | [L52](baduk-thinking-ideas.md#L52) |
| - | 패(劫)와 팻감(劫材) | 3. 바둑 개념 후보 6선 (기존 §10 제외) (추천도: 상) | [L55](baduk-thinking-ideas.md#L55) |
| - | 맛(味) 보존과 악수(惡手) 방지 | 3. 바둑 개념 후보 6선 (기존 §10 제외) (추천도: 상) | [L58](baduk-thinking-ideas.md#L58) |
| - | 실리(實利) vs 세력(勢力) | 3. 바둑 개념 후보 6선 (기존 §10 제외) (추천도: 중상) | [L61](baduk-thinking-ideas.md#L61) |
| - | 위기십결(圍棋十訣) 실전 원칙 | 3. 바둑 개념 후보 6선 (기존 §10 제외) (추천도: 상 (미확인(Unverified) — 당·송대 전승·저자 확인 필요)) | [L64](baduk-thinking-ideas.md#L64) |
| - | 수읽기 3단계 (상대 최강 응수) | 3. 바둑 개념 후보 6선 (기존 §10 제외) (추천도: 중상) | [L69](baduk-thinking-ideas.md#L69) |

### [청와대 보고서 작성법 콘텐츠 확장 백로그 (bluehouse-report-ideas)](bluehouse-report-ideas.md) · 미착수 5건

| ID | 글감 제목 | 핵심 내용·메모 | 위치 |
| :--- | :--- | :--- | :--- |
| - | 바로 써보기 (prompt-builder) | 청와대식 4유형 맞춤 보고서 조립기 | [L37](bluehouse-report-ideas.md#L37) |
| - | 거장에게 배우는 글쓰기 / AI와 함께 생각하기 | [별첨3] 개조식 vs 서술식 균형론 | [L40](bluehouse-report-ideas.md#L40) |
| - | 프롬프트 한 스푼 (선택 | 심화) · 회의 3분류 & 이견 기록 회의록 단독 카드 | [L43](bluehouse-report-ideas.md#L43) |
| - | 로컬 에이전트용 bluehouse-report-coach/SKILL.md 실제 설치 및 동작 테스트 | 3. 후속 확장 아이디어 (미착수) | [L46](bluehouse-report-ideas.md#L46) |
| - | 적용 완료 3페이지 실전 검증 (브라우저 시각 점검 + 외부 AI 실행 테스트) | 3. 후속 확장 아이디어 (미착수) | [L48](bluehouse-report-ideas.md#L48) |

### [불교 철학·사고법 콘텐츠 아이디어 정리](buddhist-thinking-ideas.md) · 미착수 7건

| ID | 글감 제목 | 핵심 내용·메모 | 위치 |
| :--- | :--- | :--- | :--- |
| - | 1. 두 번째 화살 피하기 · 추천도: 최상 | 신규 후보 5선 | [L22](buddhist-thinking-ideas.md#L22) |
| - | 3. 인드라망(因陀羅網) · 추천도: 중상 | 신규 후보 5선 | [L39](buddhist-thinking-ideas.md#L39) |
| - | 4. 자등명 법등명(自燈明 法燈明) · 추천도: 중상 | 신규 후보 5선 | [L44](buddhist-thinking-ideas.md#L44) |
| - | 5. 방편(方便 · Upaya) · 추천도: 중 | 신규 후보 5선 | [L49](buddhist-thinking-ideas.md#L49) |
| - | 사성제(苦·集·滅·道) | 기존 후보 중 우선 추천 Top 3 (thinking-with-ai-eastern-ideas.md) (문제 현상 → 원인 → 해결된 상태 → 실행 단계 4단 진단) | [L58](buddhist-thinking-ideas.md#L58) |
| - | 사구분별(Catuṣkoṭi) | 기존 후보 중 우선 추천 Top 3 (thinking-with-ai-eastern-ideas.md) (있다 / 없다 / 둘 다 / 둘 다 아니다로 흑백 이분법 깨기) | [L59](buddhist-thinking-ideas.md#L59) |
| - | 칼라마 경 검증 원칙 | 기존 후보 중 우선 추천 Top 3 (thinking-with-ai-eastern-ideas.md) (소문·관행·권위·AI 그럴듯함 대신 결과로 검증) | [L60](buddhist-thinking-ideas.md#L60) |

### [중국 고서 삶의 지혜 콘텐츠 아이디어 정리](chinese-classics-life-wisdom-ideas.md) · 미착수 7건

| ID | 글감 제목 | 핵심 내용·메모 | 위치 |
| :--- | :--- | :--- | :--- |
| - | 《전국책(戰國策)》 화사첨족(畫蛇添足) · 추천도: 상 | 신규 후보 7선 / 1. 마무리·절제 지혜 | [L23](chinese-classics-life-wisdom-ideas.md#L23) |
| - | 《채근담(菜根譚)》 유여지(留餘地) · 추천도: 상 | 신규 후보 7선 / 1. 마무리·절제 지혜 | [L29](chinese-classics-life-wisdom-ideas.md#L29) |
| - | 《여씨춘추(呂氏春秋)》 각주구검(刻舟求劍) · 추천도: 상 | 신규 후보 7선 / 2. 변화·환경 점검 지혜 | [L37](chinese-classics-life-wisdom-ideas.md#L37) |
| - | 《관자(管子)》 창름실지례절(倉廩實知禮節) · 추천도: 중상 | 신규 후보 7선 / 2. 변화·환경 점검 지혜 | [L43](chinese-classics-life-wisdom-ideas.md#L43) |
| - | 《논어(論語)》 화이부동(和而不同) · 추천도: 상 | 신규 후보 7선 / 3. 균형·관점 전환 지혜 | [L51](chinese-classics-life-wisdom-ideas.md#L51) |
| - | 《장자(莊子)》 무용지용(無用之用) · 추천도: 중 | 신규 후보 7선 / 3. 균형·관점 전환 지혜 | [L57](chinese-classics-life-wisdom-ideas.md#L57) |
| - | 《회남자(淮南子)》 새옹지마(塞翁失馬) · 추천도: 중 | 신규 후보 7선 / 3. 균형·관점 전환 지혜 | [L62](chinese-classics-life-wisdom-ideas.md#L62) |

### [글로벌 사상가·작가 아이디어 메모 (달라이 라마 · 파울로 코엘료)](global-thinkers-and-writers-ideas.md) · 미착수 5건

| ID | 글감 제목 | 핵심 내용·메모 | 위치 |
| :--- | :--- | :--- | :--- |
| - | 후보 1A. 사실과 부딪힐 때 믿음 고치기 (개방적 검증) | 1. 제14대 달라이 라마 (텐진 갸초, Tenzin Gyatso) | [L14](global-thinkers-and-writers-ideas.md#L14) |
| - | 후보 1B. 감정과 거리 두고 상대의 두려움 읽기 (자비로운 관점 전환) | 1. 제14대 달라이 라마 (텐진 갸초, Tenzin Gyatso) | [L22](global-thinkers-and-writers-ideas.md#L22) |
| - | 후보 2A. 자아의 신화와 첫걸음 (안전지대 점검) | 2. 파울로 코엘료 (Paulo Coelho, 브라질, 1947~) | [L36](global-thinkers-and-writers-ideas.md#L36) |
| - | 후보 2B. 이미 가진 것을 돌아보는 '보물의 역설' | 2. 파울로 코엘료 (Paulo Coelho, 브라질, 1947~) | [L42](global-thinkers-and-writers-ideas.md#L42) |
| - | 후보 2C. 어려운 생각을 짧은 우화로 바꾸기 | 2. 파울로 코엘료 (Paulo Coelho, 브라질, 1947~) | [L48](global-thinkers-and-writers-ideas.md#L48) |

### [한강 작가의 글쓰기 · AI 시대 프롬프트 설계 노트](han-kang-writing-notes.md) · 미착수 1건

| ID | 글감 제목 | 핵심 내용·메모 | 위치 |
| :--- | :--- | :--- | :--- |
| - | 한강 작가의 글쓰기 · AI 시대 프롬프트 설계 노트 | 참고 자료 정리 완료, 글쓰기 거장(writing-masters) 페이지 작성 전 (미착수) | [L1](han-kang-writing-notes.md#L1) |

### [AI와 함께 공부하기: 학습 코치 섹션 아이디어 정리](learning-with-ai-ideas.md) · 미착수 62건

| ID | 글감 제목 | 핵심 내용·메모 | 위치 |
| :--- | :--- | :--- | :--- |
| - | 책 덮고 꺼내 보기 | 다시 읽기보다 기억을 꺼내는 편이 오래 남습니다. AI가 한 문제씩 묻고 내 답을 채점합니다. | [L64](learning-with-ai-ideas.md#L64) |
| - | 간격 반복 | 잊을 때쯤 다시 꺼냅니다. 시험 날짜를 넣으면 복습 일정표를 만들어 줍니다. | [L65](learning-with-ai-ideas.md#L65) |
| - | 섞어 공부하기 | 비슷한 유형을 번갈아 풀면 구별 능력이 자랍니다. AI가 단원을 섞은 문제 세트를 만듭니다. | [L66](learning-with-ai-ideas.md#L66) |
| - | 오답 원인 분류 | 틀린 이유를 개념 부족, 절차 착오, 부주의, 시간 부족으로 나눕니다. AI가 오답에서 원인 후보를 짚습니다. | [L67](learning-with-ai-ideas.md#L67) |
| - | 변형 연습 | 같은 개념을 조건만 바꿔 여러 번 풉니다. AI가 숫자와 상황을 바꾼 문제를 냅니다. | [L68](learning-with-ai-ideas.md#L68) |
| - | 스스로 문제 내기 | 답을 외우는 대신 질문을 만듭니다. AI가 내 질문의 수준을 평가하고 빠진 각도를 알려 줍니다. | [L69](learning-with-ai-ideas.md#L69) |
| - | 망각 지점 찾기 | 어디서 기억이 끊기는지 확인합니다. AI가 단계별로 되물어 끊긴 지점을 찾습니다. | [L70](learning-with-ai-ideas.md#L70) |
| - | 초등학생에게 설명하기 | 막히는 지점이 진짜 모르는 곳입니다. AI에게 설명하고 어린이 눈높이에서 지적을 받습니다. | [L74](learning-with-ai-ideas.md#L74) |
| - | 왜 그럴까 묻기 | 원인과 근거를 캐묻습니다. AI가 내 설명에 "왜"를 세 번 되묻습니다. | [L75](learning-with-ai-ideas.md#L75) |
| - | 예와 반례 만들기 | 경계를 알아야 개념이 선명해집니다. AI와 예시와 반례를 주고받습니다. | [L76](learning-with-ai-ideas.md#L76) |
| - | 비유의 한계 찾기 | 비유가 맞는 부분과 깨지는 부분을 가릅니다. AI에게 내 비유의 약점을 공격받습니다. | [L77](learning-with-ai-ideas.md#L77) |
| - | 개념 지도 그리기 | 낱개 암기 대신 관계로 묶습니다. 내 지도에서 빠진 연결을 AI가 짚습니다. | [L78](learning-with-ai-ideas.md#L78) |
| - | 선행 지식에 붙이기 | 이미 아는 것과 연결해야 남습니다. AI가 내 경험에서 붙일 만한 고리를 질문으로 찾습니다. | [L79](learning-with-ai-ideas.md#L79) |
| - | 강의를 퀴즈로 바꾸기 | 필기에서 요약, 요약에서 문제로 넘어갑니다. AI가 내 필기에서 예상 문제를 뽑습니다. | [L83](learning-with-ai-ideas.md#L83) |
| - | 질문 중심 노트 | 답 대신 질문을 남깁니다. AI가 내 노트를 질문 목록으로 재구성합니다. | [L84](learning-with-ai-ideas.md#L84) |
| - | 비교표로 대조하기 | 헷갈리는 두 개념을 축으로 정리합니다. AI와 비교 축 후보를 뽑습니다. | [L85](learning-with-ai-ideas.md#L85) |
| - | 목차 역설계 | 결론에서 거꾸로 구조를 잡습니다. AI가 목차 뼈대와 빈칸을 표시합니다. | [L86](learning-with-ai-ideas.md#L86) |
| - | 메모 연결 | 흩어진 메모를 주제로 묶습니다. AI가 연결 후보를 제안하고 나는 타당성을 판단합니다. | [L87](learning-with-ai-ideas.md#L87) |
| - | 한 장 요약 | 한 쪽으로 압축해 봅니다. AI가 빠진 핵심과 과하게 줄인 부분을 지적합니다. | [L88](learning-with-ai-ideas.md#L88) |
| - | 기억의 궁전 | 익숙한 공간에 정보를 배치합니다. AI가 장면 묘사와 회상 질문을 맡습니다. | [L92](learning-with-ai-ideas.md#L92) |
| - | 이야기 연결법 | 낯선 항목을 줄거리로 엮습니다. AI와 황당한 이야기를 함께 만듭니다. | [L93](learning-with-ai-ideas.md#L93) |
| - | 두문자어와 리듬 | 나열형 정보를 압축합니다. AI가 후보를 만들고 나는 발음하기 좋은 것을 고릅니다. | [L94](learning-with-ai-ideas.md#L94) |
| - | 덩어리 묶기 | 긴 목록을 의미 단위로 나눕니다. AI가 묶음 후보를 제안합니다. | [L95](learning-with-ai-ideas.md#L95) |
| - | 소리와 숫자 연결 | 숫자를 말소리로 바꿔 외웁니다. AI가 단어 후보를 만들고 나는 외우기 쉬운 것을 고릅니다. | [L96](learning-with-ai-ideas.md#L96) |
| - | 암기와 이해의 균형 | 외운 것과 이해한 것을 구분합니다. AI가 "설명할 수 있는가"를 되물어 구분을 돕습니다. | [L97](learning-with-ai-ideas.md#L97) |
| - | 미루기 다루기 | "언제, 어디서, 몇 분"을 정합니다. AI가 내 변명을 반박하고 실행 문장을 다듬습니다. | [L101](learning-with-ai-ideas.md#L101) |
| - | 집중 블록 설계 | 짧은 집중과 휴식을 반복합니다. AI가 내 하루 기준 시간표를 만듭니다. | [L102](learning-with-ai-ideas.md#L102) |
| - | 학습 로그 | 매일 세 줄을 남깁니다. AI가 일주일치에서 반복되는 패턴을 찾습니다. | [L103](learning-with-ai-ideas.md#L103) |
| - | 확신도 점검 | 답과 함께 확신 점수를 적습니다. AI가 확신과 실제 정답률의 차이를 계산합니다. | [L104](learning-with-ai-ideas.md#L104) |
| - | 환경 설계 | 손이 닿는 것을 줄입니다. AI가 내 방해 요소 목록을 정리하고 하나씩 제거 계획을 세웁니다. | [L105](learning-with-ai-ideas.md#L105) |
| - | 재시작 규칙 | 하루 놓쳤을 때 무너지지 않게 합니다. AI가 복귀 규칙 후보를 제안합니다. | [L106](learning-with-ai-ideas.md#L106) |
| - | 시험 4주 로드맵 | 범위를 나누고 인출 중심으로 일정을 짭니다. AI가 주차별 계획과 점검 항목을 만듭니다. | [L110](learning-with-ai-ideas.md#L110) |
| - | 기출 분석 | 출제 의도와 함정 유형을 봅니다. AI가 유형 분류표 초안을 만듭니다. | [L111](learning-with-ai-ideas.md#L111) |
| - | 시간 압박 훈련 | 실전 시간으로 풀고 순서를 점검합니다. AI가 시간 배분 피드백을 줍니다. | [L112](learning-with-ai-ideas.md#L112) |
| - | 약점 진단 루프 | 취약 단원만 골라 반복합니다. AI가 결과표에서 약점을 뽑아 다음 문제를 만듭니다. | [L113](learning-with-ai-ideas.md#L113) |
| - | 서술형 첨삭 | 주장과 근거의 연결을 봅니다. AI가 근거가 약한 문장을 지적합니다. | [L114](learning-with-ai-ideas.md#L114) |
| - | AI 답 검증 | 요약과 인용이 원문과 맞는지 봅니다. AI에게 내 검증 결과를 다시 확인받습니다. | [L115](learning-with-ai-ideas.md#L115) |
| - | 그림에서 틀린 곳 찾기 | AI가 그린 장면을 보며 개념 오류를 찾는 놀이 | [L138](learning-with-ai-ideas.md#L138) |
| - | 짧은 퀴즈 게임 | 세 문제 단위로 끊고 점수와 칭찬으로 반복 | [L139](learning-with-ai-ideas.md#L139) |
| - | 왜 그럴까 친구 | 아이 질문에 AI가 되묻고 아이가 자기 말로 답하기 | [L140](learning-with-ai-ideas.md#L140) |
| - | 소리 내어 읽고 녹음 | 읽기 유창성은 AI가 대신할 수 없으므로 연습 기록용으로만 사용 | [L141](learning-with-ai-ideas.md#L141) |
| - | 보호자와 함께 쓰는 조건 | 개인정보 입력 금지, 화면 시간 제한, AI는 설명만 하고 답은 아이가 쓰기 | [L142](learning-with-ai-ideas.md#L142) |
| - | 오답 원인 분류 | 개념 부족인지 계산 실수인지 함께 태깅 | [L146](learning-with-ai-ideas.md#L146) |
| - | 단원 섞은 문제 세트 | 시험 범위를 뒤섞어 구별 훈련 | [L147](learning-with-ai-ideas.md#L147) |
| - | 내 설명 채점 받기 | 배운 개념을 말로 설명하고 틀린 부분만 지적 받기 | [L148](learning-with-ai-ideas.md#L148) |
| - | 수행평가 자료 검증 | 인용과 출처 확인 절차 익히기, 대필 금지선 명시 | [L149](learning-with-ai-ideas.md#L149) |
| - | 스스로 계획 세우기 | 주간 계획을 내가 짜고 AI는 빠진 항목만 짚기 | [L150](learning-with-ai-ideas.md#L150) |
| - | 기출 분석 | 출제 의도와 함정 유형 분류 | [L154](learning-with-ai-ideas.md#L154) |
| - | 시간 압박 훈련 | 실전 시간으로 풀고 풀이 순서 점검 | [L155](learning-with-ai-ideas.md#L155) |
| - | 약점 진단 루프 | 모의고사 결과로 취약 단원만 골라 반복 | [L156](learning-with-ai-ideas.md#L156) |
| - | 서술형 첨삭 | 내 주장의 근거가 약한 곳 지적 받기 | [L157](learning-with-ai-ideas.md#L157) |
| - | 시험 불안 다루기 | 학습 계획과 회고로 범위를 좁히고, 의학적 조언은 하지 않음 | [L158](learning-with-ai-ideas.md#L158) |
| - | 목표 역산 로드맵 | 자격증 시험일에서 거꾸로 학습 일정 | [L162](learning-with-ai-ideas.md#L162) |
| - | 자투리 시간 인출 | 이동 중 한 문제씩, 조각 학습 설계 | [L163](learning-with-ai-ideas.md#L163) |
| - | 업무 지식 인출 훈련 | 회의 전 핵심 개념을 스스로 꺼내 보기 | [L164](learning-with-ai-ideas.md#L164) |
| - | 논문과 보고서 압축 검증 | 요약이 원문과 어긋나는지 대조 | [L165](learning-with-ai-ideas.md#L165) |
| - | 경험에 붙이기 | 새 개념을 내 업무 사례와 연결해 설명하기 | [L166](learning-with-ai-ideas.md#L166) |
| - | 한 번에 하나 | 큰 글씨, 짧은 단계, 같은 내용 반복을 기본값으로 | [L170](learning-with-ai-ideas.md#L170) |
| - | 생활 장면에 붙인 기억법 | 장보기, 약 복용 시간처럼 매일 쓰는 일과 연결 | [L171](learning-with-ai-ideas.md#L171) |
| - | 함께 하는 학습 | 가족이나 동료와 짝지어 확인하고 서로 설명하기 | [L172](learning-with-ai-ideas.md#L172) |
| - | 기억력과 인지 건강 효능 주장은 쓰지 않습니다. 근거 확인 전에는 확인필요로 남깁니다 | 7-5. 어르신 학습자 (성인 하위 변형) | [L173](learning-with-ai-ideas.md#L173) |
| - | 속도보다 정확성 | 시간 제한을 두지 않고 성공 경험을 쌓는 순서로 설계 | [L174](learning-with-ai-ideas.md#L174) |

### [사고 모델 및 에디토리얼 인포그래픽 확장 체크리스트 (Track A~D)](plans/mental-models-expansion-checklist.md) · 미착수 0건

- 미착수 추출 항목 없음 (모든 추출 항목 완료 또는 흡수 상태)

### [프롬프트 한 스푼: 한국·중국 유래 기법 추가 백로그](prompt-snippets-kr-cn-techniques.md) · 미착수 6건

| ID | 글감 제목 | 핵심 내용·메모 | 위치 |
| :--- | :--- | :--- | :--- |
| - | 세종 공법(貢法) 여론조사 | 시범 검증 | [L71](prompt-snippets-kr-cn-techniques.md#L71) |
| - | 바둑 사석(捨石) 작전 | 일부러 내주고 선수 잡기 | [L84](prompt-snippets-kr-cn-techniques.md#L84) |
| - | P2. 복판(复盘) 4단계 회고 | 중국 유래 | [L93](prompt-snippets-kr-cn-techniques.md#L93) |
| - | 한비자 형명참동(形名參同) 약속 | 실적 대조 | [L112](prompt-snippets-kr-cn-techniques.md#L112) |
| - | 주역 물극필반(物極必反) 강점 임계점 점검 | 중국 유래 | [L118](prompt-snippets-kr-cn-techniques.md#L118) |
| - | 대학 본말선후(本末先後) 순서 재정렬 | 중국 유래 | [L124](prompt-snippets-kr-cn-techniques.md#L124) |

### [사이트 기획 맞춤 추천 인물 아이디어 정리](recommended-figures-ideas.md) · 미착수 6건

| ID | 글감 제목 | 핵심 내용·메모 | 위치 |
| :--- | :--- | :--- | :--- |
| - | 제프 베이조스 (Jeff Bezos) · 추천도: 최상 | 1. 프롬프트 한 스푼 빈 영역 보강 인물 4명 | [L15](recommended-figures-ideas.md#L15) |
| - | 도널드 노먼 (Don Norman) · 추천도: 상 | 1. 프롬프트 한 스푼 빈 영역 보강 인물 4명 | [L21](recommended-figures-ideas.md#L21) |
| - | 리처드 파인만 (과학적 정직) · 추천도: 상 | 1. 프롬프트 한 스푼 빈 영역 보강 인물 4명 | [L27](recommended-figures-ideas.md#L27) |
| - | 이순신 (《난중일기》 · 장계 중심) · 추천도: 상 | 1. 프롬프트 한 스푼 빈 영역 보강 인물 4명 | [L33](recommended-figures-ideas.md#L33) |
| - | 신형철 평론가 | 2. 거장의 글쓰기 빈 영역 보강 인물 2명 (writing-masters-roadmap.md 기존 후보) | [L44](recommended-figures-ideas.md#L44) |
| - | 폴 그레이엄 (Paul Graham) | 2. 거장의 글쓰기 빈 영역 보강 인물 2명 (writing-masters-roadmap.md 기존 후보) | [L49](recommended-figures-ideas.md#L49) |

### [사마천 《사기(史記)》 콘텐츠 아이디어 정리](sima-qian-shiji-ideas.md) · 미착수 4건

| ID | 글감 제목 | 핵심 내용·메모 | 위치 |
| :--- | :--- | :--- | :--- |
| - | 1. 태사공왈(太史公曰) · 사실 서술과 내 평가 분리하기 (1순위 추천) | 후보 4종 (기존 페이지와 역할 분리) | [L15](sima-qian-shiji-ideas.md#L15) |
| - | 2. 호견법(互見法) · 한쪽에 몰아 쓰지 않고 입체적으로 그리기 | 후보 4종 (기존 페이지와 역할 분리) | [L25](sima-qian-shiji-ideas.md#L25) |
| - | 3. 불허미 불은악(不虛美 不隱惡) · 과장과 은폐 걷어 내기 | 후보 4종 (기존 페이지와 역할 분리) | [L32](sima-qian-shiji-ideas.md#L32) |
| - | 4. 기전체(紀傳體) · 시간순 나열 대신 3겹으로 구조화하기 | 후보 4종 (기존 페이지와 역할 분리) | [L39](sima-qian-shiji-ideas.md#L39) |

### [직업과 직업 유형으로 보는 사고법: 아이디어 정리](thinking-by-profession-ideas.md) · 미착수 19건

| ID | 글감 제목 | 핵심 내용·메모 | 위치 |
| :--- | :--- | :--- | :--- |
| PRO-01 | 탐정 (T1) | "있어야 하는데 보이지 않는 단서는 무엇인가?" [어휘: 단서 · 알리바이 · 동기 · 소거법 · 빠진 흔적] | [L96](thinking-by-profession-ideas.md#L96) |
| PRO-02 | 기자 (T1) | "이 말을 누가, 왜 지금, 어떤 근거로 하는가?" [어휘: 1차 취재원 · 교차 검증 · 이해충돌 · 육하원칙] | [L97](thinking-by-profession-ideas.md#L97) |
| PRO-03 | 역사학자 (T1) | "이 기록은 누구의 시선으로 살아남았는가?" [어휘: 1차 사료 · 기록자 편향 · 시대 맥락 · 사후 판단 경계] | [L98](thinking-by-profession-ideas.md#L98) |
| PRO-04 | 과학자 (T1) | "내 생각이 틀렸다면 어떤 결과가 나와야 하는가?" [어휘: 가설 · 대조군 · 반증 가능성 · 재현성 · 표본] | [L99](thinking-by-profession-ideas.md#L99) |
| PRO-05 | 응급의 (T2) | "지금 당장 목숨(핵심)을 위협하는 최악부터 배제했는가?" [어휘: 트리아지 · 골든타임 · 배제 진단(Rule-out) · 바이탈] | [L100](thinking-by-profession-ideas.md#L100) |
| PRO-06 | 판사 · 변호사 (T2) | "누가 증명해야 하고, 경계선 밖 예외는 어떻게 다루는가?" [어휘: 쟁점 · 요건 사실 · 증명 책임 · 예외 조항 · 선례] | [L101](thinking-by-profession-ideas.md#L101) |
| PRO-07 | QA · 감사인 (T2) | "정상 사용자는 괜찮아도, 이상하게 쓰는 1%가 누르면 어떻게 깨지나?" [어휘: 경계값 · 정상 경로 밖 · 재현 조건 · 통제 누락] | [L102](thinking-by-profession-ideas.md#L102) |
| PRO-08 | 소프트웨어 개발자 (T3) | "입력·출력·예외를 명확히 하고, 어긋난 단계를 재현·고립시킬 수 있는가?" [어휘: 문제 분해 · 추상화 · 조건과 분기 · 예외 처리 · 디버깅] | [L103](thinking-by-profession-ideas.md#L103) |
| PRO-09 | 건축가 (T3) | "사람이 실제로 이 공간에 들어와 움직일 때 어디서 불편할까?" [어휘: 동선 · 하중(제약) · 스케일 · 채광 · 사용 후 변형] | [L104](thinking-by-profession-ideas.md#L104) |
| PRO-10 | 셰프 (T3) | "불을 올리기 전에 손질과 순서를 다 맞춰 두었는가?" [어휘: 미장플라스(사전 준비) · 타이밍 · 열 제어 · 동선 · 맛의 균형] | [L105](thinking-by-profession-ideas.md#L105) |
| PRO-11 | 물류 · 공정 엔지니어 (T3) | "전체를 빠르게 하려면 어느 한 지점의 병목부터 풀어야 하는가?" [어휘: 병목(Bottleneck) · 리드타임 · 재고 버퍼 · 처리량] | [L106](thinking-by-profession-ideas.md#L106) |
| PRO-12 | 인류학자 (T4) | "이 집단이 너무 당연하게 여겨서 말조차 안 하는 규칙은 무엇인가?" [어휘: 낯설게 보기 · 참여 관찰 · 암묵적 규칙 · 말과 행동의 괴리] | [L107](thinking-by-profession-ideas.md#L107) |
| PRO-13 | 사회복지사 (T4) | "이 어려움을 개인 의지 탓으로 보기 전에 주변 환경과 자원을 살폈는가?" [어휘: 환경 속의 인간 · 자원 연결 · 취약 지점 · 지속 가능성] | [L108](thinking-by-profession-ideas.md#L108) |
| PRO-14 | 교사 · 코치 (T4) | "이 사람이 지금 막힌 지점이 지식 부족인가, 전제 오해인가?" [어휘: 눈높이(비계 설정) · 오개념 진단 · 질문 · 피드백 시점] | [L109](thinking-by-profession-ideas.md#L109) |
| PRO-15 | 협상가 (T4) | "상대가 요구하는 말 뒤에 숨은 진짜 필요와 퇴로는 무엇인가?" [어휘: 입장 vs 이해관계 · BATNA · 체면과 퇴로 · 파이 키우기] | [L110](thinking-by-profession-ideas.md#L110) |
| PRO-16 | 편집자 (T5) | "이 중에서 무엇을 빼야 남은 내용이 가장 선명하게 들릴까?" [어휘: 덜어내기(컷) · 리드(첫 줄) · 독자 시선 · 구조와 호흡] | [L111](thinking-by-profession-ideas.md#L111) |
| PRO-17 | 코미디언 (T5) | "다들 진지하게 넘기는 이 상황에서 제일 이상하고 모순된 지점은?" [어휘: 기대와 배반 · 관찰 디테일 · 숨은 모순 · 타이밍] | [L112](thinking-by-profession-ideas.md#L112) |
| PRO-18 | 큐레이터 · 영화감독 (T5) | "같은 재료라도 어떤 순서와 틀에 놓아야 의미가 살아나는가?" [어휘: 맥락 배치 · 프레이밍 · 시선 유도 · 생략과 여백] | [L113](thinking-by-profession-ideas.md#L113) |
| PRO-19 | 바둑기사 · 기업가 (T6) | "작은 이익에 매달리다 전체 판의 주도권을 놓치고 있지 않은가?" [어휘: 대세관 · 두터움 · 선수와 후수 · 작은 실험 · 복기] | [L114](thinking-by-profession-ideas.md#L114) |

### [AI와 함께 생각하기: 동양 사고법 코스 아이디어 정리](thinking-with-ai-eastern-ideas.md) · 미착수 126건

| ID | 글감 제목 | 핵심 내용·메모 | 위치 |
| :--- | :--- | :--- | :--- |
| - | 원효 화쟁(和諍) | 대립 주장 각각이 참이 되는 조건, 숨은 기준 차이, 상위 통합안 | [L56](thinking-with-ai-eastern-ideas.md#L56) |
| - | 정조 탕평·경연식 토론 | 반대 입장을 함께 앉혀 듣는 구조 | [L57](thinking-with-ai-eastern-ideas.md#L57) |
| - | 공자 중용 | 극단을 피하는 균형 판단 | [L58](thinking-with-ai-eastern-ideas.md#L58) |
| - | 손자병법 선승구전 | 오사칠계(도·천·지·장·법) | [L62](thinking-with-ai-eastern-ideas.md#L62) |
| - | 손자병법 지피지기 | 내 약점과 상대 약점 모두 파악 | [L63](thinking-with-ai-eastern-ideas.md#L63) |
| - | 불교 사성제(고·집·멸·도) | 문제, 원인, 목표 상태, 처방의 4단계 진단 | [L64](thinking-with-ai-eastern-ideas.md#L64) |
| - | 율곡 시무 진단 | 시급한 현안 진단과 처방 (개념 정리 덜 됨, 후순위) | [L65](thinking-with-ai-eastern-ideas.md#L65) |
| - | 묵자 삼표법(三表法) | 주장을 근거, 사례, 실효 세 기준으로 검증 | [L69](thinking-with-ai-eastern-ideas.md#L69) |
| - | 한비자 형명참동(形名參同) | 내세운 명분과 실제 근거 대조 | [L70](thinking-with-ai-eastern-ideas.md#L70) |
| - | 공자 정명(正名) | 말과 실제를 일치시키기 | [L71](thinking-with-ai-eastern-ideas.md#L71) |
| - | 실학 실사구시 | 사실에 근거한 실용 해답 찾기 | [L72](thinking-with-ai-eastern-ideas.md#L72) |
| - | 주역 물극필반(物極必反) | 강점이 극단에 이를 때의 역효과 | [L76](thinking-with-ai-eastern-ideas.md#L76) |
| - | 노자 무위·유약승강강 | 억지로 밀지 않고 흐름에 맞추기 | [L77](thinking-with-ai-eastern-ideas.md#L77) |
| - | 불교 중도(中道) | 양 극단을 피하는 판단 | [L78](thinking-with-ai-eastern-ideas.md#L78) |
| - | 박지원 법고창신(法古創新) | 지킬 본질과 바꿀 형식 분리 | [L82](thinking-with-ai-eastern-ideas.md#L82) |
| - | 장자 상대주의(호접몽·포정해우) | 내 관점의 한계, 결을 따르는 숙련 | [L84](thinking-with-ai-eastern-ideas.md#L84) |
| - | 불교 연기(緣起) | 원인과 결과의 연결 구조 (시스템 사고 4코스와 연결 가능) | [L85](thinking-with-ai-eastern-ideas.md#L85) |
| - | 왕양명 지행합일 | 아는 것과 행동의 일치 | [L89](thinking-with-ai-eastern-ideas.md#L89) |
| - | 퇴계·율곡 격물치지·거경궁리 | 집중해서 이치를 파고드는 학습 | [L90](thinking-with-ai-eastern-ideas.md#L90) |
| - | 카이젠(개선), 미야모토 무사시 『오륜서』 | 작은 개선의 누적, 실전 원리 | [L91](thinking-with-ai-eastern-ideas.md#L91) |
| - | 위 후보 각각의 출처(원문, 서명, 인물)를 웹과 1차 문헌으로 확인한다. | 4-1. 후보 풀 확정 | [L97](thinking-with-ai-eastern-ideas.md#L97) |
| - | 후보별로 AI 활용 연결점을 한 줄로 적는다. (연결이 억지스러우면 제외) | 4-1. 후보 풀 확정 | [L98](thinking-with-ai-eastern-ideas.md#L98) |
| - | 후보별로 프롬프트 구조가 선명한지 판정한다. (단계, 질문, 체크리스트로 만들 수 있는가) | 4-1. 후보 풀 확정 | [L99](thinking-with-ai-eastern-ideas.md#L99) |
| - | 기존 한 스푼, 6코스 페이지와 중복되는 항목을 표시한다. | 4-1. 후보 풀 확정 | [L100](thinking-with-ai-eastern-ideas.md#L100) |
| - | 우선순위 후보 10개 이내로 압축한다. | 4-1. 후보 풀 확정 | [L101](thinking-with-ai-eastern-ideas.md#L101) |
| - | A, B, C 중 방향을 정한다. | 4-2. 구성안 결정 (사용자 판단 필요) | [L105](thinking-with-ai-eastern-ideas.md#L105) |
| - | 방향이 B 또는 C라면, 코스 추가가 데이터 추가만으로 가능한지 읽기 전용으로 점검한다. (data/navigation.json의 course  | 4-2. 구성안 결정 (사용자 판단 필요) | [L106](thinking-with-ai-eastern-ideas.md#L106) |
| - | 코스 추가가 아키텍처 변경으로 판정되면 AGENTS.md 기준대로 보고서와 사전 승인을 받는다. | 4-2. 구성안 결정 (사용자 판단 필요) | [L107](thinking-with-ai-eastern-ideas.md#L107) |
| - | 부(部) 구성과 회차 수를 정한다. (처음엔 4~5회차 규모로 작게 시작) | 4-3. 코스 설계 (방향 확정 후) | [L111](thinking-with-ai-eastern-ideas.md#L111) |
| - | 회차마다 연결할 한 스푼 페이지와 실습 문제를 지정한다. | 4-3. 코스 설계 (방향 확정 후) | [L112](thinking-with-ai-eastern-ideas.md#L112) |
| - | 회차마다 출처 검증 체크를 넣는다. | 4-3. 코스 설계 (방향 확정 후) | [L113](thinking-with-ai-eastern-ideas.md#L113) |
| - | 고전 인용과 해석에서 "원효가 AI를 말했다" 식의 과장이 없는지 점검한다. 원리를 빌려 쓴다고 밝히는 기존 한 스푼 톤을 유지한다. | 4-3. 코스 설계 (방향 확정 후) | [L114](thinking-with-ai-eastern-ideas.md#L114) |
| - | 돈오점수(頓悟漸修) | 지눌 · 통찰은 한 번에, 습관 교정은 오래 · 근거 확인됨 · 높음 | [L135](thinking-with-ai-eastern-ideas.md#L135) |
| - | 정혜쌍수(定慧雙修) | 지눌 · 집중 정리(정)와 비판 분석(혜)을 함께 · 확인됨 · 중간 | [L136](thinking-with-ai-eastern-ideas.md#L136) |
| - | 일즉다 다즉일(법성게) | 의상 · 부분과 전체를 오가며 보기 · 확인됨 · 중간 | [L137](thinking-with-ai-eastern-ideas.md#L137) |
| - | 사법계 관점 이동(事와 理) | 화엄 계열 · 사실 나열, 원리 추출, 다른 사실에 적용 · 확인됨(의상 직접 서술은 불확실) · 중간 | [L138](thinking-with-ai-eastern-ideas.md#L138) |
| - | 사단칠정 논변 | 퇴계와 고봉 서간 · 상대 글을 조목별로 쪼개 반박하고 수용하며 입장 수정 · 확인됨 · 높음 (AI와 대립 토론 연습) | [L139](thinking-with-ai-eastern-ideas.md#L139) |
| - | 수미상응 | 율곡 · 위기를 예측해 평시에 준비 · 확인됨 (십만양병설은 후대 전승이므로 인용 시 단서 필요) | [L140](thinking-with-ai-eastern-ideas.md#L140) |
| - | 공법 여론조사와 보완 | 세종 · 반대 여론을 데이터로 확인해 제도에 반영 · 확인됨(규모와 비율은 연구마다 차이) · 높음 | [L141](thinking-with-ai-eastern-ideas.md#L141) |
| - | 집현전 숙의 | 세종 · 같은 문제를 관점별 학자가 검토 · 확인됨(개별 토론 형식은 후대 해석 포함) · 높음 (다중 페르소나) | [L142](thinking-with-ai-eastern-ideas.md#L142) |
| - | 지피지기 | 선승구전의 이순신 적용 · 병법 원전 확인됨, 명량 적용은 후대 해설 · 중간 | [L143](thinking-with-ai-eastern-ideas.md#L143) |
| - | 훈민정음 제자해 원리 | 최소 단위를 정하고 규칙으로 확장 · 확인됨(해례본 현존) · 높음 (분해와 체계화) | [L144](thinking-with-ai-eastern-ideas.md#L144) |
| - | 경(敬) 주일무적 | 퇴계 · 한 번에 한 가지에 집중 · 확인됨 · 중간 | [L145](thinking-with-ai-eastern-ideas.md#L145) |
| - | 성학십도 도식 사고 | 퇴계 · 복잡한 주제를 도표 하나와 해설 한 단락으로 압축 · 확인됨 · 높음 (시각화, 요약) | [L146](thinking-with-ai-eastern-ideas.md#L146) |
| - | 속담 대조 사고 | 상반된 속담을 상황별 기준으로 판단 · 속담은 확인됨, 사고법 해석은 불확실 · 중간 | [L147](thinking-with-ai-eastern-ideas.md#L147) |
| - | 거안사위 | 유비무환 · 《서경》·《좌전》 · 한국 고유성은 약함 · 중간 (사전 부검과 유사) | [L148](thinking-with-ai-eastern-ideas.md#L148) |
| - | 필사즉생 | 이순신 · 후대 전승, 직접 기록 아님 · 약함 (보조 소재로만) | [L149](thinking-with-ai-eastern-ideas.md#L149) |
| - | 명가(名家) 백마비마 | 지물론 · 공손룡 · 개념의 내포와 외연 구분, 이름과 실체 구분 · 확인됨 · 높음 (프롬프트 모호성 점검) | [L154](thinking-with-ai-eastern-ideas.md#L154) |
| - | 격물궁리 | 주희 · 개별 사례를 쌓아 공통 원리로 관통 · 확인됨 · 높음 | [L155](thinking-with-ai-eastern-ideas.md#L155) |
| - | 융중대 | 《삼국지》 제갈량 · 세력 평가, 거점 선택, 단계별 경로 설계 · 확인됨 · 높음 (전략 기획) | [L156](thinking-with-ai-eastern-ideas.md#L156) |
| - | 사기 태사공왈 평론 방식 | 사마천 · 사실 서술과 평가를 분리 · 확인됨(현대 기법으로 쓰는 건 해석) · 높음 (사실과 의견 분리) | [L157](thinking-with-ai-eastern-ideas.md#L157) |
| - | 화성기위 | 정명 · 순자 · 타고난 경향은 규칙과 환경, 훈련으로 바꾼다 · 확인됨 · 중간 (습관 설계) | [L158](thinking-with-ai-eastern-ideas.md#L158) |
| - | 사단 | 추은·확충 · 맹자 · 작은 공감 단서를 유추로 확장 · 확인됨 · 중간 | [L159](thinking-with-ai-eastern-ideas.md#L159) |
| - | 주위상계(走為上計) | 불리하면 손실을 줄이고 철수 · 구절은 확인됨, 36계 책은 후대 전승 · 중간 | [L160](thinking-with-ai-eastern-ideas.md#L160) |
| - | 변역 | 불역·간역 · 역위 계통 · 변하는 것, 변하지 않는 것, 단순 원리 · 후대 전승 · 중간 | [L161](thinking-with-ai-eastern-ideas.md#L161) |
| - | 상선약수 | 《도덕경》 8장 · 낮은 곳에 머물고 형태에 맞춰 흐름 · 확인됨 · 약함~중간 | [L162](thinking-with-ai-eastern-ideas.md#L162) |
| - | 신독 | 《중용》·《대학》 · 보는 이 없을 때의 기준으로 점검 · 확인됨 · 약함 | [L163](thinking-with-ai-eastern-ideas.md#L163) |
| - | 일일삼성 | 《논어》 증자 · 하루 3문항 점검 · 확인됨 · 약함 | [L164](thinking-with-ai-eastern-ideas.md#L164) |
| - | 귀곡자 | 상대 반응을 열고 닫으며 설득 · 불확실(저자와 성립 시기 논쟁) · 보조 소재로만 | [L165](thinking-with-ai-eastern-ideas.md#L165) |
| - | 결경채 타여장(증국번) | 후대 전승, 증국번 본인 문구인지 불확실 · 보조 소재로만 | [L166](thinking-with-ai-eastern-ideas.md#L166) |
| - | 팔조목 | 《대학》 · 단계별 선행 조건 · 확인됨 · 중간 (기존 본말선후와 중복, 차별 지점 필요) | [L167](thinking-with-ai-eastern-ideas.md#L167) |
| - | 사상마련 | 왕양명 · 기존 지행합일과 중복 · 약함 | [L168](thinking-with-ai-eastern-ideas.md#L168) |
| - | 묵가 절용 | 비공 비용편익 · 기존 삼표법과 계열 중복 · 중간 | [L169](thinking-with-ai-eastern-ideas.md#L169) |
| - | 수파리(守破離) | 형을 지키고, 깨고, 떠나는 3단계 학습 · 후대 전승 (센노 리큐 원작으로 단정 금지, 『리큐백수』 와카에서 후대에 형성) · 강함 | [L173](thinking-with-ai-eastern-ideas.md#L173) |
| - | 석문심학 | 이시다 바이간 · 정직과 검약, 이익은 정당한 봉사의 대가 · 확인됨 · 보통 | [L174](thinking-with-ai-eastern-ideas.md#L174) |
| - | 삼방요시(三方よし) | 오미 상인 · 판매자, 구매자, 사회 3관점 · 용어는 현대, 가훈이 원형 · 강함 | [L175](thinking-with-ai-eastern-ideas.md#L175) |
| - | 도요타 생산방식 | 오노 다이이치 · 낭비 제거, 문제 시 멈춤, 현장 확인 · 확인됨 · 강함 | [L176](thinking-with-ai-eastern-ideas.md#L176) |
| - | 호렌소(報連相) | 보고, 연락, 상담 분류 · 후대 전승(출처 미확정) · 강함 | [L177](thinking-with-ai-eastern-ideas.md#L177) |
| - | QC 7도구(파레토, 층별 등) | 이시카와 가오루 · 확인됨 · 강함 (피시본은 기존 한 스푼에 있음) | [L178](thinking-with-ai-eastern-ideas.md#L178) |
| - | 공안 | 하쿠인 · 해결되지 않는 질문으로 상식 틀 깨기 · 확인됨 · 보통 | [L179](thinking-with-ai-eastern-ideas.md#L179) |
| - | 오륜서 관견이견(觀見二目) | 미야모토 무사시 · 멀리 보는 눈과 가까이 보는 눈 구분 · 확인됨 · 보통 | [L180](thinking-with-ai-eastern-ideas.md#L180) |
| - | 간(間) | 여백 · 불필요한 요소 제거 · 불확실 · 보통 | [L181](thinking-with-ai-eastern-ideas.md#L181) |
| - | 와비사비 | 결함 속에서 가치 찾기 · 후대 전승 · 보통 | [L182](thinking-with-ai-eastern-ideas.md#L182) |
| - | 이키가이 | 가미야 미에코 · 원전 확인됨, 벤다이어그램은 서구 변형 · 보통 | [L183](thinking-with-ai-eastern-ideas.md#L183) |
| - | 정법안장 사고 | 도겐 · 확인됨, 사고 도구화 해석 필요 · 약함 | [L184](thinking-with-ai-eastern-ideas.md#L184) |
| - | 하가쿠레 | 큰 결정일수록 가볍고 빠르게 · 확인됨(문구 재확인 필요) · 약함 | [L185](thinking-with-ai-eastern-ideas.md#L185) |
| - | 사구분별(Catuṣkoṭi) | 용수 《중론》 · 있다/없다/둘 다/둘 다 아님 4가지로 명제 검토 · 확인됨 · 강함 | [L191](thinking-with-ai-eastern-ideas.md#L191) |
| - | 인명(因明) 삼지작법 | 진나, 현장 번역 · 주장, 이유, 예로 논증 검증 · 확인됨(오류 분류는 재확인) · 강함 | [L192](thinking-with-ai-eastern-ideas.md#L192) |
| - | 티베트 교학 토론 | 겔룩파 · 도전자가 귀결을 제시해 모순을 드러내는 훈련 · 확인됨 · 강함 | [L193](thinking-with-ai-eastern-ideas.md#L193) |
| - | 틱낫한 마음챙김 | 상즉(Interbeing) · 반응 전에 멈추고 상호의존으로 보기 · 확인됨(사고 도구화는 해석) · 보통 | [L194](thinking-with-ai-eastern-ideas.md#L194) |
| - | 팔불중도 | 용수 · 양극단 부정으로 이분법 해체 · 확인됨 · 보통 | [L195](thinking-with-ai-eastern-ideas.md#L195) |
| - | 니야야 오지작법(Pañcāvayava) | 주장, 이유, 예시, 적용, 결론의 5단 논증 · 확인됨(성립 연대는 불확실) · 높음 | [L232](thinking-with-ai-eastern-ideas.md#L232) |
| - | 프라마나 4종 | 지각, 추론, 비유, 증언 중 어느 근거인지 구분 · 확인됨 · 높음 (출처 검증, 환각 점검) | [L233](thinking-with-ai-eastern-ideas.md#L233) |
| - | 헷바바사(오류 이유 5유형) | 논증이 어디서 잘못되는지 진단 · 확인됨(세부 명칭은 학파별 차이) · 높음 | [L234](thinking-with-ai-eastern-ideas.md#L234) |
| - | 니야야 토론 3형식(바다 | 잘파·비탄다) · 진리 탐구형과 승리 추구형 구분 · 확인됨 · 중간 | [L235](thinking-with-ai-eastern-ideas.md#L235) |
| - | 상키야 25원리 분해법 | 관찰자, 대상, 구성 요소로 나눔 (형이상학은 제외하고 틀만) · 확인됨 · 중간 | [L236](thinking-with-ai-eastern-ideas.md#L236) |
| - | 사트카리야바다 인과론 비교 | 같은 사건을 두 인과 전제로 해석 · 확인됨 · 중간 | [L237](thinking-with-ai-eastern-ideas.md#L237) |
| - | 미맘사 해석 규칙 | 문장을 명령, 설명, 찬사로 분류하고 충돌 규정 조정 · 확인됨 · 높음 (지시문, 약관 해석) | [L238](thinking-with-ai-eastern-ideas.md#L238) |
| - | 안네칸타바다(자이나 다면적 실재론) | 한 사안을 여러 관점으로 보고 각 한계 명시 · 확인됨(마하비라 직접 설법은 후대 전승) · 높음 (사구분별과 인접, 차별화 필요) | [L239](thinking-with-ai-eastern-ideas.md#L239) |
| - | 나야바다(관점론) | 모든 진술은 어떤 관점에서만 참 · 확인됨 · 높음 (보편 진술 완화) | [L240](thinking-with-ai-eastern-ideas.md#L240) |
| - | 아비다르마 요소 분석 | 경험을 최소 요소로 쪼갬 · 확인됨 · 중간 | [L241](thinking-with-ai-eastern-ideas.md#L241) |
| - | 아르타샤스트라 이해관계자 지도(만다라 이론) | 우군, 적, 중립, 이웃의 이웃 분류 · 확인됨(저자와 편찬은 논쟁) · 중간 | [L242](thinking-with-ai-eastern-ideas.md#L242) |
| - | 판차탄트라 우화 추론 | 교훈과 그 교훈이 성립하지 않는 조건 · 확인됨(저자는 후대 전승) · 중간 | [L243](thinking-with-ai-eastern-ideas.md#L243) |
| - | 간디 사티아그라하 사고 틀 | 상대 인격은 존중하고 입장은 비판, 수단과 목적 일치 점검 · 확인됨 · 중간 | [L244](thinking-with-ai-eastern-ideas.md#L244) |
| - | 주가드(Jugaad) | 제약 하의 즉흥 창의 · 개념은 확인됨, 사상 계보와 학술 근거는 얇음 · 높음 | [L245](thinking-with-ai-eastern-ideas.md#L245) |
| - | 칼라마 경 검증 원칙 | 전승, 권위, 소문이 아닌 결과로 검증 · 확인됨(경전) · 높음 (기존 불교 항목과 중복 가능) | [L249](thinking-with-ai-eastern-ideas.md#L249) |
| - | 위빠사나 관찰 라벨링(마하시 방식) | 생각을 판단 없이 이름 붙여 관찰 · 20세기 문헌 확인됨 · 중간 (명상 지도는 제외) | [L250](thinking-with-ai-eastern-ideas.md#L250) |
| - | 말레이 판툰 대구 구조 | 자연 이미지와 의미의 간접 연결 · 장르는 확인됨, 사고법은 창작적 해석 · 약함 | [L251](thinking-with-ai-eastern-ideas.md#L251) |
| - | 무샤와라 | 무파카트 합의 · 다수결 대신 충분한 협의 · 관행은 확인됨, 고문헌 근거 불확실 · 약함 | [L252](thinking-with-ai-eastern-ideas.md#L252) |
| - | 쿠타드구 빌릭 4덕목 대화 | 유숩 하스 하집(1069/70) · 정의, 행운, 지성, 만족 입장에서 각각 조언 · 확인됨(문헌) · 중간 (4인 역할 토론) | [L257](thinking-with-ai-eastern-ideas.md#L257) |
| - | 칭기즈칸 야사 | 원문 소실, 후대 사료 재구성 · 후대 전승 · 약함 | [L258](thinking-with-ai-eastern-ideas.md#L258) |
| - | 비리그(칭기즈칸 격언) | 진위 논쟁 · 불확실, 인용 신중 · 약함 | [L259](thinking-with-ai-eastern-ideas.md#L259) |
| - | 브라우저가 가능한 환경(Chrome 원격 디버깅 활성화 | chrome://inspect/#remote-debugging) 또는 직접 열람으로 1차 출처 URL을 확인한다: 조선왕조실록(sillok.history.go.kr), 한국고전종합DB(db.itkc.or.kr), 한 | [L298](thinking-with-ai-eastern-ideas.md#L298) |
| - | 검증 통과 항목만 "사고 유형별 후보 풀"(3장)에 확정 반영한다. | 9-4. 후속 체크리스트 | [L299](thinking-with-ai-eastern-ideas.md#L299) |
| - | 한 항목마다 검증자, 날짜, 확인한 URL을 이 문서에 남긴다. | 9-4. 후속 체크리스트 | [L300](thinking-with-ai-eastern-ideas.md#L300) |
| - | 이창호 9단 '51%와 두터움' (프레임 뒤집기) · 100 | 0 난전 대신 반집 승부(작은 우위 누적)로 목표 재정의, 실패 타격이 적은 두터운 선택 · 높음 (의사결정·리스크) | [L306](thinking-with-ai-eastern-ideas.md#L306) |
| - | 조훈현 9단 '대세관(大勢觀)과 전신(轉身)' | 국지전·매몰비용(부분 최적)을 버리고 판 전체 요충지로 이동 · 높음 (전략 전환) | [L307](thinking-with-ai-eastern-ideas.md#L307) |
| - | 사석(捨石) 작전 | 일부러 작은 돌을 내주고 시간·세력·주도권(선수)을 얻는 능동적 양보 설계 · 높음 (협상·기획) | [L308](thinking-with-ai-eastern-ideas.md#L308) |
| - | 이세돌 9단 '패러다임 바깥의 수' | AI가 내놓은 무난한 최선 3개 외에, 전제를 깬 비주류 선택지 탐색 · 높음 (발상 전환) | [L309](thinking-with-ai-eastern-ideas.md#L309) |
| - | 서봉수 9단 '야전(野戰)과 생존력' | 정석과 완벽한 조건이 없을 때 최소 자원으로 버티고 우회하는 현장 대응 · 중간 (제약 하 실행) | [L310](thinking-with-ai-eastern-ideas.md#L310) |
| - | 한국 바둑식 복기(復棋) | 실제 선택과 당시 머릿속 참고도를 나란히 놓아 시야가 좁아진 순간을 복원 · 중간 (복판, 의사결정 일지와 차별화 필요) | [L311](thinking-with-ai-eastern-ideas.md#L311) |
| - | 군신좌사 & 변증시치 | 허준 《동의보감》 · 주역(군)·보조(신)·부작용 완화(좌)·전달(사) 4역할 분담으로 처방 균형 설계 · 확인됨 · 높음 | [L319](thinking-with-ai-eastern-ideas.md#L319) |
| - | 사상의학 동병이치 | 이제마 《동의수세보원》 · 같은 문제라도 대상 유형(초보/숙련 등)에 따라 해법과 주의점 분기 · 확인됨 · 높음 | [L320](thinking-with-ai-eastern-ideas.md#L320) |
| - | 실옹 | 허자 관점 역전 · 홍대용 《의산문답》 · 내 편견(허자)과 외부 시선(실옹)의 대화로 전제 3가지 반박 · 확인됨 · 높음 | [L321](thinking-with-ai-eastern-ideas.md#L321) |
| - | 추측과 증험 분리 | 최한기 《기측체의》·《신기통》 · 감각 팩트, 가설·추론, 실증 검증(증험) 3단계 엄격 분리 · 확인됨 · 높음 | [L322](thinking-with-ai-eastern-ideas.md#L322) |
| - | 참여 TV & 우연성 개입 | 백남준 〈참여 TV〉 · 정석 출력 대신 무작위 제약·참여자 개입으로 예상 밖 대안 도출 · 확인됨 · 높음 | [L323](thinking-with-ai-eastern-ideas.md#L323) |
| - | '해봤어?' 유조선 공법 | 정주영(서산 간척지) · 불가능 이유 중 치명적 병목 1개를 다른 분야 기존 자산으로 우회 해결 · 확인됨(구술 전승 포함) · 높음 | [L324](thinking-with-ai-eastern-ideas.md#L324) |
| - | 무실역행 & 점진공부 | 도산 안창호(흥사단) · 공론을 걷어내고 오늘 30분 안에 실행할 최소 행동 3단계로 쪼개기 · 확인됨 · 높음 | [L325](thinking-with-ai-eastern-ideas.md#L325) |
| - | 모방에서 근원으로 | 백범 김구 《백범일지》 · 모범 답안 모방 대신 고유 경험이 담긴 독자 가치 2가지 도출 · 확인됨 · 중간 | [L326](thinking-with-ai-eastern-ideas.md#L326) |
| - | 어린이 눈높이 존중 | 소파 방정환 「어린이 선언」 · 교정·훈계 대신 동등한 주체로 존중하는 질문 3개 · 확인됨 · 중간 | [L327](thinking-with-ai-eastern-ideas.md#L327) |
| - | 구리거울 이중 성찰 | 윤동주 「참회록」·「서시」 · 변명 없는 과거 직시와 내일 적용할 행동 기준 1줄 회고 · 확인됨 · 중간 | [L328](thinking-with-ai-eastern-ideas.md#L328) |
| - | 온돌 간접 흐름 설계 | 전통 온돌(부넘기·구들장·개자리) · 병목 압축(핵심 1줄) → 축적(근거 저장) → 체류(반추 질문) 글·설득 리듬 설계 · 확인됨(과학적 재해석) · 높음 | [L332](thinking-with-ai-eastern-ideas.md#L332) |
| - | 한옥 처마 가변 조절 | 전통 한옥 처마 · 상황·독자 수준 변화에 따라 출력 길이·깊이가 자동 조절되는 기준표 설계 · 확인됨(과학적 재해석) · 중간 | [L333](thinking-with-ai-eastern-ideas.md#L333) |
| - | 두레 | 품앗이·김장 분업 · 전통 공동체 협업 · 큰 과업을 [준비·실행·검수·공유] 4역할로 쪼개 AI와 사람 분업표 작성 · 확인됨 · 중간 | [L334](thinking-with-ai-eastern-ideas.md#L334) |
| - | 눈치 (고맥락→저맥락 번역) | 한국 고맥락 소통 문화 · 짧은 거절·모호한 메일 이면의 숨은 우려 3가지와 오해 없는 확인 질문 2개 · 해석적 재구성 · 높음 | [L338](thinking-with-ai-eastern-ideas.md#L338) |
| - | 빨리빨리 vs 정확성 2단 게이트 | 한국 압축성장 작업 문화 · 1분 거친 초안 3개(속도) + 오류·근거 부족 냉정 감수(정확성) 분리 · 해석적 재구성 · 중간 | [L339](thinking-with-ai-eastern-ideas.md#L339) |

### [AI와 함께 생각하기 · 7코스 이후 시리즈 글감 마스터 카탈로그](thinking-with-ai-next-course-ideas.md) · 미착수 44건

| ID | 글감 제목 | 핵심 내용·메모 | 위치 |
| :--- | :--- | :--- | :--- |
| T001 | 비판적 사고와 논증 | 이 근거로 어디까지 주장할 수 있을까? [정규 코스 / 8코스 후보] | [L733](thinking-with-ai-next-course-ideas.md#L733) |
| T002 | 게임 이론과 협상 사고 | 어떤 규칙이면 서로 협력할까? [정규 코스 / 8코스 후보] | [L734](thinking-with-ai-next-course-ideas.md#L734) |
| T003 | 디자인 사고와 창조적 문제 해결 | 새 대안을 어떻게 만들고 고를까? [정규 코스 / 8코스 후보] | [L735](thinking-with-ai-next-course-ideas.md#L735) |
| T004 | 비개발자를 위한 컴퓨팅 사고 | 예외가 생겨도 작동할 절차는 무엇일까? [정규 코스 / 8코스 후보] | [L736](thinking-with-ai-next-course-ideas.md#L736) |
| T005 | 상설 실전연습실 | 내 고민에 어떤 사고법을 먼저 쓸까? [실전연습실 / 실전 코너] | [L737](thinking-with-ai-next-course-ideas.md#L737) |
| T006 | 한 가지 문제, 아홉 가지 사고법 | 관점을 바꾸면 어떤 자료가 필요할까? [실전연습실 / 실전 코너] | [L738](thinking-with-ai-next-course-ideas.md#L738) |
| T007 | 생각의 오류 박물관 | 그때 어떤 질문을 놓쳤을까? [실전연습실 / 실전 코너] | [L739](thinking-with-ai-next-course-ideas.md#L739) |
| T008 | AI와 인간의 사고 대결 | 양쪽 모두 놓친 대안은 무엇일까? [실전연습실 / 실전 코너] | [L740](thinking-with-ai-next-course-ideas.md#L740) |
| T009 | 서양 실천 철학과 판단의 주권 | 압박 속에서 내 기준을 어떻게 지킬까? [정규 코스 / 9코스+ 대기] | [L741](thinking-with-ai-next-course-ideas.md#L741) |
| T015 | 미래 시나리오 사고 | 예상 밖의 미래에도 쓸모 있는 준비는 무엇일까? [정규 코스 / 9코스+ 대기] | [L747](thinking-with-ai-next-course-ideas.md#L747) |
| T016 | 전략적 사고 | 무엇을 포기해야 집중할 수 있을까? [단편 특강 / 9코스+ 대기] | [L748](thinking-with-ai-next-course-ideas.md#L748) |
| T019 | 역사에서 배우는 사고법 | 과거의 성공 조건이 지금도 같을까? [단편 특강 / 9코스+ 대기] | [L751](thinking-with-ai-next-course-ideas.md#L751) |
| T020 | 윤리적 사고 | 효율과 공정성이 충돌하면 무엇을 지킬까? [정규 코스 / 9코스+ 대기] | [L752](thinking-with-ai-next-course-ideas.md#L752) |
| T025 | 집단지성과 회의 설계 | 어떻게 해야 흩어진 단서가 회의에 모일까? [정규 코스 / 9코스+ 대기] | [L757](thinking-with-ai-next-course-ideas.md#L757) |
| T030 | 직업별로 배우는 사고법 | 같은 사건에서 직업마다 무엇을 먼저 볼까? [단편 특강 / 9코스+ 대기] | [L762](thinking-with-ai-next-course-ideas.md#L762) |
| T031 | 인류를 바꾼 질문들 | 질문 하나가 내 선택을 어떻게 바꿀까? [단편 특강 / 9코스+ 대기] | [L763](thinking-with-ai-next-course-ideas.md#L763) |
| T032 | 사고실험 연구소 | 조건 하나가 바뀌면 판단도 바뀔까? [단편 특강 / 9코스+ 대기] | [L764](thinking-with-ai-next-course-ideas.md#L764) |
| T033 | 데이터와 통계적 사고 | 누가 빠지면 같은 수치의 뜻이 바뀔까? [단편 특강 / 9코스+ 대기] | [L765](thinking-with-ai-next-course-ideas.md#L765) |
| T034 | 인과 추론 | 그 조치가 없어도 결과가 같았을까? [단편 특강 / 9코스+ 대기] | [L766](thinking-with-ai-next-course-ideas.md#L766) |
| T035 | 언어·프레임·의미의 사고법 | 같은 단어로 서로 다른 대상을 고르고 있지 않을까? [정규 코스 / 9코스+ 대기] | [L767](thinking-with-ai-next-course-ideas.md#L767) |
| T036 | 시각·공간·비선형 사고 | 어떤 그림을 그려야 빠진 관계가 보일까? [정규 코스 / 9코스+ 대기] | [L768](thinking-with-ai-next-course-ideas.md#L768) |
| T037 | 정보 과부하 시대의 읽기·연결·종합 사고 | 자료를 덜어 내고 어떤 판단을 남길까? [정규 코스 / 9코스+ 대기] | [L769](thinking-with-ai-next-course-ideas.md#L769) |
| T038 | 규칙·계약·책임의 사고 | 누가 무엇을 허락했고 무엇을 증명해야 할까? [단편 특강 / 9코스+ 대기] | [L770](thinking-with-ai-next-course-ideas.md#L770) |
| T039 | 어림셈과 규모의 사고법 | 정확한 값이 없어도 어느 범위까지 추정할까? [단편 특강 / 9코스+ 대기] | [L771](thinking-with-ai-next-course-ideas.md#L771) |
| T040 | 검색과 추천의 사고법 | 보이지 않은 관점은 어디에서 빠졌을까? [단편 특강 / 9코스+ 대기] | [L772](thinking-with-ai-next-course-ideas.md#L772) |
| T041 | 접근성과 포용의 사고법 | 어떤 조건에서 참여할 길이 막힐까? [단편 특강 / 9코스+ 대기] | [L773](thinking-with-ai-next-course-ideas.md#L773) |
| T042 | 마찰과 숙성의 사고 | 사고력을 지키기 위해 어디에 일부러 불편과 지연을 남길까? [정규 코스 / 9코스+ 대기] | [L774](thinking-with-ai-next-course-ideas.md#L774) |
| T043 | 신뢰와 검증의 경제학 | 제한된 시간에 어떤 AI 답변을 어디까지 검증할까? [단편 특강 / 9코스+ 대기] | [L775](thinking-with-ai-next-course-ideas.md#L775) |
| T044 | 브리콜라주와 결핍의 창조 사고 | 부족한 조건에서 지금 손에 쥔 재료만으로 어떻게 돌파할까? [정규 코스 / 8코스 후보] | [L776](thinking-with-ai-next-course-ideas.md#L776) |
| T045 | 사회학적 상상력과 구조 읽기 | 내 고민 중 개인 습관과 사회·조직 구조의 경계는 어디일까? [정규 코스 / 9코스+ 대기] | [L777](thinking-with-ai-next-course-ideas.md#L777) |
| T046 | 유지보수와 돌봄의 사고 | 새로 만들기보다 이미 있는 것을 어떻게 오래 지키고 고칠까? [단편 특강 / 9코스+ 대기] | [L778](thinking-with-ai-next-course-ideas.md#L778) |
| T047 | 암묵지와 장인의 몸 사고 | 말로 다 적히지 않는 현장 감각을 어떻게 지키고 활용할까? [정규 코스 / 9코스+ 대기] | [L779](thinking-with-ai-next-course-ideas.md#L779) |
| T048 | 다면 진리와 관계적 합의 사고 | 이분법과 다수결 너머 조건부 진실과 관계를 어떻게 살릴까? [단편 특강 / 9코스+ 대기] | [L780](thinking-with-ai-next-course-ideas.md#L780) |
| T049 | 생태적 사고와 순환 설계 | 단일 최적화 대신 다양성·공생·순환으로 내 일을 어떻게 짤까? [단편 특강 / 9코스+ 대기] | [L781](thinking-with-ai-next-course-ideas.md#L781) |
| T050 | 장기 시간과 세대 간 사고 | 10년과 다음 세대까지 남을 선택은 오늘 무엇을 바꿀까? [단편 특강 / 9코스+ 대기] | [L782](thinking-with-ai-next-course-ideas.md#L782) |
| T051 | 다중 AI 오케스트레이션과 지휘 사고 | 여러 AI의 상충하는 답을 어떻게 나누고 조율하고 승인할까? [단편 특강 / 9코스+ 대기] | [L783](thinking-with-ai-next-course-ideas.md#L783) |
| T053 | 합성 현실과 인식 위생 사고 | AI 생성 홍수 속에서 진짜 인간 경험의 흔적을 어떻게 가릴까? [단편 특강 / 9코스+ 대기] | [L785](thinking-with-ai-next-course-ideas.md#L785) |
| T054 | 생활 경제와 보이지 않는 가격 사고 | 무료 서비스·구독·할부 뒤에 숨은 진짜 비용은 얼마일까? [단편 특강 / 9코스+ 대기] | [L786](thinking-with-ai-next-course-ideas.md#L786) |
| T055 | 실패·중단·회복의 사고 | 언제 멈춰야 하고, 이미 망한 뒤 어떻게 수치심을 딛고 복구할까? [단편 특강 / 9코스+ 대기] | [L787](thinking-with-ai-next-course-ideas.md#L787) |
| T056 | 문제제기 교육과 진리 탐색 토론 | 정답 주입을 벗어나 내 현실을 질문하고 함께 진리를 찾으려면? [단편 특강 / 9코스+ 대기] | [L788](thinking-with-ai-next-course-ideas.md#L788) |
| T057 | 한국 민중 생활의 호혜·공동체 사고 | 품앗이·두레·눈치의 생활 지혜를 현대 협업에 어떻게 살릴까? [단편 특강 / 9코스+ 대기] | [L789](thinking-with-ai-next-course-ideas.md#L789) |
| T058 | 놀이·유머·역설의 사고 | 진지한 논리가 막힐 때 놀이와 과장으로 어떻게 틈을 열까? [실전연습실 / 실전 코너] | [L790](thinking-with-ai-next-course-ideas.md#L790) |
| T059 | 공급 과잉 시대의 안목과 큐레이션 사고 | 10초 만에 쏟아진 AI 결과물 중 진짜 좋은 것을 어떻게 알아볼까? [정규 코스 / 9코스+ 대기] | [L791](thinking-with-ai-next-course-ideas.md#L791) |
| T060 | 갈등 전환과 회복적 사고 | 이미 상처 난 관계에서 승패 대신 어떻게 신뢰를 복구하거나 매듭지을까? [단편 특강 / 9코스+ 대기] | [L792](thinking-with-ai-next-course-ideas.md#L792) |

### [거장에게 배우는 글쓰기 원칙 · 역대순(시간순) 확장 로드맵](writing-masters-roadmap.md) · 미착수 9건

| ID | 글감 제목 | 핵심 내용·메모 | 위치 |
| :--- | :--- | :--- | :--- |
| - | 김영하 (1968~) · 일상 관찰을 이야기로 바꾸기 | 익숙한 일상을 낯설게 보며 이야기로 엮는 감각 [3차 후보] | [L47](writing-masters-roadmap.md#L47) |
| - | 김민식 PD (1968~) · 완벽주의 깨고 매일 발행하기 | 첫 글 공포 극복, 매일 짧게 쓰고 발행하는 습관 [3차 후보] | [L48](writing-masters-roadmap.md#L48) |
| - | 이동진 평론가 (1968~) · 한 줄 평과 구조 있는 리뷰 쓰기 | 줄거리 요약 탈피, 장면·주제 분해와 한 줄 평 압축 [2차 후보] | [L49](writing-masters-roadmap.md#L49) |
| - | 신형철 평론가 (1976~) · 막연한 느낌을 정확한 문장으로 | 뭉뚱그린 감정을 정확한 개념과 밀도 높은 문장으로 분석 [2차 후보] | [L51](writing-masters-roadmap.md#L51) |
| - | 안톤 체호프 (1860~1904) · 체호프의 총과 앞뒤 호응 | 1막에 꺼낸 요소는 반드시 회수, 불필요한 설정 정리 [2차 후보] | [L62](writing-masters-roadmap.md#L62) |
| - | 윌리엄 진서 (1922~2015) · 군더더기 빼고 단순하게 쓰기 | 비문학·보고서·에세이의 군더더기 제거, 도입·결말 [3차 후보] | [L66](writing-masters-roadmap.md#L66) |
| - | 나탈리 골드버그 (1948~) · 백지 공포 깨는 10분 자유 글쓰기 | 검열 멈추고 손을 움직여 첫 초안 꺼내기 [3차 후보] | [L68](writing-masters-roadmap.md#L68) |
| - | 무라카미 하루키 (1949~) · 매일 쓰는 리듬과 소재 서랍 | 꾸준한 쓰기 루틴, 체력 관리, 일상 소재 축적 [2차 후보] | [L69](writing-masters-roadmap.md#L69) |
| - | 폴 그레이엄 (1964~) · 말하듯 쓰고 글로 생각 검증하기 | IT·실무자용 명쾌한 에세이, 쓰면서 논리 오류 발견 [3차 후보] | [L70](writing-masters-roadmap.md#L70) |
