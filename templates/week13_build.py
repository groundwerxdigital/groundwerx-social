"""Render GroundWerx posts for the week of Jan 4 - 8, 2027.
Usage: python3 templates/week13_build.py [file.jpg ...]
Outputs 1080x1350 JPGs to images/2027-01-w1/. (Tue Jan 5 is a text-only post: no image.)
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

OUT = ROOT / "images/2027-01-w1"; OUT.mkdir(parents=True, exist_ok=True)
TMP = ROOT / "templates/_tmp_w13"; TMP.mkdir(exist_ok=True)
POSTS = {}

# ---------- Mon Jan 4 · Websites · look 7 BIG CHAT BUBBLES carousel (7): 5 questions to ask before anyone builds your site ----------
BG1 = "#141310"
def cnt(n, c="#8d8676"): return f'<div style="position:absolute;right:80px;top:90px;font:600 22px In;letter-spacing:.26em;color:{c}">{n} / 7</div>'
def you(t, top):   # the reader asking: dark bubble, left
    return f"""<div style="position:absolute;left:80px;top:{top}px;max-width:800px">
<div style="font:600 20px In;letter-spacing:.24em;color:#8d8676;margin:0 0 14px 6px">YOU ASK</div>
<div style="background:#2a2823;color:#F2EEE4;border-radius:44px;border-bottom-left-radius:12px;padding:34px 42px;font:600 50px/1.22 In">{t}</div></div>"""
def good(t, top):  # what a good answer sounds like: gold bubble, right
    return f"""<div style="position:absolute;right:80px;top:{top}px;max-width:780px;text-align:right">
<div style="font:600 20px In;letter-spacing:.24em;color:#BA9941;margin:0 6px 14px 0">WHAT YOU WANT TO HEAR</div>
<div style="display:inline-block;text-align:left;background:#D9BF72;color:#0B0B0B;border-radius:44px;border-bottom-right-radius:12px;padding:32px 40px;font:500 40px/1.3 In">{t}</div></div>"""

POSTS["p1_questions_1.jpg"] = page(f"""{cnt(1)}
<div style="position:absolute;left:80px;top:90px;font:600 22px In;letter-spacing:.3em;color:var(--gold)">BEFORE YOU HIRE ANYONE</div>
<div style="position:absolute;left:80px;right:80px;top:200px"><div style="font:700 124px/0.95 CG;color:var(--paper)">5 questions<br>to ask before<br>anyone builds<br><i style="color:var(--gold2)">your website.</i></div></div>
<div style="position:absolute;right:80px;top:850px;max-width:700px"><div style="background:#D9BF72;color:#0B0B0B;border-radius:44px;border-bottom-right-radius:12px;padding:30px 38px;font:500 38px/1.3 In">quick questions before we get started&hellip;</div></div>
<div style="position:absolute;left:80px;top:1080px;font:500 30px In;color:#CFC9BA">good answers are short and straight. <b style="color:#F2EEE4">swipe &rarr;</b></div>""",
BG1, "dark")

QS = [("Who owns the domain?", "You do. It&rsquo;s registered in your name."),
      ("What happens if I ever leave?", "A straight answer up front: what you keep, and how you get it."),
      ("Is there a long-term contract?", "No. It&rsquo;s month to month."),
      ("Who do I call when I need a change?", "A real person, by name. Not a ticket number."),
      ("Will it work on a phone?", "Yes. And they show you on one before it goes live.")]
for i, (q, a) in enumerate(QS):
    POSTS[f"p1_questions_{i+2}.jpg"] = page(f"""{cnt(i+2)}
