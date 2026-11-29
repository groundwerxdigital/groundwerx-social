"""Render GroundWerx posts for the week of Nov 30 - Dec 4, 2026.
Usage: python3 templates/week9_build.py [file.jpg ...]
Outputs 1080x1350 JPGs to images/2026-12-w1/.
"""
import asyncio, pathlib, sys
from playwright.async_api import async_playwright
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "templates"))
_argv = sys.argv; sys.argv = [_argv[0], "__import_only__"]   # looks_library renders on import; render nothing
import looks_library as L
sys.argv = _argv
page, LOGO_INK, IOS = L.page, L.LOGO_INK, L.IOS

OUT = ROOT / "images/2026-12-w1"; OUT.mkdir(parents=True, exist_ok=True)
TMP = ROOT / "templates/_tmp_w9"; TMP.mkdir(exist_ok=True)
POSTS = {}

# ---------- Mon Nov 30 · Money you're losing · CLASSIC giant-number (dark editorial): 3 companies, one furnace ----------
calls = [("6:02 AM", "Example Heating Co.", "voicemail", False),
         ("6:03 AM", "Example Furnace Pros", "voicemail", False),
         ("6:04 AM", "Example Comfort HVAC", "texted back in seconds", True)]
rows = "".join(f"""<div style="display:flex;align-items:baseline;gap:30px;padding:22px 0;border-top:1.5px solid rgba(186,153,65,.35)">
<div class=mo style="font-size:24px;color:#8d8676;width:130px;flex:none">{t}</div>
<div style="font:500 31px In;color:#E8E2D3;flex:1">{n}</div>
<div style="font:{'700' if hi else '500'} 27px In;color:{'#D9BF72' if hi else '#8d8676'}">{s}</div></div>""" for t, n, s, hi in calls)
POSTS["p1_bignumber_three_calls_v2.jpg"] = page(f"""
<div style="position:absolute;inset:0;background:radial-gradient(ellipse 900px 700px at 85% -10%,rgba(186,153,65,.14),transparent 60%)"></div>
<div style="position:absolute;inset:36px;border:1.5px solid rgba(186,153,65,.35)"></div>
<div style="position:absolute;left:96px;right:96px;top:110px">
<div style="font:600 22px In;letter-spacing:.32em;color:var(--gold);text-transform:uppercase">money you're losing</div>
<div style="display:flex;align-items:flex-end;gap:34px;margin-top:14px">
<div style="font:700 380px/.78 CG;color:var(--gold2);letter-spacing:-.03em">3</div>
<div style="font:700 84px/1 CG;color:var(--paper);padding-bottom:8px">companies called.<br><i style="color:var(--gold2)">one cold house.</i></div></div>
<div style="font:400 31px/1.5 In;color:#a8a293;margin-top:110px">the furnace quit overnight. nobody leaves a voicemail and waits. they call down the list.</div>
<div style="margin-top:34px">{rows}<div style="border-top:1.5px solid rgba(186,153,65,.35)"></div></div>
<div style="font:400 31px/1.5 In;color:#CFC9BA;margin-top:44px">guess who they're talking to.<br><b style="color:var(--paper)">when you can't pick up, missed-call text-back texts them back within a minute, so you're still in the running.</b></div>
</div>""", "#0B0B0B", "dark", "example calls")

# ---------- Tue Dec 1 · Quick wins · look 2 WORK ORDER: year-end Google profile tune-up ----------
checks = [("christmas &amp; new year's hours set", 1), ("this year's best job photos added", 1),
          ("every review answered", 1), ("services list matches what you do", 1), ("a fresh update, every week", 0)]
