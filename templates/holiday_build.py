"""(SUPERSEDED by holiday_v2.py for pricing; kept for helpers.) Holiday posts, Dec 21, 2026 - Jan 1, 2027. Christmas set (pine/cranberry/cream) + New Year set (navy/gold).
Deal: custom 10-15 page website $450 (regular $650), first month included, then $97/month. Ends DEAL_END.
Full package: website build & maintenance, Google Business Profile optimization, automated review follow-up,
missed-call text-back: $300/month, month to month (per Tyler, Dec 20).
Usage: python3 templates/holiday_build.py [file.jpg ...] -> images/2026-12-holiday/
"""
import asyncio, pathlib, sys
from playwright.async_api import async_playwright
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "templates"))
_argv = sys.argv; sys.argv = [_argv[0], "__import_only__"]
import looks_library as L
sys.argv = _argv

DEAL_END = "Dec 31"
OUT = ROOT / "images/2026-12-holiday"; OUT.mkdir(parents=True, exist_ok=True)
TMP = ROOT / "templates/_tmp_holiday"; TMP.mkdir(exist_ok=True)
PINE, PINE2, RED, CREAM, GOLD, GOLD2, NAVY = "#183A2C", "#0F2A1F", "#A3242E", "#F6F0E3", "#C9A24D", "#E6CC85", "#0E1A2E"
CSS = L.CSS + """
.h{font-family:In;font-weight:700;letter-spacing:-.04em;line-height:.98}
.serif{font-family:CG;font-weight:700;line-height:.95}
.hand{font-family:Hw;font-weight:700}
.lab{font:700 20px In;letter-spacing:.24em;text-transform:uppercase}
"""
def pg(inner, bg, logo="light"):
    lg = f'<img class="logo l" src="{L.LOGO}">' if logo == "light" else (f'<img class=logo src="{L.LOGO_INK}">' if logo == "ink" else "")
    return f"""<!doctype html><html><head><meta charset=utf-8><style>{CSS}</style></head>
<body><div class=pg style="background:{bg}">{inner}{lg}</div></body></html>"""

def flake(x, y, s, op=.5, c="#fff"):
    arms = "".join(f'<line x1="0" y1="0" x2="0" y2="-10" transform="rotate({a})"/><line x1="0" y1="-6" x2="3" y2="-9" transform="rotate({a})"/><line x1="0" y1="-6" x2="-3" y2="-9" transform="rotate({a})"/>' for a in range(0, 360, 60))
    return f'<svg style="position:absolute;left:{x}px;top:{y}px;opacity:{op}" width="{s}" height="{s}" viewBox="-12 -12 24 24"><g stroke="{c}" stroke-width="1.6" stroke-linecap="round" fill="none">{arms}</g></svg>'
