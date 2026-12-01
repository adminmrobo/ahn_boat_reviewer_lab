#!/usr/bin/env python3
"""그림에 맞춰 리뷰어 5명을 다시 뽑는다(2026-12-01, A안).

Genspark 그림의 성별·나이가 설정과 달랐던 rv02·rv03·rv11·rv12·rv17은 그림을 다시 그리는 대신,
그림의 성별·나이대에 맞는 사람을 같은 데이터에서 다시 뽑는다. 원칙(감사로 검증된 항목만 사용)은 그대로.
결과: data/rematch.json
"""
import json, random, re
from pathlib import Path

import polars as pl
from huggingface_hub import HfApi, hf_hub_download

ROOT = Path(__file__).resolve().parent.parent
SEED = 20261202
api = HfApi()
DROP = {"housing_type", "military_status"}

KO = [
    # rv02 그림: 은발 여성, 베이지 블레이저·스카프 → 50대 후반 여성 직장인(사무·관리·상담 계열)
    {"slot": "rv02", "target": "직장인", "sex": "여자", "age": (55, 62), "occ": r"사무|관리|회계|상담|영업|기획|경리|비서|행정", "neg_occ": r"무직"},
    # rv03 그림: 땋은 머리 젊은 여성 → 대학생(재학은 설정)
    {"slot": "rv03", "target": "대학생(재학은 설정)", "sex": "여자", "age": (19, 22), "occ": r"^무직$", "edu": r"4년제"},
    # rv11 그림: 젊은 여성, 조끼·긴 치마 → 대졸 여성 취준생
    {"slot": "rv11", "target": "취준생", "sex": "여자", "age": (24, 29), "occ": r"^무직$", "edu": r"4년제|대학원", "rx": r"취업 준비|취업준비|구직 중"},
    # rv12 그림: 트랙 재킷 소년 → 19~21세 남성 대학생(재학은 설정)
    # (19~21세·4년제 조건은 0명 → 19~23세·4년제/전문대로 넓힘)
    {"slot": "rv12", "target": "대학생(재학은 설정)", "sex": "남자", "age": (19, 23), "occ": r"^무직$", "edu": r"4년제|전문대|2~3년제"},
]


def text_of(r):
    return " ".join(str(r.get(k) or "") for k in ("persona", "professional_persona", "career_goals_and_ambitions"))


def main():
    rng = random.Random(SEED)
    out = []
    files = sorted(f for f in api.list_repo_files("nvidia/Nemotron-Personas-Korea", repo_type="dataset") if f.endswith(".parquet"))
    df = pl.concat([pl.read_parquet(hf_hub_download("nvidia/Nemotron-Personas-Korea", f, repo_type="dataset")) for f in files[:2]])
    for s in KO:
        c = df.filter((pl.col("age") >= s["age"][0]) & (pl.col("age") <= s["age"][1]) & (pl.col("sex") == s["sex"]))
        rows = [r for r in c.iter_rows(named=True)
                if re.search(s["occ"], str(r.get("occupation")))
                and (not s.get("neg_occ") or not re.search(s["neg_occ"], str(r.get("occupation"))))
                and (not s.get("edu") or re.search(s["edu"], str(r.get("education_level"))))
                and (not s.get("rx") or re.search(s["rx"], text_of(r)))]
        print(s["slot"], "candidates", len(rows))
        if rows:
            r = rng.choice(rows)
            out.append({"slot": s["slot"], "target": s["target"], "source": "nvidia/Nemotron-Personas-Korea",
                        "persona": {k: v for k, v in r.items() if k not in DROP}})
    # rv17 그림: 붉은 머리 젊은 여성 → 베트남 출신 여성 대학생(19~21), 한국 유학은 설정
    ds = "nvidia/Nemotron-Personas-Vietnam"
    vf = sorted(f for f in api.list_repo_files(ds, repo_type="dataset") if f.endswith(".parquet"))
    v = pl.read_parquet(hf_hub_download(ds, vf[0], repo_type="dataset"))
    sexes = v["sex"].unique().to_list()
    female = next((x for x in sexes if re.search(r"(?i)nữ|female|^f", str(x))), None)
    print("vi sexes", sexes)
    m = v.filter((pl.col("age") >= 19) & (pl.col("age") <= 21) & (pl.col("occupation") == "Sinh viên đại học"))
    if female is not None:
        m = m.filter(pl.col("sex") == female)
    print("rv17 candidates", m.height)
    if m.height:
        r = m.row(rng.randrange(m.height), named=True)
        out.append({"slot": "rv17", "target": "대학생(외국인)", "source": ds, "persona": {k: v for k, v in r.items() if k not in DROP}})
    (ROOT / "data" / "rematch.json").write_text(json.dumps({"seed": SEED, "note": "그림에 맞춘 재추출(A안)", "reviewers": out},
                                                           ensure_ascii=False, indent=2, default=str))
    print("picked", len(out))


if __name__ == "__main__":
    main()
