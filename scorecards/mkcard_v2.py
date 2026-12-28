"""Fit Check card v2 (Petty Reviews with OG).

Adds a Price-to-Flex row, a Petty deduction line and a rank badge.
Run from the repo root: python3 scorecards/mkcard_v2.py
"""
import html, os, subprocess

TIERS = [  # (minimum score, label, badge colour, text colour)
    (8.5, "CERTIFIED DRIP 💧", "#FFD23F", "#1a1036"),
    (7.0, "CLEAN ✅", "#3DDC84", "#0b2414"),
    (5.0, "MID 😐", "#9aa0a6", "#111"),
    (0.0, "STRAIGHT TO JAIL 🚔", "#FF4D4D", "#fff"),
]

def tier(score):
    for floor, label, bg, fg in TIERS:
        if score >= floor:
            return label, bg, fg

CSS = """
@font-face{font-family:IB;src:url(file:///usr/share/fonts/opentype/inter/Inter-BlackItalic.otf)}
@font-face{font-family:IBo;src:url(file:///usr/share/fonts/opentype/inter/Inter-Bold.otf)}
body{margin:0;width:1080px;height:1350px;background:%BG%;font-family:IBo;color:#fff;display:flex;align-items:center;justify-content:center}
.card{width:900px;background:rgba(0,0,0,.8);border:6px solid #FFD23F;border-radius:28px;padding:40px 52px 36px;box-shadow:0 20px 60px rgba(0,0,0,.5);position:relative}
.brand{color:#FFD23F;font-size:28px;letter-spacing:3px;text-align:center}
.title{font-family:IB;font-size:80px;text-align:center;margin:4px 0 2px}
.tag{text-align:center;font-size:36px;color:#ddd;margin-bottom:22px}
.row{display:flex;justify-content:space-between;align-items:center;font-size:42px;padding:11px 0;border-bottom:2px solid rgba(255,255,255,.12)}
.row.flex{border-bottom:none;margin-top:6px;background:rgba(255,210,63,.1);border-radius:14px;padding:12px 16px}
.stars{color:#FFD23F;letter-spacing:6px;font-size:46px}.stars span{color:rgba(255,255,255,.22)}
.ded{margin-top:18px;font-size:32px;color:#FF8A8A;text-align:center}
.ded b{font-family:IB;color:#FF4D4D;display:block;font-size:30px;letter-spacing:2px}
.overall{display:flex;align-items:baseline;justify-content:center;gap:16px;margin-top:14px}
.ol{font-size:36px;color:#ddd}.score{font-family:IB;font-size:136px;color:#FFD23F;line-height:1}.out{font-family:IB;font-size:56px;color:#FFD23F}
.badge{display:block;width:max-content;margin:10px auto 0;font-family:IB;font-size:46px;padding:10px 30px;border-radius:999px;transform:rotate(-3deg)}
.roast{text-align:center;font-size:38px;font-style:italic;margin-top:18px}
.foot{text-align:center;font-size:26px;color:#bbb;margin-top:22px}
"""

def stars(n):
    return '<div class="stars">' + "★" * n + ("<span>" + "★" * (5 - n) + "</span>" if n < 5 else "") + "</div>"

def card(name, tag, rows, flex, base, deduction, roast, transparent=False, outdir="scorecards/out"):
    """rows: [(label, stars 1-5)]; flex: Price-to-Flex stars; base: score before deduction;
    deduction: (amount, reason) or None."""
    final = round(base - (deduction[0] if deduction else 0), 1)
    label, bg, fg = tier(final)
    r = "".join(f'<div class="row"><div>{l}</div>{stars(v)}</div>' for l, v in rows)
    r += f'<div class="row flex"><div>💸 Price-to-Flex</div>{stars(flex)}</div>'
    ded = (f'<div class="ded"><b>PETTY DEDUCTION −{deduction[0]}</b>{html.escape(deduction[1])}</div>'
           if deduction else "")
    shown = f"{final:g}"
    page = f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS.replace('%BG%', 'transparent' if transparent else 'linear-gradient(160deg,#1a1036 0%,#5b1f6e 55%,#c23a6b 100%)')}</style></head><body><div class="card">
<div class="brand">PETTY REVIEWS WITH OG</div><div class="title">FIT CHECK</div><div class="tag">{tag}</div>
{r}{ded}
<div class="overall"><div class="ol">FINAL</div><div class="score">{shown}</div><div class="out">/10</div></div>
<div class="badge" style="background:{bg};color:{fg}">{label}</div>
<div class="roast">"{html.escape(roast)}"</div>
<div class="foot">@pettyreviews-og · @OGpettyreviews</div></div></body></html>"""
    os.makedirs(outdir, exist_ok=True)
    hp = os.path.abspath(f"{outdir}/{name}.html")
    open(hp, "w").write(page)
    subprocess.run(["node", "scorecards/shot.js", hp, f"{outdir}/{name}.png"] + (["--transparent"] if transparent else []), check=True)
    os.remove(hp)
    return final

if __name__ == "__main__":
    # Example: @gemothy's fit 2 (instagram.com/reel/Dgu9qKGhbDb)
    card("v2-example-gemothy", "Fit 2 · @gemothy",
         [("👕 Top", 4), ("👖 Bottoms", 4), ("👟 Shoes", 2), ("💎 Extras", 3)],
         flex=2, base=7.5, deduction=(0.1, "$805 on the ears, $31 on the feet"),
         roast="The shoes walked in from a different fit.")


MULTI_CSS = """
.mrow{display:flex;justify-content:space-between;align-items:center;font-size:40px;padding:14px 0;border-bottom:2px solid rgba(255,255,255,.12)}
.og{color:#bbb;font-size:28px;margin-left:12px}
.num{font-family:IB;color:#FFD23F;font-size:54px}
"""

def card_multi(name, tag, fits, deduction, roast, transparent=False, outdir="scorecards/out"):
    """fits: [(label, my score, OG score or None)]. The final score is the average minus the deduction."""
    avg = sum(f[1] for f in fits) / len(fits)
    final = round(avg - (deduction[0] if deduction else 0), 1)
    label, bg, fg = tier(final)
    r = "".join(f'<div class="mrow"><div>{l}{f"<span class=og>OG: {o}</span>" if o is not None else ""}</div>'
                f'<div class="num">{s:g}</div></div>' for l, s, o in fits)
    ded = (f'<div class="ded"><b>PETTY DEDUCTION −{deduction[0]}</b>{html.escape(deduction[1])}</div>'
           if deduction else "")
    page = f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS.replace('%BG%', 'transparent' if transparent else 'linear-gradient(160deg,#1a1036 0%,#5b1f6e 55%,#c23a6b 100%)')}{MULTI_CSS}</style></head><body><div class="card">
<div class="brand">PETTY REVIEWS WITH OG</div><div class="title">FIT CHECK</div><div class="tag">{tag}</div>
{r}{ded}
<div class="overall"><div class="ol">AVERAGE</div><div class="score">{final:g}</div><div class="out">/10</div></div>
<div class="badge" style="background:{bg};color:{fg}">{label}</div>
<div class="roast">"{html.escape(roast)}"</div>
<div class="foot">@pettyreviews-og · @OGpettyreviews</div></div></body></html>"""
    os.makedirs(outdir, exist_ok=True)
    hp = os.path.abspath(f"{outdir}/{name}.html")
    open(hp, "w").write(page)
    subprocess.run(["node", "scorecards/shot.js", hp, f"{outdir}/{name}.png"] + (["--transparent"] if transparent else []), check=True)
    os.remove(hp)
    return final
