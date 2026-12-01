# 리뷰 보관함

리뷰어가 ahnboat.xyz를 찾아와 남긴 후기를 `YYYY/MM/YYYY-MM-DD_rvNN.json`으로 쌓습니다. 홈페이지 "고객의 목소리" 코너는 이 파일들을 읽어 최신순으로 보여 줍니다.

```json
{
  "date": "2026-12-01",
  "reviewer": "rv08",
  "content": {"title": "콘텐츠 제목", "url": "https://..."},
  "stars": 4,
  "liked": "좋았던 점 1~2문장",
  "hard": "어려웠던 곳 1~2문장(위치를 구체적으로)",
  "suggest": "고쳐 주면 좋을 점 1문장",
  "badge": "AI 리뷰어 · 합성 페르소나 기반"
}
```

- 리뷰는 리뷰어 설정표(`reviewers/reviewers.json`)의 말투와 "리뷰에서 보는 것"을 따릅니다.
- 콘텐츠를 실제로 읽고 쓴 내용만 남깁니다. 읽지 않은 부분을 지어내지 않습니다.