SNOW = "".join(flake(x, y, s, o) for x, y, s, o in [(60, 60, 34, .35), (930, 90, 44, .3), (820, 300, 26, .25), (40, 520, 28, .2), (980, 640, 30, .22), (520, 40, 22, .25), (560, 620, 24, .18)])
def hat(x, y, w, rot=-14):
    h = int(w * .9)
    return f"""<svg style="position:absolute;left:{x}px;top:{y}px;transform:rotate({rot}deg);filter:drop-shadow(0 8px 10px rgba(0,0,0,.25))" width="{w}" height="{h}" viewBox="0 0 100 90">
<path d="M14 66 C 22 30, 48 6, 78 14 C 90 18, 92 34, 86 44 C 80 30, 70 26, 62 30 C 70 42, 76 54, 80 66 Z" fill="{RED}"/>
<path d="M62 30 C 70 42, 76 54, 80 66 L 70 66 C 66 52, 60 40, 52 32 Z" fill="#7d1a22" opacity=".45"/>
<rect x="6" y="62" width="82" height="18" rx="9" fill="#fff"/><circle cx="88" cy="46" r="9" fill="#fff"/></svg>"""
def bow(cx, cy, s=1, c=RED):
    return f"""<svg style="position:absolute;left:{cx-int(110*s)}px;top:{cy-int(70*s)}px;filter:drop-shadow(0 10px 14px rgba(0,0,0,.3))" width="{int(220*s)}" height="{int(150*s)}" viewBox="0 0 220 150">
<path d="M110 70 C 70 10, 10 20, 20 60 C 28 92, 80 86, 110 70 Z" fill="{c}"/><path d="M110 70 C 150 10, 210 20, 200 60 C 192 92, 140 86, 110 70 Z" fill="{c}"/>
<path d="M104 74 L 70 140 L 88 132 L 96 148 L 110 80 Z" fill="{c}"/><path d="M116 74 L 150 140 L 132 132 L 124 148 L 110 80 Z" fill="{c}"/>
<path d="M110 70 C 80 40, 40 36, 36 58" stroke="#00000033" stroke-width="4" fill="none"/><path d="M110 70 C 140 40, 180 36, 184 58" stroke="#00000033" stroke-width="4" fill="none"/>
<rect x="96" y="56" width="28" height="30" rx="8" fill="{c}" stroke="#00000040" stroke-width="2"/></svg>"""
def lights(y=0, n=11):
    xs = [40 + i * 100 for i in range(n)]; cols = [RED, GOLD2, "#3f8f5c", "#e9e2d0", RED, GOLD2, "#3f8f5c", "#e9e2d0", RED, GOLD2, "#3f8f5c"]
    wire = " ".join(f"Q {x+50} {y+60} {x+100} {y+20}" for x in xs[:-1])
    bulbs = "".join(f'<g transform="translate({x+50},{y+40}) rotate({(-1)**i*12})"><rect x="-6" y="-6" width="12" height="10" rx="2" fill="#3a3a3a"/><ellipse cx="0" cy="14" rx="10" ry="15" fill="{c}"/><ellipse cx="-3" cy="9" rx="3" ry="5" fill="#fff" opacity=".5"/></g>' for i, (x, c) in enumerate(zip(xs, cols)))
    return f'<svg style="position:absolute;left:0;top:0" width="1080" height="{y+120}"><path d="M {xs[0]} {y+20} {wire}" stroke="#2b2b2b" stroke-width="3" fill="none"/>{bulbs}</svg>'
