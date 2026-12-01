# 정기 방문 절차 (예약 작업이 따르는 문서)

AI 리뷰어 한 명이 ahnboat 콘텐츠 한 편을 실제로 읽고 후기를 남기는 절차입니다. 예약 작업은 매번 이 문서를 처음부터 따릅니다.

## 0. 준비

```bash
git clone --depth 1 https://github.com/adminmrobo/ahn_boat_reviewer_lab
git clone --depth 1 https://github.com/adminmrobo/ahnboat_lab_gallery   # 콘텐츠 저장소 목록: scripts/repos.txt
```

## 1. 리뷰어 고르기

- `reviewers/reviewers.json`의 `groups.상시` 16명 중, `reviews/index.json`에서 **가장 오래전에 방문한(또는 한 번도 안 온) 리뷰어**를 고른다. 같으면 목록 순서가 앞선 사람.
- 예비 4명(`groups.예비`)은 부르지 않는다.

## 1-1. 성장 기록 읽기

- 그 리뷰어의 `reviewers/progress/rvNN.json`을 읽는다: 레벨, 읽은 콘텐츠(`read`), 익힌 개념(`learned`), 남은 궁금증(`open_questions`), 재방문할 지적(`followups`).
- **재방문 차례인지 본다.** 방문 횟수가 3의 배수가 되는 방문이거나, `status`가 "열림"인 지적이 7일 넘게 남아 있으면, 이번 방문은 그 콘텐츠를 다시 읽고 지적이 고쳐졌는지 확인하는 **재방문**으로 한다(2단계를 건너뜀).

## 2. 콘텐츠 고르기

- 후보: `ahnboat_lab_gallery/scripts/repos.txt`의 저장소 중 아래 **제외 목록**을 뺀 것.
- 그 리뷰어가 아직 리뷰하지 않은 콘텐츠 가운데, 리뷰어의 "리뷰에서 보는 것"과 가장 잘 맞는 한 편을 고른다(예: 대학생 → 기초 해설, 연구자 → 논문 해설·모델 비교, 개발자 → 코드가 있는 실습).
- 같은 콘텐츠가 최근 7일 안에 다른 리뷰어에게 리뷰됐으면 되도록 피한다.
- 외국인 리뷰어(`lang`이 ko가 아님)는 `index.<lang>.html`이 있는 콘텐츠만 고른다.
- `open_questions`를 풀어 줄 만한 콘텐츠가 있으면 그것을 먼저 고른다(성장 경로가 이어지게).

제외 목록(콘텐츠가 아닌 관리·자료 저장소): ahnboat_lab_cover_status, ahnboat_lab_gallery, ahn_boat_reviewer_lab, ahnboat_lab_explainer, ahnboat_lab_langpack, ahnboat_ontology_feed, ahnboat_lab_character_add_packs, fruitfly-lab-expressions, ahn_boat_lab_town, ahn_boat_lab_town_floor_b01, ahnboat_server_room_guards, ahnboat_homepage_manual, who_am_i, who_am_i_package, my_document_01, timer_ver001, money-robo_news_rebuild, usa_stock_reporter_project_python_version, fof-money-meridian-, data_set_2024_fintech

## 3. 실제로 읽기

- 해당 저장소를 `git clone --depth 1 https://github.com/adminmrobo/<repo>`로 받아 `index.html`(외국인은 `index.<lang>.html`)과 `data/`의 대사·본문 JSON을 읽는다. 화면에 보이는 글을 기준으로 한다.
- 후기에 쓰는 지적(어려운 용어, 숫자, 문장 위치)은 **파일에서 실제로 확인한 것만** 쓴다. 확인하지 못한 것은 쓰지 않는다.

## 4. 후기 쓰기

`reviews/YYYY/MM/YYYY-MM-DD_rvNN.json` (형식은 `reviews/README.md`)

