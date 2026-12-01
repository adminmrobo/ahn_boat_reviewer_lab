#!/usr/bin/env python3
"""reviewers/reviewers.json → 그림 프롬프트(characters/prompts.json)와 설정표(reviewers/README.md).

그림 파일은 Genspark 등에서 만든 뒤 아래 이름으로 올린다(갤러리가 자동 수집):
  characters/rvNN/rvNN_sheet.png        설정 시트(정면·옆·뒤 + 표정 3개)
  characters/rvNN/rvNN_E13_neutral.png  얼굴 아바타(정사각형, 갤러리·리뷰 카드용)
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
R = json.loads((ROOT / "reviewers" / "reviewers.json").read_text())

STYLE = ("16-bit RPG style pixel art, bold dark outline, 2-3 tone shading, small highlights, "
         "clean pure white background, cozy and friendly mood, chibi proportions (about 3 heads tall)")
NEG = ("school uniform, sailor collar, child, teenager, gender different from the description, "
       "text, letters, numbers, logos, watermark, real brands, real company names, celebrity likeness, "
       "photorealistic, 3D render, blurry, extra fingers, weapons, cigarettes, alcohol, blood, "
       "pink hair in round buns, jet-black long hair, ash-beige hair, white lab coat with black vest and tie, "
       "fruit fly, robot with CRT monitor head, abacus, gold coins, yellow or golden eyes")


def who(r):
    sex = "woman" if r["sex"] == "여" else "man"
    return f"an adult {sex}, age {r['age']}"


def sheet_prompt(r):
    return (f"Character reference sheet for a visitor character named {r['name_en']} who reviews an AI education website. "
            f"{STYLE}. Character ({who(r)}): {r['visual_en']}. Color palette: {r['palette']}. "
            "Layout on one wide image (16:9): full body front view, side view and back view in a row on the left; "
            "on the right three head-and-shoulder expressions: neutral, thoughtful (hand on chin, reading), happy (small smile, thumbs up). "
            "Keep the outfit, hair and props identical in every view. No text anywhere.")


def face_prompt(r):
    return (f"Square 1:1 pixel art avatar of {r['name_en']}, head and shoulders, facing the viewer with a calm neutral expression. "
            f"{STYLE}. Character: {r['visual_en']}. Color palette: {r['palette']}. "
            "Match the attached character sheet exactly. Centered, plenty of margin, no text.")


def expr_prompt(r, kind):
    face = {"happy": "a bright happy smile with eyes curved, one hand giving a small thumbs up near the chin",
            "thinking": "a thoughtful puzzled look, eyebrows slightly raised, one finger touching the chin, looking slightly up"}[kind]
    return (f"Square 1:1 pixel art avatar of {r['name_en']}, head and shoulders, {face}. "
            f"{STYLE}. Character: {r['visual_en']}. Color palette: {r['palette']}. "
            "Same framing, size and outfit as the neutral face avatar; match the attached character sheet and neutral face exactly. No text.")


def main():
    out = []
    for r in R["reviewers"]:
        k = r["key"]
        base = f"characters/{k}/{k}"
        out.append({"id": f"{k}_sheet", "title": f"{r['name']} 설정 시트", "characters": [k],
                    "image": f"{base}_sheet.png", "prompt_en": sheet_prompt(r), "negative_en": NEG})
        out.append({"id": f"{k}_face", "title": f"{r['name']} 얼굴(기본)", "characters": [k],
                    "image": f"{base}_E13_neutral.png", "prompt_en": face_prompt(r), "negative_en": NEG})
        out.append({"id": f"{k}_happy", "title": f"{r['name']} 얼굴(기쁨)", "characters": [k],
                    "image": f"{base}_E01_happy.png", "prompt_en": expr_prompt(r, "happy"), "negative_en": NEG})
        out.append({"id": f"{k}_thinking", "title": f"{r['name']} 얼굴(생각)", "characters": [k],
                    "image": f"{base}_E09_thinking.png", "prompt_en": expr_prompt(r, "thinking"), "negative_en": NEG})
        (ROOT / "characters" / k).mkdir(parents=True, exist_ok=True)
    (ROOT / "characters" / "prompts.json").write_text(json.dumps({"note": "AHNBOAT AI 리뷰어 그림 프롬프트(갤러리 수집용)", "items": out},
                                                                 ensure_ascii=False, indent=2) + "\n")

    md = ["# AI 리뷰어 설정표", "",
          f"> {R['about']}", "",
          f"리뷰 카드에는 항상 **{R['badge']}** 표시를 붙입니다.", "",
          "| 무리 | 키 | 이름 | 나이·지역 | 하는 일 | 리뷰 언어 | 리뷰에서 보는 것 |", "|---|---|---|---|---|---|---|"]
    byk = {r["key"]: r for r in R["reviewers"]}
    order = [byk[k] for g in ("상시", "예비") for k in R["groups"][g]]
    for r in order:
        md.append(f"| {r['group']} | {r['key']} | {r['name']} | {r['age']}세 · {r['region']} | {r['job']} | {r['lang']} | {r['review_lens']} |")
    md += ["", "- **상시 16명**: ahnboat.xyz 핵심 독자층(대학생·취준생·직장인·연구자·외국인). 정기적으로 찾아와 후기를 남김.",
           "- **예비 4명**: 처음 뽑은 일반 시민 리뷰어. 비전공 독자 시험이 필요할 때만 부름(그림은 나중에).",
           "- **외국인 7명**은 모두 ahnboat.xyz 번역 언어권 출신으로 **한국에 사는 사람**(유학생·연구원·직장인·동포). 영어·일본어·베트남어 4명은 NVIDIA 각국 데이터 속성에 한국 체류를 설정으로 더했고, 중국어·우즈베크어·러시아어 3명은 법무부·교육부 통계를 근거로 자체 설정.",
           "- 외국인 리뷰어는 자기 언어판을 읽고 그 언어로 쓴 뒤 한국어 번역을 붙임 — 번역 품질 점검을 겸함."]
    for r in order:
        k = r["key"]
        md += ["", f"## {r['name']} ({r['name_en']}) — `{k}`", "",
               f"- 무리: {r['group']} · 리뷰 언어: {r['lang']} · 출처: {r['source']}" + (f" · 출신: {r['origin']} · 체류: {r['stay']}" if r.get('origin') else ""), f"- 나이·성별: {r['age']}세 · {r['sex']}", f"- 지역: {r['region']}", f"- 하는 일: {r['job']}",
               f"- 학력: {r['education']}", f"- 성격·관심: {r['traits']}", f"- 리뷰에서 보는 것: {r['review_lens']}",
               f"- 말투: {r['voice']}", f"- 그림 색: {r['palette']}", "",
               f"그림 파일: `characters/{k}/{k}_sheet.png`(설정 시트), `{k}_E13_neutral.png`(얼굴 기본), `{k}_E01_happy.png`(기쁨), `{k}_E09_thinking.png`(생각). 프롬프트는 [characters/prompts.json](../characters/prompts.json)."]
    (ROOT / "reviewers" / "README.md").write_text("\n".join(md) + "\n")
    print("ok", len(out))


if __name__ == "__main__":
    main()
