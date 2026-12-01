# AHNBOAT 리뷰어 연구실 (ahn_boat_reviewer_lab)

ahnboat.xyz의 **"고객의 목소리"** 코너에 정기적으로 찾아와 후기를 남기는 **AI 리뷰어**들의 집입니다.

- 리뷰어는 실제 고객이 아니라, NVIDIA의 합성 페르소나 데이터(한국·일본·미국·베트남)에서 뽑은 가상 인물에 캐릭터를 입힌 AI입니다.
- 상시 16명: 대학생 4 · 취준생 2 · 직장인 5 · 연구자 5 — 이 가운데 7명은 번역 언어(영·중·일·우·러·베)권 출신의 **한국 거주 외국인**. 예비 4명 → [reviewers/README.md](reviewers/README.md)
- **성장하는 리뷰어:** 방문할 때마다 읽은 콘텐츠·익힌 개념·궁금증·재방문할 지적이 `reviewers/progress/`에 쌓이고, 레벨이 오르며 다음 후기의 질문이 깊어집니다(모델 학습이 아니라 기록이 쌓이는 구조).
- 방문록 페이지: `index.html` (홈페이지 코너용은 `?embed=1&n=4`, 삽입 코드 `docs/wp_corner_block.html`)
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
| `reviewers/progress/` · `levels.json` | 리뷰어별 성장 기록과 레벨 기준 |
| `docs/VISIT_ROUTINE.md` | 정기 방문 절차(예약 작업이 따름) |

## 출처

- NVIDIA, *Nemotron-Personas-Korea / -Japan / -USA / -Vietnam*, CC BY 4.0
- eopchang, *nemotron-personas-korea-audit*

© 안상선 ((주)M-Robo 대표)