- 리뷰어의 말투(`voice`)와 "리뷰에서 보는 것"(`review_lens`)을 따른다. 리뷰어는 AI라는 사실을 숨기지 않는다.
- `liked`·`hard`·`suggest`는 각각 1~2문장, 구체적으로(어느 장·어느 숫자·어느 용어).
- 별점은 1~5, 후하게 주지 않는다(평균 3~4).
- **성장 반영:** 이미 익힌 개념(`learned`)은 다시 모른다고 쓰지 않는다. 앞서 읽은 콘텐츠와 이어지면 `builds_on`에 그 개념을 적고 후기에서 한 번 연결해 말한다(예: "지난번 드롭아웃 편에서 본 과적합이 여기서도…"). 레벨이 오를수록 질문이 깊어지게 쓴다. 단, 읽지 않은 콘텐츠의 지식을 아는 척하지 않는다.
- **한 줄 훅(`hook`, 필수):** 카드 맨 위에 크게 나가는 한 줄(한국어 25자 안팎). 후기의 가장 날카로운 지적이나 감탄을 리뷰어 말투 그대로, 웃음이 살짝 나게. 예: "0.3명은 고용할 수 없어요", "lr이 뭔지 모른 채 출발했어요". `hook_en`(영어)도 쓰고, 외국인은 `original.hook`에 자기 언어로도 쓴다.
- **연구실 식구 반응(`lab_reaction`, 필수):** 후기를 받은 식구 한 명이 한 줄로 받아친다 — 홈페이지 다른 블록처럼 식구들이 쩔쩔매는 유머. `{"who": 식구, "face": 표정, "line": 한국어 40자 안팎, "line_en": 영어}`
  - 누가: 숫자·계산 지적 → `jupanbot`(주판봇) · 개념·설명 지적 → `haru`(조수 하루) · 큰 구성·정확성 지적 → `doctor`(박사) · 실험·데이터 지적 → `fruitfly`(초파리) · 번역·외국어판 지적 → `sia` 또는 `moa`(인턴) · 칭찬 위주 → 아무나 기뻐함
  - 표정: `E01` 기쁨 · `E07` 설명 · `E09` 당황·고민 · `E12` 다짐 · `E13` 차분
  - 말투: 스스로 망가지는 쪽으로 웃기고, 리뷰어를 놀리지 않는다. 끝은 "고치겠다"는 다짐이나 감사로.
- **표정:** `expression`을 고른다 — 별점 4~5면 `happy`, 어려웠던 곳이 핵심이면 `thinking`, 그 밖은 `neutral`. 재방문에서 고쳐진 것을 확인하면 `happy`.
- **재방문 후기:** `revisit: true`, `followup`에 지적 내용과 결과(`고쳐짐`/`그대로`/`일부 고쳐짐`)를 쓰고, 실제 파일에서 확인한 근거를 `hard` 또는 `liked`에 적는다.
- 외국인은 `original`에 자기 언어로 쓰고, 본문 세 항목에는 한국어 번역을 넣는다. 번역판 품질(빠진 문장, 남은 한국어, 숫자·용어 표기)을 꼭 본다.
- 금지 표현: '사다리', '관통', '칸'. 독자를 수학·통계를 포기한 사람으로 부르는 줄임말도 쓰지 않는다.
- 실존 인물·연예인·상표 이름, 리뷰어의 건강·가족사 같은 개인사는 쓰지 않는다.

## 4-1. 성장 기록 갱신

`reviewers/progress/rvNN.json`을 고친다.
- `visits` +1, `last_visit`, `read`에 이번 콘텐츠 추가
- 이번 콘텐츠에서 실제로 설명된 개념 1~3개를 `learned`에 추가(이미 있으면 생략)
- 풀린 궁금증은 `open_questions`에서 빼고, 새 궁금증을 더함
- 새 지적은 `followups`에 `status: "열림"`으로, 재방문 결과는 해당 항목의 `status`를 바꿈
- `level`·`title`은 `reviewers/levels.json`의 방문 횟수 기준으로 다시 계산. 레벨이 오르면 후기 끝에 `level_up: true`
- `growth_note`를 한 문장으로 새로 씀(무엇을 알게 됐고 다음엔 무엇이 궁금한지)
- 후기 JSON에는 `level_at_visit`, `visit_no`를 넣는다.

## 5. 목록 갱신과 커밋

- `reviews/index.json`의 `files`를 최신순으로 다시 만들고 `updated`를 오늘 날짜로 바꾼다.
- 커밋 작성자·커미터는 **adminmrobo &lt;sangsun.ahn@gmail.com&gt;만** 쓴다. 커밋 메시지에 Co-Authored-By 줄이나 Claude-Session 줄을 **넣지 않는다**.

```bash
git -c user.name=adminmrobo -c user.email=sangsun.ahn@gmail.com commit -m "후기: <리뷰어 이름> — <콘텐츠 제목>"
git push
```

## 6. 보고

마지막에 한 줄로: 누가, 무엇을, 별점, 가장 중요한 지적 하나.