crow = "".join(f"""<div style="display:flex;align-items:center;gap:22px;padding:17px 0;border-bottom:1.5px solid #cfc6b0">
<div style="width:40px;height:40px;border:2.5px solid #0B0B0B;position:relative;flex:none">{'<div style="position:absolute;left:-4px;top:-26px;font:700 64px Hw;color:#a5812c">&#10003;</div>' if c else ''}</div>
<div class=mo style="font-size:28px;color:#1a1814">{t}</div></div>""" for t, c in checks)
POSTS["p2_workorder_tuneup.jpg"] = page(f"""
<div style="position:absolute;left:96px;right:96px;top:84px;transform:rotate(-1.8deg);background:#F7F3E8;padding:54px 56px 48px;
box-shadow:0 30px 60px rgba(0,0,0,.35),0 2px 0 #ddd3bb">
<div style="position:absolute;left:50%;top:-34px;width:230px;height:70px;margin-left:-115px;background:linear-gradient(#3a3a3a,#111);border-radius:14px"></div>
<div style="display:flex;justify-content:space-between;align-items:flex-end;border-bottom:4px solid #0B0B0B;padding-bottom:18px">
<div class=os style="font-size:78px;color:#0B0B0B">work order</div><div class=mo style="font-size:26px;color:#6b6352">No. 0019</div></div>
<div class=mo style="display:grid;grid-template-columns:auto 1fr;gap:12px 26px;margin-top:28px;font-size:25px;color:#6b6352">
<div>CUSTOMER</div><div style="color:#0B0B0B;font-weight:700">YOUR BUSINESS</div>
<div>JOB</div><div style="color:#0B0B0B;font-weight:700">YEAR-END GOOGLE PROFILE TUNE-UP</div>
<div>DUE</div><div style="color:#0B0B0B;font-weight:700">BEFORE THE HOLIDAYS</div></div>
<div class=os style="font-size:96px;color:#0B0B0B;margin-top:34px">close out<br><span style="color:#a5812c">the year right.</span></div>
<div style="margin-top:22px">{crow}</div>
<div style="display:flex;justify-content:space-between;align-items:flex-end;margin-top:34px">
<div class=mo style="font-size:22px;color:#6b6352;line-height:1.5">missing a box? send us a message.<br><b style="color:#0B0B0B">that&rsquo;s where we come in.</b></div>
<div style="text-align:right"><div style="font:700 56px Hw;color:#a5812c;transform:rotate(-4deg)">GroundWerx</div>
<div class=mo style="font-size:18px;color:#6b6352;border-top:1.5px solid #0B0B0B;padding-top:6px;width:240px;margin-left:auto">CHECKED BY</div></div></div>
</div>""", "linear-gradient(160deg,#D9BF72,#BA9941 75%)", "ink", "quick win", "#2a2416")

# ---------- Wed Dec 2 · Behind GroundWerx · look 3 RECEIPT: month-to-month, what you're not signing up for ----------
zig = "polygon(" + ",".join([f"{i*5}% {100 if i%2==0 else 98.2}%" for i in range(21)]) + ",100% 0,0 0)"
def rl(a, b, bold=False):
    return f'<div style="display:flex;justify-content:space-between;padding:9px 0;{"font-weight:700" if bold else ""}"><span>{a}</span><span>{b}</span></div>'
