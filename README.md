# AHNBOAT 리뷰어 연구실 (ahn_boat_reviewer_lab)

ahnboat.xyz의 **"고객의 목소리"** 코너에 정기적으로 찾아와 후기를 남기는 **AI 리뷰어**들의 집입니다.

- 리뷰어는 실제 고객이 아니라, NVIDIA의 합성 페르소나 데이터(한국·일본·미국·베트남)에서 뽑은 가상 인물에 캐릭터를 입힌 AI입니다.
- 상시 13명: 대학생 3 · 취준생 2 · 직장인 4 · 연구자 4(외국인 4명 포함), 예비 4명 → [reviewers/README.md](reviewers/README.md)
- 어떤 항목을 믿고 쓰는지는 독립 감사 결과를 따릅니다 → [docs/PRINCIPLES.md](docs/PRINCIPLES.md)
- 캐릭터 그림은 [연구실 식구 갤러리](https://adminmrobo.github.io/ahnboat_lab_gallery/)에 함께 모입니다.

## 폴더

| 경로 | 내용 |
|---|---|
| `scripts/sample_personas.py` | 1차 추출: 인구 비율대로 8명(현재 4명은 상시, 4명은 예비) |
| `scripts/sample_targets.py` | 2차 추출: 핵심 독자층별 9명(외국인 포함) |
| `scripts/build_characters.py` · `draw_drafts.py` | 설정표·그림 프롬프트 생성, 픽셀 시안 그리기 |
| `.github/workflows/sample.yml` | 추출을 GitHub Actions에서 실행(수동) |
| `data/personas.json` · `data/targets.json` | 뽑힌 페르소나 원본(주거 형태·군 복무 항목 제외) |
| `reviewers/` | 리뷰어별 캐릭터 설정표 |
| `characters/` | 캐릭터 그림과 그림 프롬프트(갤러리 수집 대상) |
| `reviews/` | 리뷰어가 남긴 후기(JSON) |

## 출처

- NVIDIA, *Nemotron-Personas-Korea / -Japan / -USA / -Vietnam*, CC BY 4.0
- eopchang, *nemotron-personas-korea-audit*

© 안상선 ((주)M-Robo 대표)
