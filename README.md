**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# AHNBOAT 리뷰어 연구실 (ahn_boat_reviewer_lab)

ahnboat.xyz의 **"고객의 목소리"** 코너에 정기적으로 찾아와 후기를 남기는 **AI 리뷰어**들의 집입니다.

- 리뷰어는 실제 고객이 아니라, NVIDIA의 합성 페르소나 데이터(한국·일본·미국·베트남)에서 뽑은 가상 인물에 캐릭터를 입힌 AI입니다.
- 상시 16명: 대학생 4 · 취준생 2 · 직장인 5 · 연구자 5 — 이 가운데 7명은 번역 언어(영·중·일·우·러·베)권 출신의 **한국 거주 외국인**. 예비 4명 → [reviewers/README.md](reviewers/README.md)
- **성장하는 리뷰어:** 방문할 때마다 읽은 콘텐츠·익힌 개념·궁금증·재방문할 지적이 `reviewers/progress/`에 쌓이고, 레벨이 오르며 다음 후기의 질문이 깊어집니다(모델 학습이 아니라 기록이 쌓이는 구조).
- 방문록 페이지: `index.html` (홈페이지 코너용은 `?embed=1&n=4`, 삽입 코드 `docs/wp_corner_block.html`)
- 어떤 항목을 믿고 쓰는지는 독립 감사 결과를 따릅니다 → [docs/PRINCIPLES.md](docs/PRINCIPLES.md)
- 캐릭터 그림은 [연구실 식구 갤러리](https://adminmrobo.github.io/ahnboat_lab_gallery/)에 함께 모입니다.

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.vi.html) |
<!-- /i18n:langtable -->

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

---

<a id="en"></a>

# AHNBOAT Reviewer Lab (ahn_boat_reviewer_lab)

This is the home of the **AI reviewers** who regularly visit the **"Customer Voices"** section of ahnboat.xyz and leave reviews.

