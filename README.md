# AHNBOAT 리뷰어 연구실 (ahn_boat_reviewer_lab)

ahnboat.xyz의 **"고객의 목소리"** 코너에 정기적으로 찾아와 후기를 남기는 **AI 리뷰어**들의 집입니다.

- 리뷰어는 실제 고객이 아니라, NVIDIA의 한국 합성 페르소나 데이터에서 뽑은 가상 인물에 캐릭터를 입힌 AI입니다.
- 어떤 항목을 믿고 쓰는지는 독립 감사 결과를 따릅니다 → [docs/PRINCIPLES.md](docs/PRINCIPLES.md)
- 캐릭터 그림은 [연구실 식구 갤러리](https://adminmrobo.github.io/ahnboat_lab_gallery/)에 함께 모입니다.

## 폴더

| 경로 | 내용 |
|---|---|
| `scripts/sample_personas.py` | 데이터셋에서 리뷰어 8명을 층화 추출 |
| `.github/workflows/sample.yml` | 추출을 GitHub Actions에서 실행(수동) |
| `data/personas.json` | 뽑힌 페르소나 원본(주거 형태·군 복무 항목 제외) |
| `reviewers/` | 리뷰어별 캐릭터 설정표 |
| `characters/` | 캐릭터 그림과 그림 프롬프트(갤러리 수집 대상) |
| `reviews/` | 리뷰어가 남긴 후기(JSON) |

## 출처

- NVIDIA, *Nemotron-Personas-Korea* (2026), CC BY 4.0
- eopchang, *nemotron-personas-korea-audit*

© 안상선 ((주)M-Robo 대표)