<div style="position:absolute;left:80px;top:90px;font:600 22px In;letter-spacing:.3em;color:var(--gold)">QUESTION 0{i+1}</div>
<div class=os style="position:absolute;right:70px;top:930px;font-size:300px;color:rgba(217,191,114,.12)">0{i+1}</div>
{you(q, 300)}
{good(a, 700)}""", BG1, "dark")

POSTS["p1_questions_7.jpg"] = page(f"""{cnt(7)}
<div style="position:absolute;left:80px;top:90px;font:600 22px In;letter-spacing:.3em;color:var(--gold)">OUR ANSWERS</div>
<div style="position:absolute;left:80px;right:80px;top:200px"><div style="font:700 130px/0.95 CG;color:var(--paper)">ask us<br>all five.</div>
<div style="font:700 italic 84px/1.05 CG;color:var(--gold2);margin-top:20px">we&rsquo;ll answer straight.</div></div>
<div style="position:absolute;left:80px;right:80px;top:700px;display:flex;flex-direction:column;gap:18px;align-items:flex-start">""" + "".join(
f'<div style="border:2px solid rgba(217,191,114,.6);color:#E8DDB8;font:500 34px In;padding:16px 28px;border-radius:999px">{t}</div>' for t in
["month to month", "you talk to Tyler or Cade", "built to work on a phone"]) + """</div>
<div style="position:absolute;right:80px;top:1010px;max-width:640px"><div style="background:#D9BF72;color:#0B0B0B;border-radius:44px;border-bottom-right-radius:12px;padding:30px 38px;font:600 38px/1.3 In">send us a message and ask away.</div></div>""",
BG1, "dark")

# ---------- Wed Jan 6 · Websites · look 12 LAPTOP ON A TABLE: a website for a cleaning company (example site) ----------
clean_site = f"""<div style="position:absolute;inset:0;background:#fff;{IOS}">
<div style="height:30px;background:#ececec;border-bottom:1px solid #d4d4d4;display:flex;align-items:center;padding:0 10px;gap:5px">
<span style="width:8px;height:8px;border-radius:50%;background:#ff5f57"></span><span style="width:8px;height:8px;border-radius:50%;background:#febc2e"></span><span style="width:8px;height:8px;border-radius:50%;background:#28c840"></span>
<div style="margin:0 auto;width:240px;height:18px;border-radius:5px;background:#fff;font-size:10px;color:#444;display:flex;align-items:center;justify-content:center">examplecleaning.com</div></div>
<div style="height:44px;display:flex;align-items:center;justify-content:space-between;padding:0 22px;border-bottom:1px solid #e6eef0">
<b style="font-size:16px;color:#14505c;letter-spacing:.03em">EXAMPLE CLEANING CO.</b>
<div style="display:flex;gap:16px;font-size:11px;color:#3d4a4d"><span>Services</span><span>Areas We Serve</span><span>Reviews</span></div>
<div style="background:#14505c;color:#fff;font-weight:700;font-size:11px;padding:7px 11px;border-radius:6px">Book a cleaning</div></div>
<div style="position:absolute;left:0;right:0;top:74px;height:222px;background:linear-gradient(100deg,#e6f4f3 0 55%,#cfe9e6);padding:28px 26px">
<div style="font-size:10px;letter-spacing:.2em;color:#1f8a84;font-weight:700">HOUSE CLEANING &middot; MOVE-OUT &middot; RECURRING</div>
<div style="font-size:30px;font-weight:700;line-height:1.08;margin-top:9px;width:360px;color:#0f3b44">A clean home, without giving up your Saturday.</div>
<div style="font-size:12px;color:#3d5a5f;margin-top:9px;width:330px">Serving Example Town and nearby. Same friendly crew every visit.</div>
<div style="display:flex;gap:9px;margin-top:14px"><div style="background:#14505c;color:#fff;font-weight:700;font-size:13px;padding:10px 15px;border-radius:7px">Book a cleaning</div>
<div style="border:1.5px solid #14505c;color:#14505c;font-weight:600;font-size:13px;padding:9px 13px;border-radius:7px">Call (555) 010-6620</div></div>
<svg style="position:absolute;right:26px;top:24px" width="190" height="180" viewBox="0 0 190 180"><circle cx="95" cy="90" r="82" fill="#fff" opacity=".7"/><rect x="62" y="40" width="22" height="70" rx="4" fill="#1f8a84"/><rect x="56" y="104" width="34" height="46" rx="8" fill="#14505c"/><path d="M110 60h40l-6 90h-28z" fill="#7cc9c2"/><rect x="118" y="48" width="24" height="14" rx="3" fill="#14505c"/><circle cx="150" cy="40" r="6" fill="#bfe6e2"/><circle cx="40" cy="60" r="4" fill="#bfe6e2"/><circle cx="160" cy="120" r="5" fill="#bfe6e2"/></svg></div>
<div style="position:absolute;left:22px;right:22px;top:310px;display:flex;gap:10px">""" + "".join(
f'<div style="flex:1;border:1px solid #dbe8ea;border-radius:8px;padding:10px 10px;font-size:11px;color:#0f3b44"><b style="display:block;font-size:12px;margin-bottom:3px">{a}</b><span style="color:#5d7378">{b}</span></div>' for a, b in
[("Kitchens", "counters, sinks, appliances"), ("Bathrooms", "tubs, showers, floors"), ("Every room", "dusting, floors, beds"), ("Areas we serve", "Example Town + nearby")]) + """</div></div>"""

LW, LH, LD = 700, 448, 400
def laptop(screen):
    return f"""