dash = lambda m="18px 0 14px": f'<div style="border-top:2px dashed #1a1814;margin:{m}"></div>'
POSTS["p3_receipt_month_to_month.jpg"] = page(f"""
<div style="position:absolute;left:80px;top:96px;width:390px">
<div style="font:600 19px In;letter-spacing:.24em;color:var(--gold);text-transform:uppercase">how we work</div>
<div style="font:700 84px/0.98 CG;color:var(--paper);margin-top:26px">what you&rsquo;re <i style="color:var(--gold2)">not</i> signing up for.</div>
<div style="font:400 27px/1.5 In;color:#a8a293;margin-top:30px">no fine print. no 12-month lock-in. month to month.</div></div>
<div style="position:absolute;left:80px;top:1000px;width:380px;font:400 26px/1.5 In;color:#CFC9BA">Tyler and Cade run every account, <b style="color:var(--gold2)">start to finish.</b></div>
<div class=mo style="position:absolute;right:76px;top:70px;width:520px;background:#FBF9F3;color:#1a1814;padding:50px 40px 80px;
font-size:24px;transform:rotate(2.2deg);clip-path:{zig};box-shadow:0 0 0 1px #000">
<div style="text-align:center;font-weight:700;font-size:30px;letter-spacing:.08em">GROUNDWERX DIGITAL</div>
<div style="text-align:center;font-size:20px;color:#6b6352;margin-top:6px">WHAT'S ON YOUR ACCOUNT</div>
{dash("26px 0 14px")}
{rl("12-month contract", "NONE")}{rl("account managers", "0")}{rl("dashboards to learn", "0")}{rl("weekly homework", "0")}
{dash()}
{rl("brothers on it", "2")}{rl("straight report / mo", "1")}
{dash()}
<div style="display:flex;justify-content:space-between;font-weight:700;font-size:30px"><span>TERM</span><span style="text-align:right">MONTH<br>TO MONTH</span></div>
{dash("22px 0 18px")}
<div style="text-align:center;font-size:20px;color:#6b6352;line-height:1.6">STAY BECAUSE YOU WANT TO.<br>NOT BECAUSE YOU SIGNED<br>SOMETHING.<br><br>THANK YOU. COME AGAIN.</div>
<div style="margin:26px auto 0;height:70px;width:360px;background:repeating-linear-gradient(90deg,#1a1814 0 3px,transparent 3px 6px,#1a1814 6px 10px,transparent 10px 12px,#1a1814 12px 13px,transparent 13px 17px)"></div>
</div>""", "#0B0B0B", "dark")

# ---------- Thu Dec 3 · Money you're losing · look 8 GIANT SEARCH BAR: two Google profiles, one business ----------
pin = '<svg width=30 height=30 viewBox="0 0 24 24" style="flex:none"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7z" fill="#8a6f28"/><circle cx=12 cy=9 r=2.6 fill="#fff"/></svg>'
star = '<span style="color:#e0a526">&#9733;</span>'
def res(name, rating, n, phone):
    return f"""<div style="display:flex;align-items:center;gap:24px;padding:24px 44px;border-top:1.5px solid #ece6d6">{pin}
<div style="flex:1"><div style="font:600 34px In;color:#0B0B0B">{name}</div>
<div style="font:400 26px In;color:#6b6656;margin-top:6px">{rating} {star} ({n} reviews) &middot; {phone}</div></div></div>"""
POSTS["p4_search_duplicate_profiles.jpg"] = page(f"""
<div style="position:absolute;left:80px;right:80px;top:110px"><div style="font:600 22px In;letter-spacing:.3em;color:#8a6f28">QUICK CHECK &middot; GOOGLE PROFILE</div>
<div style="font:700 100px/0.98 CG;color:#0B0B0B;margin-top:22px">search your own<br>business name.</div>
<div style="font:700 italic 72px CG;color:#8a6f28;margin-top:20px">see two of you?</div></div>
<div style="position:absolute;left:60px;right:60px;top:560px;background:#fff;border-radius:56px;box-shadow:0 24px 60px rgba(11,11,11,.16);overflow:hidden">
<div style="display:flex;align-items:center;gap:26px;padding:32px 44px;font:500 48px In;color:#0B0B0B">
<svg width=46 height=46 viewBox="0 0 24 24"><circle cx=10 cy=10 r=7 fill=none stroke="#8a6f28" stroke-width=2.6 /><line x1=15.2 y1=15.2 x2=21 y2=21 stroke="#8a6f28" stroke-width=2.8 stroke-linecap=round /></svg>
<span>example plumbing<span style="display:inline-block;width:4px;height:50px;background:#BA9941;vertical-align:-8px;margin-left:4px"></span></span></div>
{res("Example Plumbing", "4.8", "31", "(555) 010-4471")}{res("Example Plumbing LLC", "5.0", "6", "(555) 010-2289")}</div>
<div style="position:absolute;left:80px;right:80px;top:1000px;font:500 32px/1.45 In;color:#3b382f">duplicate profiles can split your reviews and send callers to an old number. <b style="color:#0B0B0B">found two? send us a message.</b></div>""",
"#F2EEE4", "ink", "example business", "#7d776a")

