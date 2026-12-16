"""Render GroundWerx posts for the week of Dec 21 - 25, 2026.
Usage: python3 templates/week12_build.py [file.jpg ...]
Outputs 1080x1350 JPGs to images/2026-12-w4/. (Fri Dec 25 is a text-only post: no image.)
"""
import asyncio, pathlib, sys
from playwright.async_api import async_playwright
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "templates"))
_argv = sys.argv; sys.argv = [_argv[0], "__import_only__"]   # looks_library renders on import; render nothing
import looks_library as L
sys.argv = _argv
page, IOS = L.page, L.IOS

OUT = ROOT / "images/2026-12-w4"; OUT.mkdir(parents=True, exist_ok=True)
TMP = ROOT / "templates/_tmp_w12"; TMP.mkdir(exist_ok=True)
POSTS = {}

# ---------- Mon Dec 21 · Money you're losing · look 6 SPLIT POSTER: your newest review is 11 months old ----------
POSTS["p1_split_newest_review.jpg"] = page("""
<div style="position:absolute;left:0;right:0;top:0;height:590px;background:#D9BF72"></div>
<div style="position:absolute;left:80px;top:84px;font:600 22px In;letter-spacing:.3em;color:#0B0B0B">MONEY YOU&rsquo;RE LOSING</div>
<div style="position:absolute;left:80px;top:190px"><div class=os style="font-size:160px;color:#0B0B0B;line-height:.86">your newest<br>review:</div></div>
<div style="position:absolute;left:80px;top:650px"><div class=os style="font-size:176px;color:#D9BF72;line-height:.86">11 months<br>ago.</div>
<div style="font:500 30px/1.45 In;color:#CFC9BA;margin-top:48px;width:900px">people notice when the last one is from last winter.<br><b style="color:#F2EEE4">a review request after every job means every customer gets asked. send us a message and we&rsquo;ll set it up.</b></div></div>""",
"#0B0B0B", "dark", "example", "#8d8676")

# ---------- Tue Dec 22 · Quick wins · CLASSIC giant-number carousel (5), cream: 3 numbers to know from 2026 ----------
def cnt(n): return f'<div style="position:absolute;right:80px;top:84px;font:600 22px In;letter-spacing:.26em;color:#7d776a">{n} / 5</div>'
POSTS["p2_numbers_1.jpg"] = page(f"""{cnt(1)}
<div style="position:absolute;left:80px;top:84px;font:600 22px In;letter-spacing:.3em;color:#8a6f28">BEFORE 2027</div>
<div style="position:absolute;left:80px;right:80px;top:230px"><div class=os style="font-size:190px;color:#0B0B0B;line-height:.88">3 numbers<br>to know<br><span style="color:#8a6f28">from 2026.</span></div>
<div style="font:500 34px/1.45 In;color:#3b382f;margin-top:60px">before the year wraps up, can you answer these three? <b style="color:#0B0B0B">swipe &rarr;</b></div></div>""",
"#F2EEE4", "ink", "", "#7d776a")
nums = [("01", "how many calls<br>came in?", "every call is someone ready to hire somebody. do you know how many rang this year?"),
        ("02", "how many became<br>booked jobs?", "calls are nice. booked jobs pay the bills. the gap between the two tells you a lot."),
        ("03", "how many new<br>reviews did you earn?", "that&rsquo;s what the next customer reads before they pick up the phone.")]
