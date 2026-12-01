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
    {"slot": "rv09", "target": "대학생", "sex": "여자", "age": (19, 24), "rx": r"대학교?에 재학|재학 중인 대학생|대학생", "field": r"인문|사회|예술|경영|교육"},
    {"slot": "rv10", "target": "대학생", "sex": "남자", "age": (19, 26), "rx": r"대학교?에 재학|재학 중인 대학생|대학생", "field": r"공학|자연|정보|컴퓨터"},
    {"slot": "rv11", "target": "취준생", "sex": "남자", "age": (24, 31), "rx": r"취업 준비|취업준비|구직 중|구직중|취준", "edu": r"4년제|대학원"},
    {"slot": "rv12", "target": "연구자", "sex": "여자", "age": (26, 40), "rx": r"대학원|연구실|박사 과정|석사 과정|논문", "occ": r"연구|교수|강사|학생|무직"},
    {"slot": "rv13", "target": "직장인", "sex": "남자", "age": (28, 42), "rx": r"개발|데이터|소프트웨어|프로그램|시스템", "occ": r"개발|프로그래머|데이터|정보|소프트웨어|시스템|웹"},
]


def text_of(row):
    return " ".join(str(row.get(k) or "") for k in ("persona", "professional_persona", "career_goals_and_ambitions", "cultural_background"))


def korea():
    files = sorted(f for f in api.list_repo_files("nvidia/Nemotron-Personas-Korea", repo_type="dataset") if f.endswith(".parquet"))
    df = pl.concat([pl.read_parquet(hf_hub_download("nvidia/Nemotron-Personas-Korea", f, repo_type="dataset")) for f in files[:2]])
    print("korea rows", df.height)
    rng = random.Random(SEED); out = []
    for s in KO_SLOTS:
        c = df.filter((pl.col("age") >= s["age"][0]) & (pl.col("age") <= s["age"][1]) & (pl.col("sex") == s["sex"]))
        rows = [r for r in c.iter_rows(named=True) if re.search(s["rx"], text_of(r))
                and (not s.get("field") or re.search(s["field"], str(r.get("bachelors_field")) + text_of(r)))
                and (not s.get("edu") or re.search(s["edu"], str(r.get("education_level"))))
                and (not s.get("occ") or re.search(s["occ"], str(r.get("occupation"))))]
        print(s["slot"], s["target"], "candidates", len(rows))
        if rows:
            r = rng.choice(rows)
            out.append({"slot": s["slot"], "target": s["target"], "source": "nvidia/Nemotron-Personas-Korea",
                        "persona": {k: v for k, v in r.items() if k not in DROP}})
    return out


def foreign():
    found = sorted(d.id for d in api.list_datasets(author="nvidia", search="Nemotron-Personas"))
    print("datasets:", found)
    schema, out = {}, []
    rng = random.Random(SEED)
    want = [("rv14", "외국인(일본)", r"Japan"), ("rv15", "외국인(미국)", r"^nvidia/Nemotron-Personas(-USA)?$"),
            ("rv16", "외국인(인도)", r"India"), ("rv17", "외국인(기타)", r"Vietnam|China|Uzbek|Russia|Brazil|France|Singapore")]
    used = set()
    for slot, target, rx in want:
        ds = next((d for d in found if re.search(rx, d) and d not in used and "Korea" not in d), None)
        if not ds:
            print("no dataset for", target); continue
        used.add(ds)
        files = sorted(f for f in api.list_repo_files(ds, repo_type="dataset") if f.endswith(".parquet"))
        if not files:
            continue
        df = pl.read_parquet(hf_hub_download(ds, files[0], repo_type="dataset"))
        try:
            lic = (api.dataset_info(ds).card_data or {}).get("license")
        except Exception:
            lic = None
        schema[ds] = {"license": lic, "rows": df.height, "columns": {c: str(t) for c, t in zip(df.columns, df.dtypes)},
                      "first_row": {c: str(df[c][0])[:200] for c in df.columns}}
        agecol = next((c for c in df.columns if c.lower() == "age"), None)
        if agecol is not None and df[agecol].dtype.is_numeric():
            df = df.filter((pl.col(agecol) >= 20) & (pl.col(agecol) <= 35))
        strcols = [c for c, t in zip(df.columns, df.dtypes) if t == pl.String]
        rows = []
        for r in df.head(60000).iter_rows(named=True):
            t = " ".join(str(r[c] or "") for c in strcols)
            if re.search(r"student|graduate|university|research|engineer|data|software|学生|大学|研究|エンジニア|データ", t, re.I):
                rows.append(r)
        print(ds, "candidates", len(rows))
        if rows:
            out.append({"slot": slot, "target": target, "source": ds, "license": lic,
                        "persona": {k: v for k, v in rng.choice(rows).items() if k not in DROP}})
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
