#!/usr/bin/env python3
"""리뷰어 8명의 픽셀 시안(색·옷·소품 확인용)을 그린다. 최종 그림은 Genspark로 만든다.
출력: drafts/rvNN_draft.png(정면 시안+색 견본), drafts/lineup_draft.png(8명 한 줄)"""
import json, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "drafts"
OUT.mkdir(parents=True, exist_ok=True)
R = json.loads((ROOT / "reviewers" / "reviewers.json").read_text())["reviewers"]
W, H, S = 26, 38, 10
OUTLINE = (34, 30, 40, 255)

def hx(h):
    h = h.lstrip("#"); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4)) + (255,)

def dark(c, f=0.72):
    return tuple(int(v * f) for v in c[:3]) + (255,)

SKIN = {"light": hx("f6d2b8"), "mid": hx("e9b996"), "tan": hx("c98d66")}
C = {
 "rv01": dict(skin="light", hair=hx("8a4b2a"), style="shoulder_clip", glasses=None, top=hx("7fd6b4"), inner=hx("9aa0a8"), bottom=hx("6b6f4a"), shoe=hx("f4f4f4"), prop="phone_box"),
 "rv02": dict(skin="light", hair=hx("4a3222"), style="wavy", glasses="round", top=hx("e0b13a"), inner=hx("2f4f86"), bottom=hx("3b3b4a"), shoe=hx("6a4a2a"), prop="notes"),
 "rv03": dict(skin="light", hair=hx("4a2e20"), style="ponytail", glasses="safety_up", top=hx("9cc8ec"), inner=hx("ffffff"), bottom=hx("4d6a8a"), shoe=hx("ff8a2a"), prop="pendant"),
 "rv04": dict(skin="mid", hair=hx("2b2b2b"), style="buzz", glasses=None, top=hx("4a4e56"), inner=hx("4a4e56"), bottom=hx("3a3e46"), shoe=hx("2a2a2a"), prop="wheel", extra="muffs"),
 "rv05": dict(skin="light", hair=hx("3a2a24"), style="bob", glasses="oval", top=hx("f4f2ea"), inner=hx("7d8a3c"), bottom=hx("5a5a4a"), shoe=hx("a8743c"), prop="loupe"),
 "rv06": dict(skin="mid", hair=hx("5a5a5a"), style="short_gray", glasses=None, top=hx("283a6a"), inner=hx("283a6a"), bottom=hx("2a2f44"), shoe=hx("2a2a2a"), prop="none", extra="helmet"),
 "rv07": dict(skin="light", hair=hx("b8b4b4"), style="perm", glasses="reading", top=hx("8a2438"), inner=hx("f2e8d2"), bottom=hx("4a4a58"), shoe=hx("5a3a2a"), prop="ledger"),
 "rv08": dict(skin="tan", hair=hx("f2f2f2"), style="hat", glasses=None, top=hx("b0a070"), inner=hx("c8463c"), bottom=hx("6a6046"), shoe=hx("4a3a2a"), prop="crate"),
 "rv09": dict(skin="light", hair=hx("4a3024"), style="beret", glasses=None, top=hx("c8a8e0"), inner=hx("f4ecd8"), bottom=hx("3a3a4a"), shoe=hx("6a4a3a"), prop="sketchbook"),
 "rv10": dict(skin="light", hair=hx("2e2420"), style="twoblock", glasses=None, top=hx("2a3a6a"), inner=hx("f4f4f4"), bottom=hx("4a5a6a"), shoe=hx("f4f4f4"), prop="cube"),
 "rv11": dict(skin="light", hair=hx("1e1e22"), style="neat", glasses=None, top=hx("c8ccd2"), inner=hx("1e1e22"), bottom=hx("2e2e36"), shoe=hx("1e1e22"), prop="tablet", extra="lanyard"),
 "rv12": dict(skin="light", hair=hx("1e1e22"), style="bob", glasses=None, top=hx("d8a838"), inner=hx("f4f4f4"), bottom=hx("3a3a44"), shoe=hx("4a3a2a"), prop="roll"),
 "rv13": dict(skin="mid", hair=hx("26221e"), style="buzz", glasses=None, top=hx("2a9a94"), inner=hx("2a9a94"), bottom=hx("8a8060"), shoe=hx("2a2a2a"), prop="tumbler", extra="lanyard"),
 "rv14": dict(skin="light", hair=hx("2a2420"), style="bob", glasses=None, top=hx("d8c49a"), inner=hx("a8d0f0"), bottom=hx("3a3a44"), shoe=hx("4a3a2a"), prop="report"),
 "rv15": dict(skin="tan", hair=hx("2a1e18"), style="ponytail", glasses=None, top=hx("f08870"), inner=hx("26305a"), bottom=hx("26305a"), shoe=hx("e0b040"), prop="laptop"),
 "rv16": dict(skin="mid", hair=hx("16161a"), style="neat", glasses="round", top=hx("98e0c8"), inner=hx("98e0c8"), bottom=hx("3a4a3a"), shoe=hx("f4f4f4"), prop="laptop"),
 "rv18": dict(skin="light", hair=hx("16161a"), style="bob", glasses="round", top=hx("f2e8d2"), inner=hx("a8cce8"), bottom=hx("4a4a58"), shoe=hx("8a3a2a"), prop="report"),
 "rv19": dict(skin="mid", hair=hx("3a2a20"), style="wavy", glasses=None, top=hx("26305a"), inner=hx("9a9aa4"), bottom=hx("4a5a7a"), shoe=hx("f4f4f4"), prop="phone_box"),
 "rv20": dict(skin="light", hair=hx("a07a54"), style="neat", glasses=None, top=hx("2e5a3a"), inner=hx("f4f4f4"), bottom=hx("b8a880"), shoe=hx("3a3a3a"), prop="laptop", extra="lanyard"),
 "rv17": dict(skin="mid", hair=hx("16161a"), style="braid", glasses=None, top=hx("fafafa"), inner=hx("f8e8a0"), bottom=hx("8aa88a"), shoe=hx("f4f4f4"), prop="notebook", extra="stetho"),
}

