#!/usr/bin/env python3
"""Nemotron-Personas-Korea에서 AHNBOAT 리뷰어 후보를 뽑는다.

원칙(docs/PRINCIPLES.md):
  - 감사 저장소(eopchang/nemotron-personas-korea-audit)가 실제 통계와 잘 맞는다고 확인한
    항목(나이·성별·시도·시군구·혼인·가족 구성·학력·전공)으로만 자리를 나눈다.
  - 주거 형태(housing_type)는 개인 속성과 따로 놀므로 쓰지 않는다.
  - 군 복무 상태(military_status)는 직업에서 기계적으로 정해지므로 쓰지 않는다.
  - 직업의 '무직'은 주부·학생·은퇴자가 섞인 묶음이라 단독 설정으로 쓰지 않는다.

사용: python scripts/sample_personas.py  (HF에서 샤드 1개를 받아 data/personas.json 생성)
"""
import json, random, sys
from pathlib import Path

import polars as pl
from huggingface_hub import HfApi, hf_hub_download

REPO_ID = "nvidia/Nemotron-Personas-Korea"
SEED = 20261201
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "personas.json"
SCHEMA_OUT = ROOT / "data" / "schema.json"

DROP = {"housing_type", "military_status", "country"}

# 리뷰어 자리 8개 — 연령·성별·지역을 고르게
SLOTS = [
    {"slot": "rv01", "age": (19, 24), "sex": "여자", "province": ["서울"]},
    {"slot": "rv02", "age": (25, 34), "sex": "남자", "province": ["경기"]},
    {"slot": "rv03", "age": (25, 34), "sex": "여자", "province": ["부산", "울산", "경상남"]},
    {"slot": "rv04", "age": (35, 44), "sex": "남자", "province": ["대전", "세종", "충청"]},
    {"slot": "rv05", "age": (35, 44), "sex": "여자", "province": ["인천", "경기"]},
    {"slot": "rv06", "age": (45, 54), "sex": "남자", "province": ["광주", "전라", "전북"]},
    {"slot": "rv07", "age": (55, 64), "sex": "여자", "province": ["대구", "경상북", "경북"]},
    {"slot": "rv08", "age": (65, 74), "sex": "남자", "province": ["강원", "제주"]},
]


def main() -> None:
    api = HfApi()
    files = sorted(f for f in api.list_repo_files(REPO_ID, repo_type="dataset") if f.endswith(".parquet"))
    print("parquet files:", len(files), files[:3])
    path = hf_hub_download(REPO_ID, files[0], repo_type="dataset")
    df = pl.read_parquet(path)
    print("rows in shard:", df.height)
    SCHEMA_OUT.parent.mkdir(parents=True, exist_ok=True)
    sample_vals = {c: str(df[c][0])[:300] for c in df.columns}
    SCHEMA_OUT.write_text(json.dumps({"source": REPO_ID, "shard": files[0], "rows": df.height,
                                      "columns": {c: str(t) for c, t in zip(df.columns, df.dtypes)},
                                      "first_row": sample_vals}, ensure_ascii=False, indent=2))
    sex_vals = df["sex"].unique().to_list()
    print("sex values:", sex_vals)
    print("province values:", df["province"].unique().to_list()[:30])

    rng = random.Random(SEED)
    picked, used = [], set()
    for s in SLOTS:
        sex = next((v for v in sex_vals if s["sex"][0] in str(v)), s["sex"])
        cand = df.filter(
            (pl.col("age") >= s["age"][0]) & (pl.col("age") <= s["age"][1]) & (pl.col("sex") == sex)
            & pl.any_horizontal([pl.col("province").str.contains(p) for p in s["province"]])
            & ~pl.col("occupation").str.contains("무직")
        )
        if cand.height == 0:
            print("no candidate for", s["slot"]); continue
        idx = list(range(cand.height)); rng.shuffle(idx)
        for i in idx:
            row = cand.row(i, named=True)
            key = row.get("uuid") or json.dumps(row, ensure_ascii=False)[:200]
            if key in used:
                continue
            used.add(key)
            keep = {k: v for k, v in row.items() if k not in DROP}
            picked.append({"slot": s["slot"], "criteria": {"age": list(s["age"]), "sex": s["sex"], "province": s["province"]},
                           "persona": keep})
            break
    OUT.write_text(json.dumps({"source": REPO_ID, "license": "CC BY 4.0 (NVIDIA, see dataset card)",
                               "shard": files[0], "seed": SEED, "dropped_fields": sorted(DROP),
                               "reviewers": picked}, ensure_ascii=False, indent=2, default=str))
    print("picked", len(picked))


if __name__ == "__main__":
    sys.exit(main())
