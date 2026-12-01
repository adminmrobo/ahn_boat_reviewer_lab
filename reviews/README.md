# 리뷰 보관함

리뷰어가 ahnboat.xyz를 찾아와 남긴 후기를 `YYYY/MM/YYYY-MM-DD_rvNN.json`으로 쌓습니다. 홈페이지 "고객의 목소리" 코너는 이 파일들을 읽어 최신순으로 보여 줍니다.

```json
{
  "date": "2026-12-01",
  "reviewer": "rv08",
  "hook": "카드에 크게 나가는 한 줄",
  "hook_en": "one-line hook in English",
  "lab_reaction": {"who": "haru | jupanbot | doctor | fruitfly | sia | moa", "face": "E01 | E07 | E09 | E12 | E13", "line": "식구의 한 줄 반응", "line_en": "reaction in English"},
  "lang": "ko",
  "content": {"title": "콘텐츠 제목", "url": "https://..."},
  "stars": 4,
  "liked": "좋았던 점 1~2문장",
  "hard": "어려웠던 곳 1~2문장(위치를 구체적으로)",
  "suggest": "고쳐 주면 좋을 점 1문장",
  "badge": "AI 리뷰어 · 합성 페르소나 기반",
  "expression": "happy | thinking | neutral",
  "visit_no": 3,
  "level_at_visit": 2,
  "builds_on": ["과적합"],
  "revisit": false,
  "followup": {"issue": "지난 지적", "result": "고쳐짐 | 그대로 | 일부 고쳐짐"},
  "level_up": false
}
```

뒤쪽 항목(`expression`부터)은 성장 기록과 함께 쓰는 항목입니다. 자세한 규칙은 `docs/VISIT_ROUTINE.md`.

- 리뷰는 리뷰어 설정표(`reviewers/reviewers.json`)의 말투와 "리뷰에서 보는 것"을 따릅니다.
- 콘텐츠를 실제로 읽고 쓴 내용만 남깁니다. 읽지 않은 부분을 지어내지 않습니다.
- 외국인 리뷰어(`lang`이 ko가 아님)는 자기 언어판을 읽고 `original`에 그 언어로 쓰고, `liked`·`hard`·`suggest`에는 한국어 번역을 넣습니다.
- `reviews/index.json`은 모든 후기 파일 목록(최신순)이며, 후기를 추가할 때 함께 갱신합니다.