# ---------- Fri Dec 4 · Quick wins · look 7 BIG CHAT BUBBLES carousel (5): how to ask for a review ----------
bub = L.bub
def bslide(kicker, body, foot, tag="example texts"):
    return page(f"""
<div style="position:absolute;left:70px;top:90px;font:600 22px In;letter-spacing:.3em;color:var(--gold)">{kicker}</div>
{body}
<div style="position:absolute;left:70px;right:70px;top:870px">{foot}</div>""", "#141310", "dark", tag)
SER = lambda a, b: f'<div style="font:700 72px/1 CG;color:var(--paper)">{a}<br><i style="color:var(--gold2)">{b}</i></div>'
SMALL = lambda t: f'<div style="font:400 28px/1.45 In;color:#a8a293;margin-top:22px">{t}</div>'
ASK = "Thanks for having us out today. If you have a moment, would you please leave us a quick review?"
URL = '<span style="text-decoration:underline">www.example.com/reviews</span>'
ASKL = f"{ASK} {URL}"

POSTS["p5_bubbles_1_v2.jpg"] = bslide("QUICK WIN &middot; REVIEWS", f"""
{bub(ASKL, True, 200, "sent right after the job")}
{bub("Sure, happy to!", False, 590)}""",
    SER("how to ask for a review", "without it being weird.") + SMALL("3 habits. swipe &rarr;"))

POSTS["p5_bubbles_2_v2.jpg"] = bslide("01 &middot; TIMING", f"""
<div style="position:absolute;left:0;right:0;top:170px;text-align:center;font:500 20px In;color:#8d8676">Job finished &middot; 3:12 PM</div>
{bub(ASKL, True, 230, "sent 3:20 PM &middot; still in the driveway")}""",
    SER("ask the same day.", "not three weeks later.") + SMALL("the job is fresh, they're happy the leak stopped, and their phone's already in their hand."))

POSTS["p5_bubbles_3_v2.jpg"] = bslide("02 &middot; ONE TAP", f"""
{bub(ASK + ' <span style="text-decoration:underline;background:#0B0B0B;color:#D9BF72;padding:2px 8px;border-radius:6px">www.example.com/reviews</span>', True, 200, "")}
<div style="position:absolute;right:120px;top:500px;font:600 26px In;color:#D9BF72;text-align:right">&uarr; the link opens your review page.<br><span style="color:#a8a293;font-weight:500">one tap and they're there.</span></div>""",
    SER("send the link.", "don't make them hunt.") + SMALL("&ldquo;look us up on google&rdquo; is homework. one tap isn't."))

def jobbub(label, side, top):
    pos = "right:70px;text-align:right;" if side == "r" else "left:70px;"
    rad = "border-bottom-right-radius:12px" if side == "r" else "border-bottom-left-radius:12px"
    return f"""<div style="position:absolute;{pos}top:{top}px;width:720px">
<div style="font:700 30px Os;letter-spacing:.12em;color:#D9BF72;text-transform:uppercase;margin-bottom:12px">{label}</div>
<div style="background:#D9BF72;color:#0B0B0B;border-radius:40px;{rad};padding:24px 32px;font:500 29px/1.32 In;text-align:left">{ASKL}</div></div>"""
POSTS["p5_bubbles_4_v2.jpg"] = bslide("03 &middot; EVERY CUSTOMER", f"""
{jobbub("job 1 &middot; the Smiths", "r", 130)}
{jobbub("job 2 &middot; Dave", "l", 360)}
{jobbub("job 3 &middot; Maria", "r", 590)}""",
    SER("ask everyone.", "not just the happy ones.") + SMALL("picking only the customers you think loved it goes against google's review rules."))

POSTS["p5_bubbles_5_v2.jpg"] = bslide("OR LET IT RUN ON ITS OWN", f"""
<div style="position:absolute;left:0;right:0;top:170px;text-align:center;font:500 20px In;color:#8d8676">Job marked done &middot; 4:41 PM</div>
{bub(ASKL, True, 230, "sent automatically &middot; after every finished job")}""",
    SER("remembering is the hard part.", "that's where we come in.") + SMALL("send us a message and we&rsquo;ll get review requests going out for you."))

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