<div style="position:absolute;left:{(1080-LW)//2}px;top:440px;width:{LW}px;height:{LH}px;transform-style:preserve-3d">
  <div style="position:absolute;left:0;top:{LH}px;width:{LW}px;height:{LD}px;transform-origin:50% 0;transform:rotateX(90deg);transform-style:preserve-3d;
       background:linear-gradient(180deg,#b9babe,#d4d5d8 40%,#c3c4c8);border-radius:4px 4px 22px 22px">
    <div style="position:absolute;left:68px;right:68px;top:30px;padding:9px;background:#0f0f10;border-radius:10px">{L.keys}</div>
    <div style="position:absolute;left:50%;top:{LD-160}px;width:300px;height:132px;margin-left:-150px;border-radius:14px;background:linear-gradient(#c8c9cd,#d9dadd);box-shadow:inset 0 0 0 1.5px #a9aaae"></div>
    <div style="position:absolute;left:0;bottom:0;width:{LW}px;height:16px;transform-origin:50% 100%;transform:rotateX(-90deg);background:linear-gradient(#a3a4a8,#6f7074);border-radius:0 0 18px 18px"></div>
    <div style="position:absolute;inset:0;transform:translateZ(-17px);border-radius:4px 4px 22px 22px;box-shadow:0 0 80px 30px rgba(0,0,0,.55)"></div>
  </div>
  <div style="position:absolute;left:0;top:0;width:{LW}px;height:{LH}px;transform-origin:50% 100%;transform:rotateX(-12deg);transform-style:preserve-3d">
    <div style="position:absolute;inset:0;transform:translateZ(-7px);border-radius:22px 22px 6px 6px;background:#9fa0a4"></div>
    <div style="position:absolute;inset:0;border-radius:22px 22px 6px 6px;background:#0c0c0d;box-shadow:inset 0 0 0 2px #a6a7ab">
      <div style="position:absolute;left:50%;top:0;width:96px;height:15px;margin-left:-48px;background:#0c0c0d;border-radius:0 0 8px 8px;z-index:3"></div>
      <div style="position:absolute;left:16px;right:16px;top:16px;bottom:16px;border-radius:6px;overflow:hidden;background:#fff">{screen}
        <div style="position:absolute;inset:0;background:linear-gradient(120deg,rgba(255,255,255,.10),rgba(255,255,255,0) 38%)"></div></div>
    </div>
  </div>
</div>"""

POSTS["p3_laptop_cleaning.jpg"] = page(f"""
<div style="position:absolute;inset:0;bottom:430px;background:radial-gradient(ellipse 900px 700px at 70% 30%,#2a2519,#0B0B0B 70%)"></div>
<div style="position:absolute;left:0;right:0;bottom:0;height:430px;overflow:hidden;background:linear-gradient(#6e4c30,#553a22 35%,#3a2715 75%,#26180c)">
<div style="position:absolute;left:-300px;right:-300px;top:0;height:900px;transform:perspective(600px) rotateX(62deg);transform-origin:50% 0;opacity:.6;background:repeating-linear-gradient(90deg,rgba(0,0,0,0) 0 41px,rgba(30,16,6,.38) 41px 43px,rgba(0,0,0,0) 43px 67px,rgba(255,220,170,.07) 67px 70px,rgba(0,0,0,0) 70px 96px)"></div>
<div style="position:absolute;inset:0;background:radial-gradient(ellipse 760px 200px at 50% 0%,rgba(255,210,150,.16),transparent 70%)"></div></div>
<div style="position:absolute;left:80px;top:96px;width:920px">
<div style="font:600 21px In;letter-spacing:.3em;color:var(--gold)">A WEBSITE FOR A CLEANING COMPANY</div>
<div style="font:700 88px/0.98 CG;color:var(--paper);margin-top:20px">it has one job:<br><i style="color:var(--gold2)">make it easy to book.</i></div></div>
<div style="position:absolute;inset:0;perspective:1700px;perspective-origin:50% 8%;transform-style:preserve-3d">{laptop(clean_site)}</div>
<div style="position:absolute;left:80px;top:348px;font:500 27px In;color:#CFC9BA">what you clean &middot; the towns you cover &middot; a &ldquo;book a cleaning&rdquo; button up top</div>""",
"#0B0B0B", "dark", "example business", "#d8c9ab")

# ---------- Thu Jan 7 · Behind GroundWerx · look 6 SPLIT POSTER: being good at your job should be enough ----------
POSTS["p4_split_good_enough.jpg"] = page("""
<div style="position:absolute;left:0;right:0;top:0;height:675px;background:#D9BF72"></div>
<div style="position:absolute;left:80px;top:84px;font:600 22px In;letter-spacing:.3em;color:#0B0B0B">WHAT WE BELIEVE</div>
<div style="position:absolute;left:80px;top:205px"><div class=os style="font-size:168px;color:#0B0B0B;line-height:.86">being good<br>at your job</div></div>
<div style="position:absolute;left:80px;top:735px"><div class=os style="font-size:168px;color:#D9BF72;line-height:.86">should be<br>enough.</div>
<div style="font:500 30px/1.5 In;color:#CFC9BA;margin-top:40px;width:900px">you do the work. we handle the rest, <b style="color:#F2EEE4">so the people looking for you can find you.</b></div></div>""",
"#0B0B0B", "dark")

# ---------- Fri Jan 8 · Money you're losing · look 10 iPHONE LOCK SCREEN (iphone3d): with a client when it rings (example salon) ----------
W = 470
MSG_ICON = """<svg viewBox="0 0 24 24" width="66%" height="66%"><path fill="#fff" d="M12 3.5c-5 0-9 3.3-9 7.4 0 2.4 1.4 4.5 3.5 5.9-.2 1.3-.9 2.6-2 3.5 2 0 3.7-.7 5-1.8.8.2 1.6.3 2.5.3 5 0 9-3.3 9-7.4S17 3.5 12 3.5z"/></svg>"""
def note(t, title, body, icon, w=W):
    s = w / 470
    return f"""<div style="margin:0 {int(14*s)}px {int(9*s)}px;padding:{int(14*s)}px {int(15*s)}px;border-radius:{int(22*s)}px;background:rgba(245,245,245,.74);backdrop-filter:blur(30px);display:flex;gap:{int(11*s)}px;align-items:center;{IOS}">
<div style="width:{int(38*s)}px;height:{int(38*s)}px;border-radius:{int(9*s)}px;background:linear-gradient(#5ff777,#28c840);display:flex;align-items:center;justify-content:center;flex:none">{icon}</div>
<div style="flex:1;min-width:0"><div style="display:flex;justify-content:space-between;font-size:{int(15.5*s)}px;color:#000"><b style="font-weight:600">{title}</b><span style="color:#5d5d62;font-size:{int(13.5*s)}px">{t}</span></div>
<div style="font-size:{int(15.5*s)}px;color:#000;margin-top:{int(1*s)}px;line-height:1.3">{body}</div></div></div>"""
lock = f"""<div style="position:absolute;inset:0;background:radial-gradient(circle at 20% 25%,#e9a3b8,transparent 55%),radial-gradient(circle at 85% 75%,#8a7fd6,transparent 55%),linear-gradient(170deg,#b86a8a,#5a3f7a 60%,#2f2a55)"></div>
{L.statusbar(W, '#fff', '', left=False)}
<div style="position:absolute;left:0;right:0;top:{int(W*.17)}px;text-align:center;color:#fff;{IOS}">
<div style="font-weight:600;font-size:{int(W*.047)}px;opacity:.92">Friday, January 8</div>
<div style="font-weight:700;font-size:{int(W*.235)}px;line-height:1;letter-spacing:-.03em;margin-top:{int(W*.005)}px;opacity:.95">2:14</div></div>
<div style="position:absolute;left:0;right:0;top:{int(W*.72)}px">
{note('2:13 PM', '(555) 010-4418', 'Yes please! Anything open Saturday morning?', MSG_ICON)}{note('2:12 PM', 'Missed Call', '(555) 010-4418', L.PHONE_ICON)}</div>
<div style="position:absolute;left:{int(W*.12)}px;right:{int(W*.12)}px;bottom:{int(W*.11)}px;display:flex;justify-content:space-between">
<div style="width:{int(W*.115)}px;height:{int(W*.115)}px;border-radius:50%;background:rgba(40,40,50,.45);display:flex;align-items:center;justify-content:center"><svg width="40%" viewBox="0 0 24 24"><path fill="#fff" d="M8 2h8v3.5l-2 3.5v11.5a1.5 1.5 0 0 1-1.5 1.5h-1A1.5 1.5 0 0 1 10 20.5V9L8 5.5z"/><circle cx="12" cy="13" r="1.3" fill="#3a3a48"/></svg></div>
<div style="width:{int(W*.115)}px;height:{int(W*.115)}px;border-radius:50%;background:rgba(40,40,50,.45);display:flex;align-items:center;justify-content:center"><svg width="45%" viewBox="0 0 24 24"><path fill="#fff" d="M4 7h3l2-2h6l2 2h3a1 1 0 0 1 1 1v11a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V8a1 1 0 0 1 1-1zm8 3a4 4 0 1 0 0 8 4 4 0 0 0 0-8z"/></svg></div></div>
<div style="position:absolute;left:50%;bottom:{int(W*.025)}px;width:{int(W*.3)}px;height:{int(W*.011)}px;margin-left:-{int(W*.15)}px;background:#fff;border-radius:9px"></div>"""
POSTS["p5_lockscreen_salon.jpg"] = page(f"""
<div style="position:absolute;inset:0;background:radial-gradient(ellipse 700px 600px at 80% 40%,rgba(186,153,65,.22),transparent 65%)"></div>
<div style="position:absolute;left:80px;top:110px;width:440px">
<div style="font:600 21px In;letter-spacing:.3em;color:var(--gold)">WITH A CLIENT</div>
<div class=os style="font-size:96px;color:var(--paper);margin-top:26px">mid-haircut<br>when the<br>phone<br><span style="color:var(--gold2)">rings?</span></div>
<div style="font:400 29px/1.5 In;color:#CFC9BA;margin-top:36px">with missed-call text-back, they get a text within a minute. <b style="color:#F2EEE4">they write back. you answer when your hands are free.</b></div></div>
<div style="position:absolute;inset:0;perspective:2000px;perspective-origin:70% 40%;transform-style:preserve-3d">
{L.iphone3d(lock, W, "left:560px;top:170px;transform:rotateY(-16deg) rotateX(4deg) rotateZ(3deg)")}</div>""",
"#0B0B0B", "dark", "example phone")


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
