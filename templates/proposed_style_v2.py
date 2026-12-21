"""Proposed NEW STYLE v2 (Dec 21, 2026): light, modern, showcase-first. Mockups for Tyler's OK.
Usage: python3 templates/proposed_style_v2.py -> looks/proposed/v2_*.jpg
The laptop screen uses brand/site_home_desktop.png as a STAND-IN until real client screenshots are available.
"""
import asyncio, pathlib, sys
from playwright.async_api import async_playwright
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "templates"))
_argv = sys.argv; sys.argv = [_argv[0], "__import_only__"]
import looks_library as L
sys.argv = _argv

OUT = ROOT / "looks/proposed"; OUT.mkdir(parents=True, exist_ok=True)
TMP = ROOT / "templates/_tmp_v2"; TMP.mkdir(exist_ok=True)
SITE = (ROOT / "brand/site_home_desktop.png").as_uri()

V2 = L.CSS + """
.h{font-family:In;font-weight:700;letter-spacing:-.035em;line-height:.98}
.pill{display:inline-block;font:600 22px In;padding:10px 20px;border-radius:999px}
.card{background:#fff;border-radius:28px;box-shadow:0 1px 0 rgba(0,0,0,.04),0 18px 40px rgba(20,20,20,.08)}
"""
def pg(inner, bg, logo="ink"):
    lg = f'<img class=logo src="{L.LOGO_INK}">' if logo == "ink" else f'<img class="logo l" src="{L.LOGO}">'
    return f"""<!doctype html><html><head><meta charset=utf-8><style>{V2}</style></head>
<body><div class=pg style="background:{bg}">{inner}{lg}</div></body></html>"""

def laptop(x, y, w, img):
    h = int(w * 0.63)
    return f"""<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px">
<div style="position:relative;width:{w}px;height:{h}px;background:#111;border-radius:{int(w*.03)}px {int(w*.03)}px 6px 6px;padding:{int(w*.022)}px;box-shadow:inset 0 0 0 2px #3a3a3c">
<div style="position:absolute;left:50%;top:0;width:{int(w*.12)}px;height:{int(w*.018)}px;margin-left:-{int(w*.06)}px;background:#111;border-radius:0 0 8px 8px;z-index:2"></div>
<div style="width:100%;height:100%;border-radius:6px;overflow:hidden;background:#000"><img src="{img}" style="width:100%;height:100%;object-fit:cover;object-position:top left;display:block"></div></div>
<div style="position:relative;left:-{int(w*.07)}px;width:{int(w*1.14)}px;height:{int(w*.03)}px;background:linear-gradient(#e3e4e6,#b9babe 60%,#8f9094);border-radius:0 0 {int(w*.03)}px {int(w*.03)}px">
<div style="position:absolute;left:50%;top:0;width:{int(w*.16)}px;height:{int(w*.012)}px;margin-left:-{int(w*.08)}px;background:#a9aaae;border-radius:0 0 8px 8px"></div></div>
<div style="position:relative;left:-{int(w*.05)}px;width:{int(w*1.1)}px;height:40px;background:radial-gradient(ellipse at 50% 0,rgba(0,0,0,.28),transparent 70%)"></div></div>"""

P = {}

# ---------- V2-A. JUST LAUNCHED: project showcase on a client-colored backdrop ----------
P["v2_a_just_launched"] = pg(f"""
<div style="position:absolute;inset:0;background:radial-gradient(ellipse 900px 600px at 50% 70%,#ffffff,transparent 70%)"></div>
<div style="position:absolute;left:80px;right:80px;top:96px">
<span class=pill style="background:#0B0B0B;color:#fff">&#9679;&nbsp; just launched</span>
<div class=h style="font-size:104px;color:#0B0B0B;margin-top:30px">Client Name<br><span style="color:#5b6b5e">Cleaning Co.</span></div>
<div style="font:500 30px In;color:#4a524b;margin-top:22px">Town, MN &nbsp;&middot;&nbsp; new website, built by GroundWerx</div></div>
{laptop(150, 560, 780, SITE)}
<div style="position:absolute;left:80px;right:80px;top:1105px;display:flex;gap:12px;flex-wrap:wrap">
{"".join(f'<span class=pill style="background:rgba(255,255,255,.75);color:#2c332d;border:1.5px solid rgba(44,51,45,.15)">{t}</span>' for t in ["mobile-first", "online booking", "5 pages", "service areas"])}</div>""",
"linear-gradient(165deg,#E4EBE3,#CBD8CB)")

