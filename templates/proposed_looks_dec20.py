"""Proposed NEW looks (Dec 20, 2026) for Tyler's OK before they're used in a batch.
Usage: python3 templates/proposed_looks_dec20.py   -> looks/proposed/*.jpg
"""
import asyncio, pathlib, sys
from playwright.async_api import async_playwright
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "templates"))
_argv = sys.argv; sys.argv = [_argv[0], "__import_only__"]
import looks_library as L
sys.argv = _argv
page = L.page

OUT = ROOT / "looks/proposed"; OUT.mkdir(parents=True, exist_ok=True)
TMP = ROOT / "templates/_tmp_proposed"; TMP.mkdir(exist_ok=True)
P = {}

# ---------- 14. CLASSIFIED AD (newspaper page, one boxed "help wanted" ad) ----------
filler = ["FOR SALE: truck topper, fits 6.5 ft bed. barely used. make an offer.",
          "LOST: orange cat near the hardware store. answers to Biscuit.",
          "GARAGE SALE sat 8am. tools, fishing gear, kids bikes. no early birds.",
          "WANTED: ice house, 6x12 or bigger. cash.",
          "FREE firewood. you haul. already split.",
          "FOR RENT: storage unit, 10x20, heated.",
          "SNOWBLOWER for sale. starts every time. pull start.",
          "CHURCH bake sale this sunday after service. bars and lefse."]
def col(items):
    return "".join(f'<div style="font:400 17px/1.45 Mo;color:#4a463d;padding:12px 0;border-bottom:1px solid #b9b2a0">{t}</div>' for t in items)
duties = ["answers &ldquo;what do you do?&rdquo; at 11pm", "shows your best work", "says what towns you serve",
          "gets people to call or message", "never calls in sick"]
P["14_classified_ad"] = page(f"""
<div style="position:absolute;left:50px;right:50px;top:50px;bottom:170px;background:#EFEADC;box-shadow:0 30px 70px rgba(0,0,0,.55);transform:rotate(-1deg);padding:40px 46px;overflow:hidden">
<div style="display:flex;justify-content:space-between;align-items:flex-end;border-bottom:3px double #1a1814;padding-bottom:12px">
<div style="font:700 54px CG;color:#1a1814">The Classifieds</div><div class=mo style="font-size:16px;color:#4a463d">SECTION C &middot; PAGE 4</div></div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:0 36px;margin-top:14px;opacity:.75">
<div>{col(filler[:4])}</div><div>{col(filler[4:])}</div></div>
<div style="position:absolute;left:46px;right:46px;top:250px;background:#F7F3E8;border:5px solid #0B0B0B;padding:40px 44px 36px;box-shadow:0 0 0 10px #EFEADC">
<div class=os style="font-size:132px;color:#0B0B0B;line-height:.88">help wanted:</div>
<div class=os style="font-size:132px;color:#8a6f28;line-height:.88;margin-top:6px">a website.</div>
<div class=mo style="font-size:24px;color:#1a1814;margin-top:22px;font-weight:700">FULL TIME &middot; 24/7 &middot; NO DAYS OFF</div>
<div style="margin-top:18px">{"".join(f'<div class=mo style="font-size:25px;line-height:1.6;color:#1a1814">&#9642;&nbsp; {d}</div>' for d in duties)}</div>
<div style="border-top:2px dashed #1a1814;margin-top:22px;padding-top:18px;font:600 27px/1.4 In;color:#0B0B0B">to apply: send us a message. <span style="color:#8a6f28">we&rsquo;ll build it.</span></div>
</div>
<div style="position:absolute;left:46px;right:46px;bottom:34px;display:grid;grid-template-columns:1fr 1fr;gap:0 36px;opacity:.75">
<div>{col(["HOCKEY skates, youth size 4. like new.", "PIANO free to a good home. must move it."])}</div>
<div>{col(["SNOWPLOW route openings. call for rates.", "PUPPIES ready jan 10. parents on site."])}</div></div>
</div>""", "#141310", "dark")