for i, (n, h, b) in enumerate(nums):
    POSTS[f"p2_numbers_{i+2}.jpg"] = page(f"""{cnt(i+2)}
<div style="position:absolute;left:80px;top:84px;font:600 22px In;letter-spacing:.3em;color:#8a6f28">BEFORE 2027</div>
<div class=os style="position:absolute;left:64px;top:160px;font-size:520px;line-height:.85;color:#BA9941">{n}</div>
<div style="position:absolute;left:80px;right:80px;top:690px">
<div style="font:700 100px/0.98 CG;color:#0B0B0B">{h}</div>
<div style="width:120px;height:3px;background:#BA9941;margin:46px 0 38px"></div>
<div style="font:400 34px/1.45 In;color:#3b382f">{b}</div></div>""", "#F2EEE4", "ink", "", "#7d776a")
POSTS["p2_numbers_5.jpg"] = page(f"""{cnt(5)}
<div style="position:absolute;left:80px;top:84px;font:600 22px In;letter-spacing:.3em;color:#8a6f28">BEFORE 2027</div>
<div style="position:absolute;left:80px;right:80px;top:220px"><div style="font:700 112px/0.96 CG;color:#0B0B0B">not sure about<br>all three?</div>
<div style="font:700 italic 84px/1.05 CG;color:#8a6f28;margin-top:26px">that&rsquo;s where we come in.</div></div>
<div style="position:absolute;left:80px;right:80px;top:640px;background:#fff;border-radius:34px;box-shadow:0 24px 60px rgba(11,11,11,.12);padding:40px 48px">
<div style="font:600 24px In;letter-spacing:.2em;color:#7d776a">OUR MONTHLY REPORT</div>
<div style="display:flex;gap:16px;margin-top:26px;flex-wrap:wrap">""" + "".join(
f'<div style="background:#0B0B0B;color:#F2EEE4;font:600 34px In;padding:18px 30px;border-radius:999px">{t}</div>' for t in ["calls", "booked jobs", "reviews earned"]) + """</div></div>
<div style="position:absolute;left:80px;right:80px;top:960px;font:500 36px/1.45 In;color:#3b382f">every month, in plain numbers.<br><b style="color:#0B0B0B">send us a message and we&rsquo;ll walk you through it.</b></div>""",
"#F2EEE4", "ink", "", "#7d776a")

# ---------- Wed Dec 23 · Quick wins · look 5 BLUEPRINT: show them who's coming (real photo of you + crew) ----------
G1, G2 = "rgba(217,191,114,.7)", "#D9BF72"
def box(x, y, w, h, t, hi=False, fs=24):
    return (f'<div class=mo style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border:2.5px solid {G2 if hi else G1};'
            f'background:{"rgba(217,191,114,.14)" if hi else "#0d0d0b"};display:flex;align-items:center;justify-content:center;text-align:center;'
            f'font-size:{fs}px;font-weight:700;color:#E8DDB8;letter-spacing:.05em;line-height:1.35">{t}</div>')
GRID = '<div style="position:absolute;inset:0;background-image:linear-gradient(rgba(186,153,65,.09) 1px,transparent 1px),linear-gradient(90deg,rgba(186,153,65,.09) 1px,transparent 1px),linear-gradient(rgba(186,153,65,.2) 1.5px,transparent 1.5px),linear-gradient(90deg,rgba(186,153,65,.2) 1.5px,transparent 1.5px);background-size:30px 30px,30px 30px,150px 150px,150px 150px"></div>'
POSTS["p3_blueprint_whos_coming.jpg"] = page(f"""{GRID}
<div style="position:absolute;left:80px;top:96px">
<div class=mo style="font-size:22px;color:var(--gold);letter-spacing:.2em">SHEET A-2 &middot; YOUR HOMEPAGE</div>
<div class=os style="font-size:118px;color:var(--paper);margin-top:20px">show them<br><span style="color:var(--gold2)">who&rsquo;s coming.</span></div>
<div style="font:400 29px In;color:#CFC9BA;margin-top:22px">they&rsquo;re about to let you into their house.</div></div>
<div style="position:absolute;left:80px;top:500px;width:920px;height:420px;border:2px dashed rgba(217,191,114,.55)"></div>
{box(104, 522, 250, 64, "LOGO", fs=20)}{box(726, 522, 250, 64, "CALL BUTTON", fs=20)}
{box(104, 606, 872, 170, "REAL PHOTO:<br>YOU + YOUR CREW + YOUR TRUCK", True, 30)}
{box(104, 796, 278, 100, "SERVICES", fs=22)}{box(401, 796, 278, 100, "TOWNS", fs=22)}{box(698, 796, 278, 100, "REVIEWS", fs=22)}
<div class=mo style="position:absolute;left:80px;right:80px;top:960px;font-size:25px;line-height:1.7;color:#CFC9BA">
<span style="color:var(--gold2)">01</span>&nbsp; a real photo of you and your crew. not stock.<br>
<span style="color:var(--gold2)">02</span>&nbsp; same faces on your google profile photos<br>
<span style="color:var(--gold2)">// not sure what yours shows? send us a message.</span></div>
<div class=mo style="position:absolute;right:80px;bottom:62px;width:410px;border:2px solid rgba(217,191,114,.7);font-size:17px;color:#CFC9BA">
<div style="display:flex;border-bottom:1.5px solid rgba(217,191,114,.5)"><div style="padding:10px 14px;flex:1;border-right:1.5px solid rgba(217,191,114,.5)">PROJECT<br><b style="color:#E8DDB8">YOUR HOMEPAGE</b></div><div style="padding:10px 14px">STOCK PHOTOS<br><b style="color:#E8DDB8">0</b></div></div>
<div style="padding:10px 14px">DRAWN BY <b style="color:#E8DDB8">GROUNDWERX DIGITAL</b></div></div>""", "#0d0d0b", "dark")