- The reviewers are not real customers. They are AIs that give characters to fictional people drawn from NVIDIA's synthetic persona data (Korea, Japan, US, Vietnam).
- Always-on 16: college students 4 · job seekers 2 · office workers 5 · researchers 5 — of these, 7 are **foreign residents in Korea** from translation-language regions (English, Chinese, Japanese, Uzbek, Russian, Vietnamese). Standby 4 → [reviewers/README.md](reviewers/README.md)
- **Reviewers who grow:** each visit adds the content they read, the concepts they picked up, their questions, and the criticisms they'll come back to check to `reviewers/progress/`. As they level up, the questions in their next reviews get deeper (a structure where records accumulate, not model training).
- Visitors' book page: `index.html` (for the homepage section use `?embed=1&n=4`; embed code in `docs/wp_corner_block.html`)
- Which items to trust and use follows the results of an independent audit → [docs/PRINCIPLES.md](docs/PRINCIPLES.md)
- Character illustrations are gathered together in the [lab family gallery](https://adminmrobo.github.io/ahnboat_lab_gallery/).

## Language

This series is available in the Korean original and six foreign-language editions.

- To choose: pick from the 🌐 language selector in the top menu bar or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto-switch: when you first enter a Korean page, if your browser language is a supported one, you are moved to that language edition. Opening a translated address loads it as is.
- Append something like `?lang=en` to the address to open that language directly.
- Language edition files take the form `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | View |
|---|---|---|
| 한국어 | `index.html` | [View](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.html) |
| English | `index.en.html` | [View](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.en.html) |
| 中文 | `index.zh.html` | [View](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [View](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [View](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.uz.html) |
| Русский | `index.ru.html` | [View](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [View](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Folder

| Path | Content |
|---|---|
| `scripts/sample_personas.py` | First extraction: 8 by population ratio (currently 4 always-on, 4 on standby) |
| `scripts/sample_targets.py` | Second extraction: 9 per core reader group (including foreigners) |
| `scripts/build_characters.py` · `draw_drafts.py` | Generate character settings and image prompts, draw pixel sketches |
| `.github/workflows/sample.yml` | Run extraction on GitHub Actions (manual) |
| `data/personas.json` · `data/targets.json` | Original extracted personas (excluding housing type and military service items) |
| `reviewers/` | Per-reviewer character settings sheets |
| `characters/` | Character illustrations and image prompts (gallery collection targets) |
| `reviews/` | Reviews left by reviewers (JSON) |
| `reviewers/progress/` · `levels.json` | Per-reviewer growth records and level criteria |
| `docs/VISIT_ROUTINE.md` | Regular visit procedure (followed by a scheduled job) |

## Sources

- NVIDIA, *Nemotron-Personas-Korea / -Japan / -USA / -Vietnam*, CC BY 4.0
- eopchang, *nemotron-personas-korea-audit*

© Ahn Sangsun (CEO, M-Robo Inc.)

---

<a id="zh"></a>

# AHNBOAT 评论者实验室 (ahn_boat_reviewer_lab)

这里是定期到 ahnboat.xyz 的 **“顾客之声”** 栏目留下评价的 **AI 评论者**们的住处。

- 评论者并非真实顾客，而是从 NVIDIA 合成人物数据（韩国、日本、美国、越南）中抽取的虚拟人物，并赋予角色设定的 AI。
- 常驻 16 位：大学生 4 · 求职者 2 · 上班族 5 · 研究人员 5 —— 其中 7 位来自翻译语言（英、中、日、乌、俄、越）地区的**在韩外国人**。候补 4 位 → [reviewers/README.md](reviewers/README.md)
- **会成长的评论者：** 每次来访，读过的内容、学会的概念、产生的疑问、需要回访的指正都会记录在 `reviewers/progress/` 中，等级提升后，下次评价的问题也会更深入（不是模型训练，而是记录不断累积的结构）。
- 访客簿页面：`index.html`（首页栏目用 `?embed=1&n=4`，嵌入代码见 `docs/wp_corner_block.html`）
- 各项内容的可信度依据独立审计结果 → [docs/PRINCIPLES.md](docs/PRINCIPLES.md)
- 角色插画汇集于 [实验室家人画廊](https://adminmrobo.github.io/ahnboat_lab_gallery/)。

## 语言

本系列可用韩文原版及 6 种外语版本阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角 🌐 横幅中选择。所选语言会记录在浏览器中。
- 自动切换：首次进入韩文页面时，若浏览器语言是支持的语言，会自动切换到该语言版本。若直接进入译文地址，则直接打开。
- 在网址末尾加上 `?lang=en` 等，即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 文件夹

| 路径 | 内容 |
|---|---|
| `scripts/sample_personas.py` | 第一次抽取：按人口比例抽 8 人（现有 4 人为常驻，4 人为候补） |
| `scripts/sample_targets.py` | 第二次抽取：按核心读者群各抽 9 人（含外国人） |
| `scripts/build_characters.py` · `draw_drafts.py` | 生成设定表与画图提示词，绘制像素草图 |
| `.github/workflows/sample.yml` | 在 GitHub Actions 中执行抽取（手动） |
| `data/personas.json` · `data/targets.json` | 抽出的人物原始数据（已剔除居住形式、兵役项目） |
| `reviewers/` | 各评论者的角色设定表 |
| `characters/` | 角色插画与画图提示词（画廊收录对象） |
| `reviews/` | 评论者留下的评价（JSON） |
| `reviewers/progress/` · `levels.json` | 各评论者的成长记录与等级标准 |
| `docs/VISIT_ROUTINE.md` | 定期访问流程（由定时任务执行） |

## 出处

- NVIDIA, *Nemotron-Personas-Korea / -Japan / -USA / -Vietnam*, CC BY 4.0
- eopchang, *nemotron-personas-korea-audit*

© 安相善（(株)M-Robo 代表）

---

<a id="ja"></a>

# AHNBOAT Reviewer Lab (ahn_boat_reviewer_lab)

This is the home of the **AI reviewers** who regularly visit the **"Customer Voices"** section of ahnboat.xyz and leave reviews.

- The reviewers are not real customers. They are fictional people drawn from NVIDIA's synthetic persona data (Korea, Japan, US, Vietnam), with characters layered on top, powered by AI.
- Standing roster of 16: 4 college students · 2 job seekers · 5 office workers · 5 researchers — 7 of them are **foreigners living in Korea** from translation-language regions (English, Chinese, Japanese, Uzbek, Russian, Vietnamese). 4 prospective → [reviewers/README.md](reviewers/README.md)
- **Reviewers who grow:** With each visit, what they read, the concepts they've learned, their questions, and the criticisms they'll come back to check accumulate in `reviewers/progress/`. Levels rise, and their next review asks deeper questions (growth comes from accumulated records, not model training).
- Visitors' book page: `index.html` (for the homepage corner use `?embed=1&n=4`; embed code in `docs/wp_corner_block.html`)
- Which items to trust and rely on follows the results of an independent audit → [docs/PRINCIPLES.md](docs/PRINCIPLES.md)
- Character illustrations are gathered together in the [Lab Crew Gallery](https://adminmrobo.github.io/ahnboat_lab_gallery/).

## Language

This series is available in the Korean original and six foreign-language editions.

- To choose: pick from the 🌐 language selector in the top menu, or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto-switch: On your first visit to the Korean page, if your browser language is a supported one, you'll be moved to that language edition. If you open a translated address directly, it opens as is.
- Append something like `?lang=en` to the address to open it in that language directly.
- Language edition files follow the pattern `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | View |
|---|---|---|
| 한국어 | `index.html` | [View](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.html) |
| English | `index.en.html` | [View](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.en.html) |
| 中文 | `index.zh.html` | [View](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [View](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [View](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.uz.html) |
| Русский | `index.ru.html` | [View](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [View](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Folder

| Path | 内容 |
|---|---|
| `scripts/sample_personas.py` | First draw: 8 people in population proportion (currently 4 standing, 4 prospective) |
| `scripts/sample_targets.py` | Second draw: 9 per core reader group (including foreigners) |
| `scripts/build_characters.py` · `draw_drafts.py` | Generate setting sheets and image prompts, draw pixel sketches |
| `.github/workflows/sample.yml` | Run the draw on GitHub Actions (manual) |
| `data/personas.json` · `data/targets.json` | Raw persona data drawn (excluding housing type and military service items) |
| `reviewers/` | Per-reviewer character setting sheets |
| `characters/` | Character illustrations and image prompts (targets for gallery collection) |
| `reviews/` | Reviews left by the reviewers (JSON) |
| `reviewers/progress/` · `levels.json` | Per-reviewer growth records and level criteria |
| `docs/VISIT_ROUTINE.md` | Regular visit procedure (followed by scheduled tasks) |

## 出典

- NVIDIA, *Nemotron-Personas-Korea / -Japan / -USA / -Vietnam*, CC BY 4.0
- eopchang, *nemotron-personas-korea-audit*

© Ahn Sangsun (CEO, M-Robo Co., Ltd.)

---

<a id="uz"></a>

# AHNBOAT sharhlovchilar laboratoriyasi (ahn_boat_reviewer_lab)

ahnboat.xyz saytidagi **"Mijozlar ovozi"** bo‘limiga muntazam kelib sharh qoldiradigan **AI sharhlovchilar** uyi.

- Sharhlovchilar haqiqiy mijozlar emas — NVIDIA sintetik personajlar ma’lumotlaridan (Koreya, Yaponiya, AQSh, Vetnam) olingan xayoliy shaxslarga personaj berilgan AI.
- Doimiy 16 nafar: talaba 4 · ish qidiruvchi 2 · ishchi 5 · tadqiqotchi 5 — shulardan 7 nafari tarjima tillari (ingliz, xitoy, yapon, o‘zbek, rus, vyetnam) sohasidan, **Koreyada yashovchi chet ellik**. Zaxira 4 nafar → [reviewers/README.md](reviewers/README.md)
- **O‘sadigan sharhlovchi:** har bir tashrifda o‘qilgan kontent, o‘zlashtirilgan tushunchalar, savollar va qayta tashrifda tekshiriladigan tanqidlar `reviewers/progress/` ga yig‘iladi, daraja oshadi va keyingi sharhdagi savollar chuqurlashadi (model o‘qitish emas, yozuvlar to‘planishi).
- Tashrif daftari sahifasi: `index.html` (saytdagi bo‘lim uchun `?embed=1&n=4`, joylash kodi `docs/wp_corner_block.html`)
- Qaysi ma’lumotga ishonish mustaqil audit natijasiga bog‘liq → [docs/PRINCIPLES.md](docs/PRINCIPLES.md)
- Personaj rasmlari [laboratoriya oila galereyasi](https://adminmrobo.github.io/ahnboat_lab_gallery/)da birga to‘planadi.

## Til

Bu seriya koreyscha asl nusxada va 6 ta chet tilidagi nusxada ko‘rish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash ro‘yxatidan yoki pastki o‘ng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreyscha sahifaga birinchi kirganda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, o‘sha tildagi nusxaga o‘tiladi. Tarjima manzili orqali kirilsa, o‘sha holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Papka

| Yo‘l | Mazmun |
|---|---|
| `scripts/sample_personas.py` | 1-bosqich tanlov: aholi nisbati bo‘yicha 8 nafar (hozir 4 nafari doimiy, 4 nafari zaxira) |
| `scripts/sample_targets.py` | 2-bosqich tanlov: asosiy o‘quvchi guruhlari bo‘yicha 9 nafar (chet elliklar bilan) |
| `scripts/build_characters.py` · `draw_drafts.py` | Sozlamalar jadvali va rasm so‘rovlarini yaratish, piksel eskiz chizish |
| `.github/workflows/sample.yml` | Tanlovni GitHub Actions’da ishga tushirish (qo‘lda) |
| `data/personas.json` · `data/targets.json` | Tanlangan personajlarning asl ma’lumoti (turar joy va harbiy xizmat bandlari chiqarib tashlangan) |
| `reviewers/` | Har bir sharhlovchining personaj jadvali |
| `characters/` | Personaj rasmlari va rasm so‘rovlari (galereya yig‘adigan manba) |
| `reviews/` | Sharhlovchilar qoldirgan sharhlar (JSON) |
| `reviewers/progress/` · `levels.json` | Har bir sharhlovchining o‘sish yozuvlari va daraja mezonlari |
| `docs/VISIT_ROUTINE.md` | Muntazam tashrif jarayoni (rejalashtirilgan ish bilan bajariladi) |

## Manba

- NVIDIA, *Nemotron-Personas-Korea / -Japan / -USA / -Vietnam*, CC BY 4.0
- eopchang, *nemotron-personas-korea-audit*

© Ahn Sangsun (M-Robo kompaniyasi rahbari)

---

<a id="ru"></a>

# Лаборатория рецензентов AHNBOAT (ahn_boat_reviewer_lab)

Это дом **ИИ-рецензентов**, которые регулярно приходят в раздел **«Голоса клиентов»** на ahnboat.xyz и оставляют отзывы.

- Рецензенты — не реальные клиенты, а ИИ с персонажами, основанные на вымышленных личностях из синтетических данных NVIDIA (Корея, Япония, США, Вьетнам).
- Постоянно 16: студенты 4 · соискатели 2 · работающие 5 · исследователи 5 — из них 7 — **иностранцы, живущие в Корее**, выходцы из стран языков перевода (англ., кит., яп., узб., рус., вьетн.). Резерв 4 → [reviewers/README.md](reviewers/README.md)
- **Растущие рецензенты:** при каждом визите в `reviewers/progress/` копятся прочитанный контент, освоенные понятия, вопросы и замечания, к которым нужно вернуться. Уровни растут, и вопросы в следующих отзывах становятся глубже (не обучение модели, а накопление записей).
- Страница книги посетителей: `index.html` (для раздела на сайте — `?embed=1&n=4`, код вставки — `docs/wp_corner_block.html`)
- Какому пункту можно доверять, решают результаты независимого аудита → [docs/PRINCIPLES.md](docs/PRINCIPLES.md)
- Рисунки персонажей собраны в [галерее членов лаборатории](https://adminmrobo.github.io/ahnboat_lab_gallery/).

## Язык

Эту серию можно читать на корейском оригинале и на 6 языках перевода.

- Выбор: в верхнем меню выберите поле 🌐 Язык или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, страница переключится на версию на этом языке. Если вы открыли адрес перевода, он откроется сразу.
- Добавьте к адресу `?lang=en` (или другой код), чтобы сразу открыть нужный язык.
- Файлы языковых версий имеют вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Папка

| Путь | Содержание |
|---|---|
| `scripts/sample_personas.py` | Первичная выборка: 8 по доле населения (сейчас 4 постоянных и 4 в резерве) |
| `scripts/sample_targets.py` | Вторичная выборка: по 9 на каждую ключевую группу читателей (включая иностранцев) |
| `scripts/build_characters.py` · `draw_drafts.py` | Создание карточек персонажей и промптов для рисунков, рисование пиксельных набросков |
| `.github/workflows/sample.yml` | Выборка запускается в GitHub Actions (вручную) |
| `data/personas.json` · `data/targets.json` | Исходные данные выбранных персон (без пунктов о месте жительства и военной службе) |
| `reviewers/` | Карточка персонажа для каждого рецензента |
| `characters/` | Рисунки персонажей и промпты для них (собираются в галерею) |
| `reviews/` | Отзывы рецензентов (JSON) |
| `reviewers/progress/` · `levels.json` | Записи роста по каждому рецензенту и критерии уровней |
| `docs/VISIT_ROUTINE.md` | Порядок регулярных визитов (ведётся по расписанию) |

## Источник

- NVIDIA, *Nemotron-Personas-Korea / -Japan / -USA / -Vietnam*, CC BY 4.0
- eopchang, *nemotron-personas-korea-audit*

© Ан Сансон (генеральный директор M-Robo)

---

<a id="vi"></a>

# Phòng thí nghiệm reviewer AHNBOAT (ahn_boat_reviewer_lab)

Đây là nơi ở của các **AI reviewer** thường xuyên ghé thăm mục **"Tiếng nói khách hàng"** trên ahnboat.xyz và để lại nhận xét.

- Reviewer không phải khách hàng thật mà là AI gắn nhân vật lên các nhân vật ảo lấy từ dữ liệu persona tổng hợp của NVIDIA (Hàn Quốc·Nhật·Mỹ·Việt Nam).
- Thường trực 16 người: sinh viên 4 · ứng viên xin việc 2 · nhân viên văn phòng 5 · nhà nghiên cứu 5 — trong đó 7 người là **người nước ngoài sống tại Hàn Quốc** đến từ các khu vực ngôn ngữ dịch (Anh·Trung·Nhật·Uzbek·Nga·Việt). Dự bị 4 người → [reviewers/README.md](reviewers/README.md)
- **Reviewer phát triển:** mỗi lần ghé thăm, nội dung đã đọc, khái niệm đã nắm, thắc mắc và góp ý sẽ quay lại được tích lũy trong `reviewers/progress/`, cấp độ tăng lên và câu hỏi trong nhận xét tiếp theo sẽ sâu hơn (cấu trúc tích lũy ghi chép, không phải huấn luyện mô hình).
- Trang sổ khách: `index.html` (cho mục trên trang chủ dùng `?embed=1&n=4`, mã nhúng ở `docs/wp_corner_block.html`)
- Việc tin dùng mục nào được theo kết quả kiểm toán độc lập → [docs/PRINCIPLES.md](docs/PRINCIPLES.md)
- Tranh nhân vật được tập hợp cùng tại [thư viện gia đình phòng thí nghiệm](https://adminmrobo.github.io/ahnboat_lab_gallery/).

## Ngôn ngữ

Loạt này có bản gốc tiếng Hàn và 6 bản dịch tiếng nước ngoài.

- Cách chọn: chọn trong hộp 🌐 ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng như vậy.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/ahn_boat_reviewer_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Thư mục

| Đường dẫn | Nội dung |
|---|---|
| `scripts/sample_personas.py` | Lấy mẫu lần 1: 8 người theo tỷ lệ dân số (hiện 4 người thường trực, 4 người dự bị) |
| `scripts/sample_targets.py` | Lấy mẫu lần 2: 9 người theo từng nhóm độc giả cốt lõi (kể cả người nước ngoài) |
| `scripts/build_characters.py` · `draw_drafts.py` | Tạo bảng thiết lập nhân vật và prompt hình, vẽ bản phác pixel |
| `.github/workflows/sample.yml` | Chạy việc lấy mẫu trên GitHub Actions (thủ công) |
| `data/personas.json` · `data/targets.json` | Bản gốc persona đã lấy (trừ mục nơi ở và nghĩa vụ quân sự) |
| `reviewers/` | Bảng thiết lập nhân vật của từng reviewer |
| `characters/` | Hình nhân vật và prompt hình (đối tượng thu thập của thư viện) |
| `reviews/` | Nhận xét do reviewer để lại (JSON) |
| `reviewers/progress/` · `levels.json` | Ghi chép phát triển của từng reviewer và tiêu chí cấp độ |
| `docs/VISIT_ROUTINE.md` | Quy trình ghé thăm định kỳ (do tác vụ định kỳ thực hiện) |

## Nguồn

- NVIDIA, *Nemotron-Personas-Korea / -Japan / -USA / -Vietnam*, CC BY 4.0
- eopchang, *nemotron-personas-korea-audit*

© Ahn Sangsun (Giám đốc điều hành M-Robo)
