#!/usr/bin/env python3
"""핵심 타깃(대학생·취준생·직장인·연구자·외국인) 리뷰어를 뽑는다.

- 한국인 타깃: Nemotron-Personas-Korea. '무직'에 학생·구직자가 섞여 있으므로(감사 결과)
  직업 칸 대신 자유서술(persona·professional_persona·career_goals) 속 표현으로 신분을 가린다.
- 외국인 타깃: NVIDIA가 공개한 다른 나라 Nemotron-Personas 데이터셋(있는 것만).
결과: data/targets.json, data/foreign_schema.json
"""
import json, random, re
from pathlib import Path

import polars as pl
from huggingface_hub import HfApi, hf_hub_download

ROOT = Path(__file__).resolve().parent.parent
SEED = 20261201
api = HfApi()
DROP = {"housing_type", "military_status"}

KO_SLOTS = [
    # 대학생: 직업 '무직' + 4년제 + 학교생활 표현(감사: '무직'에 학생이 섞여 있음)
    {"slot": "rv09", "target": "대학생", "sex": "여자", "age": (19, 23), "rx": r"\d학년|재학|휴학|복학|졸업을 앞둔|졸업반|대학생|학부생", "neg": r"취업 준비|취준|구직|시험을 준비|수험", "edu": r"4년제|전문대", "field": r"인문|사회|예술|경영|교육|언론"},
    {"slot": "rv10", "target": "대학생", "sex": "남자", "age": (19, 25), "rx": r"\d학년|재학|휴학|복학|졸업을 앞둔|졸업반|대학생|학부생", "neg": r"취업 준비|취준|구직|시험을 준비|수험", "edu": r"4년제|전문대", "field": r"공학|자연|정보|컴퓨터|수학|통계"},
    # 취준생: 대졸 + '취업 준비'
    {"slot": "rv11", "target": "취준생", "sex": "남자", "age": (24, 31), "rx": r"취업 준비|취업준비생|구직 중", "edu": r"4년제|대학원", "occ": r"^무직$"},
    # 연구자(대학원생): 대학원 재학
    {"slot": "rv12", "target": "연구자", "sex": "여자", "age": (27, 45), "rx": r"데이터|인공지능|AI|모델|분석|알고리즘|논문", "occ": r"연구원|교수|강사", "field": r"정보|자연|공학|수학|통계"},
    # 직장인(개발자)
    {"slot": "rv13", "target": "직장인(개발자)", "sex": "남자", "age": (28, 42), "rx": r".", "occ": r"프로그래머|개발자|데이터|소프트웨어|시스템|웹"},
]


def text_of(row):
    return " ".join(str(row.get(k) or "") for k in ("persona", "professional_persona", "career_goals_and_ambitions", "cultural_background"))


def korea():
    files = sorted(f for f in api.list_repo_files("nvidia/Nemotron-Personas-Korea", repo_type="dataset") if f.endswith(".parquet"))
    df = pl.concat([pl.read_parquet(hf_hub_download("nvidia/Nemotron-Personas-Korea", f, repo_type="dataset")) for f in files[:2]])
    print("korea rows", df.height)
    y = df.filter(pl.col("age") <= 22)
    print("age<=22 occupations", y["occupation"].value_counts(sort=True).head(12).to_dicts())
    print("age<=22 edu", y["education_level"].value_counts(sort=True).to_dicts())
    print("age<=22 text 재학", sum(1 for r in y.iter_rows(named=True) if re.search(r"재학|\d학년|휴학", text_of(r))))
    rng = random.Random(SEED); out = []
    for s in KO_SLOTS:
        c = df.filter((pl.col("age") >= s["age"][0]) & (pl.col("age") <= s["age"][1]) & (pl.col("sex") == s["sex"]))
        rows = [r for r in c.iter_rows(named=True) if re.search(s["rx"], text_of(r))
                and (not s.get("neg") or not re.search(s["neg"], text_of(r)))
                and (not s.get("field") or re.search(s["field"], str(r.get("bachelors_field")) + text_of(r)))
                and (not s.get("edu") or re.search(s["edu"], str(r.get("education_level"))))
                and (not s.get("occ") or re.search(s["occ"], str(r.get("occupation"))))]
        print(s["slot"], s["target"], "candidates", len(rows))
        if rows:
            r = rng.choice(rows)
            out.append({"slot": s["slot"], "target": s["target"], "source": "nvidia/Nemotron-Personas-Korea",
                        "persona": {k: v for k, v in r.items() if k not in DROP}})
    return out