# ---------- 15. RED-PEN EDIT (example homepage copy, struck through and rewritten) ----------
strike = lambda t: f'<span style="position:relative;display:inline">{t}<span style="position:absolute;left:-4px;right:-4px;top:52%;height:5px;background:#C8372D;transform:rotate(-1.5deg);border-radius:3px"></span></span>'
note = lambda t: f'<div style="display:inline-block;background:#C8372D;color:#fff;font:700 28px In;padding:10px 18px;border-radius:6px;margin-top:14px">{t}</div>'
P["15_red_pen_edit"] = page(f"""
<div style="position:absolute;left:80px;right:80px;top:90px">
<div style="font:600 22px In;letter-spacing:.3em;color:#8a6f28">YOUR WEBSITE</div>
<div style="font:700 96px/0.98 CG;color:#0B0B0B;margin-top:20px">does your homepage<br><i style="color:#8a6f28">say anything?</i></div></div>
<div style="position:absolute;left:80px;right:80px;top:440px;background:#fff;border-radius:22px;box-shadow:0 30px 60px rgba(11,11,11,.16);overflow:hidden">
<div style="height:46px;background:#ececec;border-bottom:1px solid #d4d4d4;display:flex;align-items:center;padding:0 16px;gap:8px">
<span style="width:12px;height:12px;border-radius:50%;background:#ff5f57"></span><span style="width:12px;height:12px;border-radius:50%;background:#febc2e"></span><span style="width:12px;height:12px;border-radius:50%;background:#28c840"></span>
<div style="margin:0 auto;width:340px;height:28px;border-radius:7px;background:#fff;font:400 15px In;color:#444;display:flex;align-items:center;justify-content:center">examplecleaning.com</div></div>
<div style="padding:48px 52px 54px;font-family:In;color:#1d2a3a">
<div style="font:700 54px/1.2 In">{strike("Welcome to our website!")}</div>
<div>{note("&rarr; house cleaning in shakopee, mn")}</div>
<div style="font:400 34px/1.45 In;color:#55606e;margin-top:36px">{strike("We are committed to quality.")}</div>
<div>{note("&rarr; weekly, biweekly or one-time. we bring the supplies.")}</div>
<div style="margin-top:30px;display:flex;gap:14px;align-items:center;flex-wrap:wrap"><div style="border:2px solid #1d2a3a;font:600 24px In;padding:12px 20px;border-radius:8px">{strike("Learn more")}</div>
{note("&rarr; book a walkthrough")}</div></div></div>
<div style="position:absolute;left:80px;right:80px;top:1070px;font:500 30px/1.45 In;color:#3b382f">say what you do, where, and how to book.<br><b style="color:#0B0B0B">send us a message. we&rsquo;ll look at yours.</b></div>""",
"#F2EEE4", "ink", "example website", "#7d776a")

# ---------- 16. REPORT CARD (school report card for an example website) ----------
grades = [("works on a phone", "A", "#2f7d4f"), ("call button up top", "C&minus;", "#b07a1c"), ("says where you work", "D", "#C8372D"),
          ("real photos, not stock", "F", "#C8372D"), ("last updated", "2019", "#C8372D")]
grow = "".join(f"""<div style="display:flex;justify-content:space-between;align-items:center;padding:16px 0;border-bottom:1.5px solid #c9d3dc">
<div class=mo style="font-size:27px;color:#1a2430">{s}</div><div class=os style="font-size:{48 if len(g) < 4 else 38}px;color:{c}">{g}</div></div>""" for s, g, c in grades)
P["16_report_card"] = page(f"""
<div style="position:absolute;left:96px;right:96px;top:90px;transform:rotate(1.4deg);background:#F7F6F0;padding:46px 54px 44px;box-shadow:0 30px 60px rgba(0,0,0,.45);
background-image:linear-gradient(90deg,transparent 64px,rgba(200,55,45,.35) 64px,rgba(200,55,45,.35) 66px,transparent 66px)">
<div style="text-align:center;border-bottom:4px solid #1a2430;padding-bottom:16px">
<div class=mo style="font-size:20px;letter-spacing:.3em;color:#4d5b6a">END OF YEAR</div>
<div class=os style="font-size:84px;color:#1a2430;margin-top:6px">report card</div></div>
<div class=mo style="display:grid;grid-template-columns:auto 1fr;gap:10px 24px;margin-top:22px;font-size:22px;color:#4d5b6a">
<div>STUDENT</div><div style="color:#1a2430;font-weight:700">YOUR WEBSITE</div><div>SCHOOL</div><div style="color:#1a2430;font-weight:700">THE INTERNET</div></div>
<div style="margin-top:16px">{grow}</div>
<div class=mo style="font-size:20px;color:#4d5b6a;margin-top:24px">TEACHER COMMENTS:</div>
<div style="font:600 30px/1.4 In;color:#1a2430;margin-top:6px">has potential. needs a little help.<br><span style="color:#8a6f28">send us a message. we&rsquo;ll grade yours.</span></div>
<div style="text-align:right;margin-top:8px"><div style="font:700 50px Hw;color:#8a6f28;transform:rotate(-4deg);display:inline-block">GroundWerx</div></div>
</div>""", "linear-gradient(160deg,#D9BF72,#BA9941 75%)", "ink", "example grades", "#2a2416")

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={"width": 1080, "height": 1350})
        for name, html in P.items():
            f = TMP / f"{name}.html"; f.write_text(html)
            await pg.goto(f.as_uri()); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(300)
            png = TMP / f"{name}.png"; await pg.screenshot(path=str(png))
            Image.open(png).convert("RGB").save(OUT / f"{name}.jpg", quality=86); print("wrote", name)
        await b.close()
asyncio.run(main())