def sprite(k):
    c = C[k]; img = Image.new("RGBA", (W, H), (0, 0, 0, 0)); p = img.load()
    def rect(x0, y0, x1, y1, col, shade=True):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                if 0 <= x < W and 0 <= y < H:
                    p[x, y] = dark(col) if shade and x >= x1 - 1 and x1 - x0 > 3 else col
    def px(x, y, col):
        if 0 <= x < W and 0 <= y < H: p[x, y] = col
    sk = SKIN[c["skin"]]
    # legs, shoes
    rect(8, 27, 11, 33, c["bottom"]); rect(14, 27, 17, 33, c["bottom"])
    rect(7, 34, 11, 35, c["shoe"], False); rect(14, 34, 18, 35, c["shoe"], False)
    # body (jacket over inner)
    rect(7, 16, 18, 27, c["top"]); rect(11, 16, 14, 22, c["inner"], False)
    rect(5, 17, 6, 24, c["top"]); rect(19, 17, 20, 24, dark(c["top"]))
    rect(5, 25, 6, 26, sk, False); rect(19, 25, 20, 26, sk, False)
    # head
    rect(7, 4, 18, 15, sk); rect(11, 15, 14, 16, sk, False)
    # hair styles
    h = c["hair"]; st = c["style"]
    if st in ("shoulder_clip", "bob", "wavy", "ponytail", "perm", "short_gray", "buzz", "beret", "twoblock", "neat", "braid"):
        top = 3 if st != "buzz" else 4
        rect(7, top, 18, 6, h, False)
        if st != "buzz": rect(6, 4, 7, 10, h, False); rect(18, 4, 19, 10, h, False)
    if st == "shoulder_clip":
        rect(5, 6, 7, 17, h, False); rect(18, 6, 20, 17, h, False); px(16, 4, hx("ffd34a")); px(17, 4, hx("ffd34a"))
    if st == "bob":
        rect(5, 5, 7, 13, h, False); rect(18, 5, 20, 13, h, False)
    if st == "wavy":
        for x in range(6, 20, 2): px(x, 2, h)
    if st == "ponytail":
        rect(19, 7, 21, 15, h, False)
    if st == "perm":
        for x in range(6, 20): px(x, 2 if x % 2 else 3, h)
        rect(5, 4, 6, 11, h, False); rect(19, 4, 20, 11, h, False)
    if st == "beret":
        rect(5, 5, 7, 14, h, False); rect(18, 5, 20, 14, h, False); rect(6, 1, 17, 3, hx("8a3a5a"), False); px(12, 0, hx("8a3a5a"))
    if st == "twoblock":
        rect(7, 2, 18, 5, h, False); px(17, 6, h); px(16, 6, h)
    if st == "braid":
        rect(5, 5, 6, 14, h, False); rect(19, 5, 20, 22, h, False)
        for y in range(15, 23, 2): px(21, y, h)
    if st == "hat":
        rect(5, 3, 20, 5, hx("8c8a5a"), False); rect(8, 1, 17, 3, hx("a09c6a"), False); rect(7, 6, 18, 6, h, False)
    # face
    eye = hx("2a2430")
    px(10, 10, eye); px(10, 11, eye); px(15, 10, eye); px(15, 11, eye)
    px(9, 12, hx("f2a0a0")); px(16, 12, hx("f2a0a0")); px(12, 13, dark(sk, .6)); px(13, 13, dark(sk, .6))
    g = c["glasses"]
    if g in ("round", "oval", "reading"):
        gc = hx("1a1a1a") if g == "round" else hx("c8a040") if g == "oval" else hx("6a4a8a")
        for (x0) in (8, 13):
            rect(x0, 9, x0 + 3, 9, gc, False); rect(x0, 12, x0 + 3, 12, gc, False); px(x0, 10, gc); px(x0, 11, gc); px(x0 + 3, 10, gc); px(x0 + 3, 11, gc)
        px(12, 10, gc)
        if g == "reading":
            for y in range(13, 18): px(8, y, hx("d8c070")); px(17, y, hx("d8c070"))
    if g == "safety_up":
        rect(8, 4, 17, 5, hx("bfe6ff"), False); rect(8, 4, 17, 4, hx("ff8a2a"), False)
    if c.get("extra") == "muffs":
        rect(6, 16, 8, 18, hx("e04a3a"), False); rect(17, 16, 19, 18, hx("e04a3a"), False); rect(9, 17, 16, 17, hx("3a3a3a"), False)
    if c.get("extra") == "helmet":
        rect(6, 0, 19, 4, hx("3a3a3a"), False); rect(8, 1, 17, 2, hx("1f6a8a"), False)
    if k == "rv06":  # mustache, reflective stripes
        rect(11, 12, 14, 12, h, False); rect(7, 23, 18, 23, hx("dfe6ee"), False)
    if k == "rv02":  # pen behind ear
        rect(19, 7, 19, 10, hx("e04040"), False)
    if k == "rv03":  # name patch
        rect(15, 18, 17, 19, hx("ffffff"), False)
    if k == "rv04":  # oil smudge
        px(9, 24, hx("1a1a1a")); px(10, 25, hx("1a1a1a"))
    if k == "rv08":  # vest over shirt pattern
        for y in range(17, 23):
            for x in range(11, 15):
                if (x + y) % 2: p[x, y] = hx("f2f2f2")
    # props (left hand side x 0..6, y 20..30)
    pr = c["prop"]
    if pr == "phone_box":
        rect(1, 21, 4, 27, hx("1a1a1a"), False); rect(2, 22, 3, 25, hx("6ac8ff"), False); rect(20, 20, 24, 24, hx("c89a5a"), False)
    if pr == "notes":
        for i, col in enumerate(("ffe14a", "ff8ac0", "7ad0ff")):
            rect(1 + i, 20 + i * 2, 4 + i, 22 + i * 2, hx(col), False)
    if pr == "pendant":
        rect(1, 21, 5, 28, hx("f0c030"), False); rect(2, 22, 4, 24, hx("2a3a4a"), False); px(2, 26, hx("e04040")); px(4, 26, hx("40c040"))
    if pr == "wheel":
        for y in range(20, 27):
            for x in range(0, 7):
                if (x - 3) ** 2 + (y - 23) ** 2 <= 9: p[x, y] = hx("8a8a8a") if (x - 3) ** 2 + (y - 23) ** 2 > 1 else hx("3a3a3a")
    if pr == "loupe":
        for y in range(19, 25):
            for x in range(0, 6):
                d = (x - 2.5) ** 2 + (y - 21.5) ** 2
                if d <= 7: p[x, y] = hx("c8a040") if d > 3.5 else hx("cfeeff")
        rect(4, 25, 5, 28, hx("6a4a2a"), False); rect(20, 18, 24, 26, hx("c89a5a"), False); rect(21, 19, 23, 25, hx("ffffff"), False)
    if pr == "ledger":
        rect(0, 21, 5, 28, hx("2a5a8a"), False); rect(1, 22, 4, 27, hx("f4f0e4"), False); rect(20, 22, 24, 28, hx("4a4a4a"), False); rect(21, 23, 23, 24, hx("a8e0a0"), False)
    if pr == "crate":
        rect(19, 8, 25, 16, hx("b8864a"), False)
        for x in (20, 22, 24): px(x, 9, hx("ff9a2a")); px(x, 10, hx("ff9a2a"))
        rect(19, 13, 25, 13, hx("8a5a2a"), False)
    if c.get("extra") == "lanyard":
        for y in range(16, 21): px(11, y, hx("e04a3a")); px(14, y, hx("e04a3a"))
        rect(11, 21, 14, 23, hx("ffffff"), False)
    if c.get("extra") == "stetho":
        for y in range(16, 22): px(10, y, hx("5a5a6a")); px(15, y, hx("5a5a6a"))
        rect(12, 22, 13, 23, hx("a0a0b0"), False)
    if pr == "sketchbook":
        rect(0, 20, 5, 27, hx("f4ecd8"), False); rect(0, 20, 5, 20, hx("8a3a5a"), False); rect(19, 20, 24, 28, hx("d8c8a0"), False); px(21, 18, hx("ffb030")); px(21, 19, hx("ffb030"))
    if pr == "cube":
        rect(0, 21, 4, 25, hx("40c0c0"), False); rect(1, 20, 5, 20, hx("80e0e0"), False); rect(19, 20, 25, 24, hx("6a6a74"), False)
    if pr == "tablet":
        rect(0, 20, 5, 27, hx("1e1e22"), False); rect(1, 21, 4, 26, hx("9ad0f0"), False); px(2, 23, hx("ffffff")); px(3, 24, hx("ffffff"))
    if pr == "roll":
        rect(0, 19, 3, 29, hx("c8e0f8"), False); px(1, 22, hx("2a5aa0")); px(2, 25, hx("2a5aa0"))
    if pr == "tumbler":
        rect(1, 21, 4, 27, hx("e8e8ec"), False); rect(1, 21, 4, 22, hx("2a9a94"), False)
    if pr == "report":
        rect(0, 20, 5, 28, hx("ffffff"), False); rect(1, 24, 1, 27, hx("e05a3a"), False); rect(3, 22, 3, 27, hx("3a7ad0"), False)
    if pr == "laptop":
        rect(0, 21, 6, 26, hx("8a8a94"), False); rect(1, 22, 5, 25, hx("1e2a3a"), False); px(2, 24, hx("60e090")); px(3, 23, hx("60e090")); px(4, 23, hx("60e090"))
    if pr == "notebook":
        rect(0, 21, 5, 28, hx("8aa88a"), False); rect(1, 22, 4, 27, hx("fafafa"), False)
    # outline
    out = img.copy(); q = out.load()
    for y in range(H):
        for x in range(W):
            if p[x, y][3] == 0 and any(0 <= x + dx < W and 0 <= y + dy < H and p[x + dx, y + dy][3] for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                q[x, y] = OUTLINE
    return out

def font(sz):
    for f in ("/usr/share/fonts/truetype/noto/NotoSansCJK-Regular.ttc", "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
              "/usr/share/fonts/truetype/nanum/NanumGothic.ttf"):
        if Path(f).exists(): return ImageFont.truetype(f, sz)
    return ImageFont.load_default()

def main():
    big, small = font(30), font(20)
    sprites = {r["key"]: sprite(r["key"]) for r in R}
    for r in R:
        k = r["key"]; sp = sprites[k].resize((W * S, H * S), Image.NEAREST)
        canvas = Image.new("RGB", (W * S + 520, H * S + 80), "white"); d = ImageDraw.Draw(canvas)
        canvas.paste(sp, (30, 40), sp)
        x0 = W * S + 70
        d.text((x0, 40), f"{r['name']}  ({k})", fill=(30, 30, 40), font=big)
        d.text((x0, 86), f"{r['age']}세 · {r['region']}", fill=(80, 80, 90), font=small)
        y = 120
        for line in [r["job"][i:i + 18] for i in range(0, len(r["job"]), 18)]:
            d.text((x0, y), line, fill=(80, 80, 90), font=small); y += 28
        y += 10; d.text((x0, y), "색 견본", fill=(30, 30, 40), font=small); y += 32
        cs = C[k]
        for name in ("hair", "top", "inner", "bottom", "shoe"):
            d.rectangle([x0, y, x0 + 40, y + 28], fill=cs[name][:3], outline=(34, 30, 40)); d.text((x0 + 52, y), name, fill=(80, 80, 90), font=small); y += 36
        d.text((x0, H * S + 30), "시안(색·옷·소품 확인용) — 최종 그림은 Genspark", fill=(150, 150, 160), font=font(16))
        canvas.save(OUT / f"{k}_draft.png")
    GR = json.loads((ROOT / "reviewers" / "reviewers.json").read_text())["groups"]
    core = [next(r for r in R if r["key"] == k) for k in GR["상시"]]
    L = Image.new("RGB", (len(core) * (W * 6 + 30) + 30, H * 6 + 120), "white"); d = ImageDraw.Draw(L)
    for i, r in enumerate(core):
        sp = sprites[r["key"]].resize((W * 6, H * 6), Image.NEAREST); x = 30 + i * (W * 6 + 30)
        L.paste(sp, (x, 20), sp); d.text((x + 6, H * 6 + 30), r["name"], fill=(30, 30, 40), font=small); d.text((x + 6, H * 6 + 60), r["group"], fill=(120, 120, 130), font=font(16))
    L.save(OUT / "lineup_draft.png")
    print("drafts ->", OUT)

if __name__ == "__main__":
    main()