def confetti(seed=7, n=70, cols=(GOLD2, GOLD, "#ffffff", "#f3e3b0")):
    import random; r = random.Random(seed); out = []
    for _ in range(n):
        x, y, w, rot = r.randint(0, 1060), r.randint(0, 1330), r.choice([6, 8, 10, 14]), r.randint(0, 180)
        out.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{max(4,w//2)}px;background:{r.choice(cols)};opacity:{r.choice([.35,.5,.7])};transform:rotate({rot}deg);border-radius:2px"></div>')
    return "".join(out)
def foot(cta="send us a message to claim it", url=True, c=CREAM, c2=GOLD2):
    u = f'<div style="display:flex;align-items:center;gap:14px;margin-top:10px"><svg width="34" height="34" viewBox="0 0 24 24"><path d="M4 12h14M13 6l6 6-6 6" fill="none" stroke="{c2}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg><span style="font:700 36px In;letter-spacing:-.01em;color:{c2}">groundwerxdigital.com/learn-more</span></div>' if url else ""
    return f'<div style="position:absolute;left:80px;right:80px;bottom:150px"><div style="font:600 30px In;color:{c}">{cta}</div>{u}</div>'
def strike(sz, c="#9fb5a8"):
    return f'<span style="font:600 {sz}px In;color:{c};text-decoration:line-through;text-decoration-thickness:{max(3,sz//12)}px;text-decoration-color:{RED}">$650</span>'
def save(bg=RED, c="#fff"):
    return f'<span style="display:inline-block;background:{bg};color:{c};font:700 23px In;letter-spacing:.04em;padding:10px 18px;border-radius:999px;text-transform:uppercase;white-space:nowrap">save $200 &middot; over 30% off</span>'
TERMS = f"custom 10&ndash;15 page website &middot; first month included, then $97/month &middot; ends {DEAL_END}"
PKG = ["website build &amp; maintenance", "Google Business Profile optimization", "automated review follow-up", "missed-call text-back"]

P = {}

# ---------- 1. Mon Dec 21: the wrapped present: our gift, $450 website ----------
P["h1_gift_450.jpg"] = pg(f"""{SNOW}
<div style="position:absolute;left:930px;top:0;bottom:0;width:70px;background:linear-gradient(90deg,#8a1c25,{RED} 30%,#c23a44 50%,{RED} 70%,#8a1c25)"></div>
{bow(965, 150, 1.05)}
<div style="position:absolute;left:80px;top:96px;width:520px">
<div class=lab style="color:{GOLD2}">our christmas gift</div>
<div class=serif style="font-size:104px;color:{CREAM};margin-top:26px">a custom website for</div>
<div class=h style="font-size:190px;color:{GOLD2};line-height:.8;margin-top:20px">$450</div>
<div style="display:flex;align-items:center;gap:20px;margin-top:22px">{strike(52)}{save()}</div></div>
<div style="position:absolute;left:640px;top:300px;width:250px;height:330px;transform:rotate(-6deg);transform-origin:50% 0">
<svg style="position:absolute;left:115px;top:-120px" width="30" height="130"><path d="M15 0 C 5 40, 25 80, 15 130" stroke="{CREAM}" stroke-width="2.5" fill="none"/></svg>
<div style="position:absolute;inset:0;background:{CREAM};clip-path:polygon(25% 0,75% 0,100% 16%,100% 100%,0 100%,0 16%);padding:80px 26px 20px;box-shadow:0 10px 30px rgba(0,0,0,.35)">
<div style="position:absolute;left:50%;top:26px;width:24px;height:24px;margin-left:-12px;border-radius:50%;background:{PINE2}"></div>
<div class=hand style="font-size:40px;color:#2a2a2a;line-height:1.15">To: local<br>businesses</div>
<div class=hand style="font-size:40px;color:{RED};line-height:1.15;margin-top:18px">From:<br>Tyler &amp; Cade</div></div></div>
<div style="position:absolute;left:80px;right:80px;top:720px;font:500 28px/1.45 In;color:#cfdcd3;right:200px">{TERMS}</div>
<div style="position:absolute;left:80px;right:200px;top:830px;font:500 32px/1.45 In;color:{CREAM}">start 2027 with a website you&rsquo;re proud to share. built for you, hosting and support handled, checked with you before it goes live.</div>
{foot()}""", f"radial-gradient(ellipse 900px 800px at 30% 30%,#22503d,{PINE} 55%,{PINE2})")

# ---------- 2. Tue Dec 22: the whole package, wrapped up: $300/month (santa hat on the price) ----------
orn = lambda t, c: f'<div style="display:flex;align-items:center;gap:22px;margin-bottom:22px"><svg width="54" height="62" viewBox="0 0 54 62"><rect x="20" y="0" width="14" height="10" rx="2" fill="{GOLD}"/><circle cx="27" cy="35" r="24" fill="{c}"/><ellipse cx="19" cy="27" rx="6" ry="9" fill="#fff" opacity=".35"/></svg><span style="font:600 36px In;letter-spacing:-.01em;color:#1d1d1d">{t}</span></div>'
P["h2_package_300.jpg"] = pg(f"""{lights(0)}
<div style="position:absolute;left:80px;top:190px">
<div class=lab style="color:{RED}">the whole package, wrapped up</div>
<div class=serif style="font-size:96px;color:{PINE};margin-top:24px">everything handled<br>for one price.</div>
<div style="font:500 30px In;color:#3b3b3b;margin-top:20px">two brothers do it all. you just run your business.</div></div>
<div style="position:absolute;left:80px;top:540px">{"".join(orn(t, c) for t, c in zip(PKG, [RED, PINE, GOLD, RED]))}</div>
<div style="position:absolute;right:80px;top:930px;text-align:right">
{hat(-34, -74, 130)}
<div class=h style="font-size:150px;color:{PINE};line-height:.85">$300</div><div style="font:600 32px In;color:#4a4a4a;margin-top:8px">per month &middot; month to month</div></div>
<div style="position:absolute;left:80px;top:950px;width:420px;font:500 30px/1.45 In;color:#3b3b3b">no long contract. cancel whenever. <b style="color:{RED}">send us a message to get started.</b></div>""",
f"linear-gradient(180deg,#FBF7EE,{CREAM})", "ink")

# ---------- 3. Wed Dec 23: a note from the brothers (holiday card) ----------
P["h3_note_brothers.jpg"] = pg(f"""{SNOW}
<div style="position:absolute;left:110px;right:110px;top:110px;bottom:200px;background:{CREAM};border-radius:10px;transform:rotate(-1.5deg);box-shadow:0 30px 60px rgba(0,0,0,.4);padding:70px 70px 0">
<div style="position:absolute;left:24px;right:24px;top:24px;bottom:24px;border:2px solid {GOLD};border-radius:6px"></div>
{hat(640, -60, 150, 12)}
<div class=lab style="color:{RED}">a note from the brothers</div>
<div class=serif style="font-size:78px;color:{PINE};margin-top:22px">merry christmas.</div>
<div class=hand style="font-size:46px;line-height:1.25;color:#2a2a2a;margin-top:30px">To every business owner who trusted two brothers with their website this year: thank you. It means more than you know.<br><br>And if a new website is on your list for 2027, we&rsquo;re paying it forward: $450 <s style="text-decoration-color:#A3242E">$650</s> through {DEAL_END}.</div>
<div class=hand style="font-size:60px;color:{RED};margin-top:24px">&ndash; Tyler &amp; Cade</div>
<div style="position:absolute;left:70px;right:70px;bottom:70px;border-top:2px dashed #d9cfb8;padding-top:30px;display:flex;align-items:center;gap:22px">{save()}<span style="font:600 26px In;color:{PINE};white-space:nowrap">message us to claim it</span></div></div>
<div style="position:absolute;right:80px;bottom:88px;font:600 26px In;color:{GOLD2}">details: groundwerxdigital.com/learn-more</div>""",
f"radial-gradient(ellipse 900px 800px at 50% 30%,#b8323c,{RED} 50%,#7d1a22)")

# ---------- 4. Thu Dec 24: checking it twice (website checklist on a scroll-like list) ----------
chk = ["works great on a phone", "shows your real work", "easy to call or message you", "hosting &amp; support handled", f"$450 <s style='text-decoration-color:#A3242E;color:#8a8a8a'>$650</s> through {DEAL_END}"]
rows = "".join(f'<div style="display:flex;align-items:center;gap:22px;padding:16px 0;border-bottom:2px dashed #d9cfb8"><span class=hand style="font-size:54px;color:{RED};width:40px;line-height:.6">&#10003;</span><span class=hand style="font-size:{50 if i==4 else 44}px;color:{RED if i==4 else "#2a2a2a"}">{t}</span></div>' for i, t in enumerate(chk))
P["h4_checking_twice.jpg"] = pg(f"""{SNOW}
<div style="position:absolute;left:80px;top:90px"><div class=lab style="color:{GOLD2}">christmas eve</div>
<div class=serif style="font-size:110px;color:{CREAM};margin-top:20px">checking it twice.</div></div>
<div style="position:absolute;left:120px;right:120px;top:350px;background:{CREAM};border-radius:8px;padding:40px 54px 40px;transform:rotate(1.2deg);box-shadow:0 30px 60px rgba(0,0,0,.4)">
<div class=serif style="font-size:58px;color:{PINE}">your new website:</div>{rows}</div>
{foot("custom 10&ndash;15 pages &middot; then $97/month &middot; message us to claim it")}""",
f"radial-gradient(ellipse 900px 800px at 30% 30%,#22503d,{PINE} 55%,{PINE2})")

# ---------- 5. Fri Dec 25: Merry Christmas card (no pitch) ----------
P["h5_merry_christmas.jpg"] = pg(f"""{SNOW}{flake(470, 230, 140, .9, GOLD2)}
<div style="position:absolute;left:0;right:0;top:430px;text-align:center">
<div class=serif style="font-size:150px;color:{CREAM}">merry<br>christmas.</div>
<div style="width:120px;height:3px;background:{GOLD};margin:44px auto 40px"></div>
<div style="font:500 32px/1.5 In;color:#cfdcd3">to every business owner, crew and client:<br>thank you for a great year.</div>
<div class=hand style="font-size:60px;color:{GOLD2};margin-top:34px">&ndash; Tyler &amp; Cade</div></div>""",
f"radial-gradient(ellipse 900px 800px at 50% 35%,#22503d,{PINE} 55%,{PINE2})")

# ---------- 6. Mon Dec 28: still time (tear-off calendar, Dec 31) ----------
P["h6_still_time.jpg"] = pg(f"""{SNOW}
<div style="position:absolute;left:80px;top:96px;width:520px"><div class=lab style="color:{GOLD2}">the holiday deal</div>
<div class=serif style="font-size:104px;color:{CREAM};margin-top:24px">there&rsquo;s still time.</div>
<div style="font:500 30px In;color:#cfdcd3;margin-top:30px">a custom website for</div>
<div style="display:flex;align-items:flex-end;gap:18px;margin-top:8px"><div class=h style="font-size:130px;color:{GOLD2};line-height:.82">$450</div>{strike(44)}</div>
<div style="margin-top:20px">{save()}</div></div>
<div style="position:absolute;left:640px;top:150px;width:340px;height:420px;background:#fff;border-radius:14px;box-shadow:0 30px 60px rgba(0,0,0,.45);overflow:hidden;transform:rotate(4deg)">
<div style="height:110px;background:{RED};display:flex;align-items:center;justify-content:center;font:700 54px In;letter-spacing:.12em;color:#fff">DEC</div>
<div class=h style="font-size:220px;color:#1d1d1d;text-align:center;margin-top:30px">31</div>
<div style="position:absolute;left:0;right:0;top:110px;height:14px;background:repeating-linear-gradient(90deg,#fff 0 10px,#e6e6e6 10px 20px)"></div></div>
{hat(830, 70, 140, 16)}
<div style="position:absolute;left:80px;right:80px;top:720px;font:500 28px/1.45 In;color:#cfdcd3">{TERMS}</div>
<div style="position:absolute;left:80px;right:80px;top:820px;font:500 32px/1.45 In;color:{CREAM}">walk into the new year with a website that works as hard as you do.</div>
{foot()}""", f"radial-gradient(ellipse 900px 800px at 30% 30%,#22503d,{PINE} 55%,{PINE2})")

# ---------- 7. Tue Dec 29: new year, everything handled ($300/month) ----------
P["h7_newyear_package.jpg"] = pg(f"""{confetti(3)}
<div style="position:absolute;left:80px;top:96px"><div class=lab style="color:{GOLD2}">new year&rsquo;s resolution</div>
<div class=serif style="font-size:104px;color:#fff;margin-top:24px">stop doing your<br><span style="color:{GOLD2}">own marketing.</span></div>
<div style="font:500 30px In;color:#c9d1de;margin-top:22px">be ready before the busy season. we handle all of it:</div></div>
<div style="position:absolute;left:80px;right:80px;top:540px">{"".join(f'<div style="display:flex;align-items:center;gap:22px;padding:18px 0;border-bottom:1.5px solid rgba(230,204,133,.3)"><span style="width:16px;height:16px;border-radius:50%;background:{GOLD2}"></span><span style="font:600 36px In;color:#fff">{t}</span></div>' for t in PKG)}</div>
<div style="position:absolute;left:80px;top:930px;display:flex;align-items:flex-end;gap:24px">
<div class=h style="font-size:140px;color:{GOLD2};line-height:.82">$300</div><div style="font:600 30px/1.35 In;color:#c9d1de">per month<br>month to month</div></div>
<div style="position:absolute;right:80px;bottom:88px;font:600 28px In;color:#fff">send us a message to get started.</div>""",
f"radial-gradient(ellipse 900px 800px at 70% 20%,#1d3150,{NAVY} 60%,#080f1c)")

# ---------- 8. Thu Dec 31: last day, ends at midnight (clock) ----------
ticks = "".join(f'<line x1="0" y1="-118" x2="0" y2="{-100 if i%3==0 else -108}" stroke="#1d1d1d" stroke-width="{5 if i%3==0 else 2}" transform="rotate({i*30})"/>' for i in range(12))
P["h8_last_day.jpg"] = pg(f"""{confetti(9, 50)}
<div style="position:absolute;left:80px;top:96px;width:560px"><div class=lab style="color:{GOLD2}">new year&rsquo;s eve</div>
<div class=serif style="font-size:110px;color:#fff;margin-top:24px">last day for <span style="color:{GOLD2}">$450.</span></div>
<div style="display:flex;align-items:center;gap:20px;margin-top:22px">{strike(46, "#8f9bb0")}{save()}</div>
<div style="font:500 30px/1.45 In;color:#c9d1de;margin-top:26px">walk into 2027 ready, with a website that works as hard as you do. the deal ends at midnight.</div></div>
<svg style="position:absolute;left:660px;top:160px;filter:drop-shadow(0 30px 40px rgba(0,0,0,.5))" width="340" height="340" viewBox="-130 -130 260 260">
<circle r="128" fill="{GOLD}"/><circle r="116" fill="#FBF7EE"/>{ticks}
<line x1="0" y1="0" x2="0" y2="-70" stroke="#1d1d1d" stroke-width="9" stroke-linecap="round"/>
<line x1="0" y1="0" x2="-8" y2="-98" stroke="#1d1d1d" stroke-width="5" stroke-linecap="round"/><circle r="8" fill="{RED}"/></svg>
<div style="position:absolute;left:80px;right:80px;top:800px;font:500 28px/1.45 In;color:#c9d1de">custom 10&ndash;15 page website &middot; first month included, then $97/month</div>
{foot("send us a message today to claim it", c="#fff")}""",
f"radial-gradient(ellipse 900px 800px at 70% 20%,#1d3150,{NAVY} 60%,#080f1c)")

# ---------- 9. Fri Jan 1: Happy New Year card (no pitch) ----------
P["h9_happy_new_year.jpg"] = pg(f"""{confetti(21, 110)}
<div style="position:absolute;left:0;right:0;top:360px;text-align:center">
<div class=lab style="color:{GOLD2}">happy new year</div>
<div class=h style="font-size:300px;color:{GOLD2};line-height:.85;margin-top:30px">2027</div>
<div style="font:500 34px/1.5 In;color:#c9d1de;margin-top:50px">here&rsquo;s to a year of full schedules<br>and phones that keep ringing.</div>
<div class=hand style="font-size:60px;color:#fff;margin-top:34px">&ndash; Tyler &amp; Cade</div></div>""",
f"radial-gradient(ellipse 900px 800px at 50% 35%,#1d3150,{NAVY} 60%,#080f1c)")

async def main():
    only = sys.argv[1:]
    async with async_playwright() as p:
        b = await p.chromium.launch(); page = await b.new_page(viewport={"width": 1080, "height": 1350})
        for name, html in P.items():
            if only and name not in only: continue
            f = TMP / (name[:-4] + ".html"); f.write_text(html)
            await page.goto(f.as_uri()); await page.evaluate("document.fonts.ready"); await page.wait_for_timeout(300)
            png = TMP / (name[:-4] + ".png"); await page.screenshot(path=str(png))
            Image.open(png).convert("RGB").save(OUT / name, quality=86); print("wrote", name)
        await b.close()
if __name__ == "__main__":
    asyncio.run(main())