# ---------- Thu Dec 24 · Behind GroundWerx · look 3 RECEIPT (gift receipt), gold: on your list for 2027? ----------
zig = "polygon(" + ",".join([f"{i*5}% {100 if i%2==0 else 98.2}%" for i in range(21)]) + ",100% 0,0 0)"
CK = '<span style="font:700 40px/0.6 Hw;color:#a5812c">&#10003;</span>'
items = [("google profile, kept up", CK), ("review ask after every job", CK), ("missed calls texted back", CK),
         ("website kept current", CK), ("1 straight monthly report", CK)]
nots = [("dashboards to learn", "0"), ("weekly homework", "0")]
row = lambda a, b: f'<div style="display:flex;justify-content:space-between;align-items:center;padding:8px 0"><span>{a}</span><span>{b}</span></div>'
POSTS["p4_receipt_gift.jpg"] = page(f"""
<div style="position:absolute;left:80px;top:96px;width:380px">
<div style="font:600 19px In;letter-spacing:.24em;color:#2a2416;text-transform:uppercase">christmas eve</div>
<div style="font:700 84px/0.98 CG;color:#0B0B0B;margin-top:26px">on your list for 2027?</div>
<div style="font:400 27px/1.5 In;color:#2a2416;margin-top:30px">hand off the marketing. keep running the jobs.</div>
<div style="font:600 27px/1.5 In;color:#0B0B0B;margin-top:24px">send us a message and we&rsquo;ll get it started for you.</div></div>
<div class=mo style="position:absolute;right:76px;top:70px;width:530px;background:#FBF9F3;color:#1a1814;padding:48px 40px 70px;
font-size:23px;transform:rotate(2.2deg);clip-path:{zig};box-shadow:0 0 0 1px #000">
<div style="text-align:center;font-weight:700;font-size:30px;letter-spacing:.08em">GROUNDWERX DIGITAL</div>
<div style="text-align:center;font-size:22px;font-weight:700;margin-top:10px;letter-spacing:.14em">*** GIFT RECEIPT ***</div>
<div style="text-align:center;font-size:19px;color:#6b6352;margin-top:6px">FOR: YOUR BUSINESS &middot; 2027</div>
<div style="border-top:2px dashed #1a1814;margin:24px 0 10px"></div>{"".join(row(a, b) for a, b in items)}
<div style="border-top:2px dashed #1a1814;margin:12px 0 10px"></div>{"".join(row(a, b) for a, b in nots)}
<div style="border-top:2px dashed #1a1814;margin:12px 0 16px"></div>
<div style="font-weight:700;font-size:24px">RETURN POLICY:</div>
<div style="font-size:21px;color:#3b382f;line-height:1.5;margin-top:4px">month to month.<br>no 12-month contract.</div>
<div style="border-top:2px dashed #1a1814;margin:20px 0 16px"></div>
<div style="text-align:center;font-size:22px;letter-spacing:.12em;font-weight:700">MERRY CHRISTMAS</div>
<div style="text-align:center;font:700 50px Hw;color:#a5812c;margin-top:6px;transform:rotate(-3deg)">Tyler &amp; Cade</div>
<div style="margin:20px auto 0;height:62px;width:360px;background:repeating-linear-gradient(90deg,#1a1814 0 3px,transparent 3px 6px,#1a1814 6px 10px,transparent 10px 12px,#1a1814 12px 13px,transparent 13px 17px)"></div>
</div>""", "linear-gradient(160deg,#D9BF72,#BA9941 75%)", "ink")

async def main():
    only = sys.argv[1:]
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={"width": 1080, "height": 1350})
        for name, html in POSTS.items():
            if only and name not in only: continue
            f = TMP / (name[:-4] + ".html"); f.write_text(html)
            await pg.goto(f.as_uri()); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(300)
            png = TMP / (name[:-4] + ".png"); await pg.screenshot(path=str(png))
            Image.open(png).convert("RGB").save(OUT / name, quality=86); print("wrote", name)
        await b.close()
asyncio.run(main())