# ---------- V2-B. THE OFFER: bento grid of what's included, price front and center ----------
tile = lambda t, s, bg="#fff", c="#0B0B0B", span="": f'<div class=card style="{span}background:{bg};padding:30px 30px;display:flex;flex-direction:column;justify-content:flex-end"><div style="font:700 34px/1.1 In;letter-spacing:-.02em;color:{c}">{t}</div><div style="font:400 22px/1.4 In;color:{c};opacity:.7;margin-top:8px">{s}</div></div>'
P["v2_b_offer_bento"] = pg(f"""
<div style="position:absolute;left:80px;right:80px;top:90px">
<div style="font:600 22px In;letter-spacing:.2em;color:#8a6f28">THE WEBSITE OFFER</div>
<div class=h style="font-size:96px;color:#0B0B0B;margin-top:18px">a website that<br>gets you calls.</div></div>
<div style="position:absolute;left:80px;right:80px;top:410px;height:720px;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1.25fr 1fr 1fr;gap:18px">
<div class=card style="grid-row:span 2;background:#0B0B0B;padding:40px;display:flex;flex-direction:column;justify-content:space-between">
<div style="font:600 22px In;letter-spacing:.16em;color:#D9BF72">BUILT FOR YOU</div>
<div><div class=h style="font-size:150px;color:#fff">$650</div><div style="font:500 26px/1.35 In;color:#bdbdbd;margin-top:10px">one-time build.<br>[monthly hosting: confirm]</div></div></div>
{tile("looks right on a phone", "built mobile-first", "#F3E9CF")}
{tile("you see it first", "we walk through it with you before it goes live", "#fff")}
{tile("call + contact buttons", "easy to reach you", "#E4EBE3")}
{tile("hosting handled", "no tech stuff on your plate", "#E6ECF5")}</div>
<div style="position:absolute;right:80px;bottom:76px;font:600 26px In;color:#0B0B0B">comment <span style="background:#0B0B0B;color:#fff;padding:4px 12px;border-radius:8px">SITE</span> and we&rsquo;ll send details</div>""",
"#F4F2EE")

# ---------- V2-C. HOW IT GETS BUILT: clean timeline with UI-card steps ----------
steps = [("01", "we look you up", "your google profile, reviews, photos, old site"),
         ("02", "we build a mock-up", "from what&rsquo;s already out there about you"),
         ("03", "we walk through it", "a call to fix anything we missed"),
         ("04", "you sign off. it goes live.", "and we keep it current")]
rows = "".join(f"""<div class=card style="display:flex;align-items:center;gap:30px;padding:28px 34px;margin-bottom:18px">
<div style="width:84px;height:84px;border-radius:22px;background:{bg};display:flex;align-items:center;justify-content:center;font:700 32px In;color:#0B0B0B;flex:none">{n}</div>
<div><div style="font:700 38px/1.1 In;letter-spacing:-.02em;color:#0B0B0B">{t}</div><div style="font:400 24px In;color:#6b6b6b;margin-top:6px">{s}</div></div></div>"""
for (n, t, s), bg in zip(steps, ["#F3E9CF", "#E4EBE3", "#E6ECF5", "#D9BF72"]))
P["v2_c_how_built"] = pg(f"""
<div style="position:absolute;left:80px;right:80px;top:90px">
<div style="font:600 22px In;letter-spacing:.2em;color:#8a6f28">HOW YOUR WEBSITE GETS BUILT</div>
<div class=h style="font-size:92px;color:#0B0B0B;margin-top:18px">no questionnaire.<br><span style="color:#9a9a9a">no homework.</span></div></div>
<div style="position:absolute;left:80px;right:80px;top:430px">{rows}</div>
<div style="position:absolute;right:80px;bottom:76px;font:600 26px In;color:#0B0B0B">want one? <span style="color:#8a6f28">send us a message.</span></div>""",
"#F4F2EE")

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); page = await b.new_page(viewport={"width": 1080, "height": 1350})
        for name, html in P.items():
            f = TMP / f"{name}.html"; f.write_text(html)
            await page.goto(f.as_uri()); await page.evaluate("document.fonts.ready"); await page.wait_for_timeout(300)
            png = TMP / f"{name}.png"; await page.screenshot(path=str(png))
            Image.open(png).convert("RGB").save(OUT / f"{name}.jpg", quality=86); print("wrote", name)
        await b.close()
asyncio.run(main())