FOREIGN = [
    # 외국인은 ahnboat.xyz 번역 언어(영·중·일·우즈베크·러·베트남) 국가로 한정.
    # NVIDIA 공개분에 중국·우즈베키스탄·러시아판은 없어 영어권(미국)·일본·베트남만 뽑는다.
    # slot, target, dataset, 직업·학력 정규식, 나이
    ("rv14", "외국인(일본·연구직)", "nvidia/Nemotron-Personas-Japan", r"学生|大学院|研究", (21, 30)),
    ("rv15", "외국인(미국·데이터 연구·개발)", "nvidia/Nemotron-Personas-USA", r"computer_and_information_research_scientist|data_scientist|operations_research_analyst|computer_systems_analyst|software_developer", (25, 38)),
    ("rv16", "외국인(베트남·IT 직장인)", "nvidia/Nemotron-Personas-Vietnam", r"^Kỹ sư phần mềm$|^Lập trình viên$", (23, 32)),
    ("rv17", "외국인(베트남·대학생)", "nvidia/Nemotron-Personas-Vietnam", r"^Sinh viên đại học$", (19, 24)),
]


def foreign():
    schema, out = {}, []
    rng = random.Random(SEED)
    for slot, target, ds, rx, (a0, a1) in FOREIGN:
        try:
            files = sorted(f for f in api.list_repo_files(ds, repo_type="dataset") if f.endswith(".parquet"))
        except Exception as e:
            print("skip", ds, e); continue
        df = pl.read_parquet(hf_hub_download(ds, files[0], repo_type="dataset"))
        try:
            lic = (api.dataset_info(ds).card_data or {}).get("license")
        except Exception:
            lic = None
        info = {"license": lic, "rows": df.height, "columns": {c: str(t) for c, t in zip(df.columns, df.dtypes)}}
        for c in ("occupation", "education_level"):
            if c in df.columns:
                info[c + "_top"] = df[c].value_counts(sort=True).head(40).to_dicts()
        schema[ds] = info
        if "age" in df.columns and df["age"].dtype.is_numeric():
            df = df.filter((pl.col("age") >= a0) & (pl.col("age") <= a1))
        cols = [c for c in (("industry",) if "Singapore" in ds else ("occupation", "education_level")) if c in df.columns]
        if False:  # (싱가포르 제외)
            df = df.filter(pl.col("occupation") == "Professional")
            print("sg industries", df["industry"].value_counts(sort=True).head(15).to_dicts())
        m = df.filter(pl.any_horizontal([pl.col(c).cast(pl.String).str.contains("(?i)" + rx) for c in cols]))
        print(ds, "candidates", m.height, m["occupation"].value_counts(sort=True).head(8).to_dicts() if "occupation" in m.columns else "")
        if m.height:
            r = m.row(rng.randrange(m.height), named=True)
            out.append({"slot": slot, "target": target, "source": ds, "license": lic,
                        "persona": {k: v for k, v in r.items() if k not in DROP}})
    return out, schema


def main():
    ko = korea()
    fo, schema = foreign()
    (ROOT / "data" / "foreign_schema.json").write_text(json.dumps(schema, ensure_ascii=False, indent=2, default=str))
    (ROOT / "data" / "targets.json").write_text(json.dumps({"seed": SEED, "note": "핵심 타깃 리뷰어 추출(대학생·취준생·직장인·연구자·외국인)",
                                                            "reviewers": ko + fo}, ensure_ascii=False, indent=2, default=str))
    print("picked", len(ko) + len(fo))


if __name__ == "__main__":
    main()
