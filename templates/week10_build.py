"""Render GroundWerx posts for the week of Dec 7 - 11, 2026.
Usage: python3 templates/week10_build.py [file.jpg ...]
Outputs 1080x1350 JPGs to images/2026-12-w2/.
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

OUT = ROOT / "images/2026-12-w2"; OUT.mkdir(parents=True, exist_ok=True)
TMP = ROOT / "templates/_tmp_w10"; TMP.mkdir(exist_ok=True)
POSTS = {}

# ---------- Mon Dec 7 · Money you're losing · look 1 CAUTION TAPE: wrong main category on your Google profile ----------
def crow(label, val, strike=False):
    v = f'<span style="color:#8d8676;text-decoration:line-through;text-decoration-thickness:3px">{val}</span>' if strike else f'<span style="color:#D9BF72">{val}</span>'
    return f"""<div style="display:flex;align-items:center;gap:26px;padding:22px 26px;border:2px solid rgba(217,191,114,.55)">
<div style="font:600 20px In;letter-spacing:.22em;color:#a8a293;width:250px;flex:none">{label}</div>
<div style="font:600 38px In">{v}</div></div>"""
POSTS["p1_caution_category.jpg"] = page(L.tape(95, -7, "CAUTION") + L.tape(165, 6, "CAUTION") + f"""
<div style="position:absolute;left:80px;right:80px;top:345px">
<div style="font:600 24px In;letter-spacing:.3em;color:var(--gold);text-transform:uppercase">quick check &middot; google profile</div>
<div class=os style="font-size:128px;color:var(--paper);margin-top:24px">wrong<br>category<br><span style="color:var(--gold2)">on google?</span></div>
<div style="margin-top:44px;display:flex;flex-direction:column;gap:14px">
{crow("YOUR PROFILE SAYS", "General contractor", True)}{crow("THEY SEARCH", "roofer near me")}</div>
<div style="font:400 29px/1.5 In;color:#CFC9BA;margin-top:36px">google matches your main category to what people search.
<b style="color:var(--paper)">not sure what yours says? send us a message with your business name.</b></div>
</div>""", "radial-gradient(ellipse at 50% 45%,#1d1a12,#0B0B0B 70%)", "dark")

# ---------- Tue Dec 8 · Offers · look 6 SPLIT POSTER: referral program ----------
POSTS["p2_split_referral.jpg"] = page("""
<div style="position:absolute;left:0;right:0;top:0;height:675px;background:#D9BF72"></div>
<div style="position:absolute;right:80px;top:84px;font:600 22px In;letter-spacing:.3em;color:#0B0B0B">REFERRAL PROGRAM</div>
<div style="position:absolute;left:80px;right:80px;bottom:715px"><div class=os style="font-size:150px;color:#0B0B0B;line-height:.86">know a<br>contractor?</div></div>
<div style="position:absolute;left:80px;right:80px;top:712px">
<div class=os style="font-size:130px;color:#D9BF72;line-height:.86">$100<br>for you.</div>
<div style="font:500 34px/1.4 In;color:#F2EEE4;margin-top:30px">they get their first month free.</div>
<div style="font:400 27px/1.5 In;color:#a8a293;margin-top:10px">already a client? take a free month instead.<br>refer as many as you want.</div>
<div style="font:600 29px In;color:#D9BF72;margin-top:20px">send us a message with their name.</div></div>""",
"#0B0B0B", "dark")

# ---------- Wed Dec 9 · Quick wins · look 5 BLUEPRINT carousel (6): who has the keys to your business online? ----------
GRID = '<div style="position:absolute;inset:0;background-image:linear-gradient(rgba(186,153,65,.09) 1px,transparent 1px),linear-gradient(90deg,rgba(186,153,65,.09) 1px,transparent 1px),linear-gradient(rgba(186,153,65,.2) 1.5px,transparent 1.5px),linear-gradient(90deg,rgba(186,153,65,.2) 1.5px,transparent 1.5px);background-size:30px 30px,30px 30px,150px 150px,150px 150px"></div>'
def tblock(n):
    return f"""<div class=mo style="position:absolute;right:80px;bottom:62px;width:410px;border:2px solid rgba(217,191,114,.7);font-size:17px;color:#CFC9BA;background:#0d0d0b">
<div style="display:flex;border-bottom:1.5px solid rgba(217,191,114,.5)"><div style="padding:10px 14px;flex:1;border-right:1.5px solid rgba(217,191,114,.5)">PROJECT<br><b style="color:#E8DDB8">YOUR BUSINESS ONLINE</b></div><div style="padding:10px 14px">SHEET<br><b style="color:#E8DDB8">{n} / 6</b></div></div>
<div style="padding:10px 14px">DRAWN BY <b style="color:#E8DDB8">GROUNDWERX DIGITAL</b></div></div>"""
KEY = lambda sz, op=1: f'<svg width="{sz}" height="{sz//2}" viewBox="0 0 120 60" style="opacity:{op}"><circle cx="28" cy="30" r="20" fill="none" stroke="#D9BF72" stroke-width="5"/><circle cx="28" cy="30" r="7" fill="none" stroke="#D9BF72" stroke-width="4"/><path d="M48 30H114M98 30v14M86 30v10M108 30v10" stroke="#D9BF72" stroke-width="5" fill="none" stroke-linecap="square"/></svg>'
def bp(n, inner):
    return page(f"""{GRID}
<div class=mo style="position:absolute;left:80px;top:96px;font-size:22px;color:var(--gold);letter-spacing:.2em">SHEET K-{n} &middot; WHO HAS THE KEYS</div>
{inner}{tblock(n)}""", "#0d0d0b", "dark")
bx = lambda x, y, w, t, hi=False: f'<div class=mo style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:92px;border:2.5px solid {"#D9BF72" if hi else "rgba(217,191,114,.7)"};background:{"rgba(217,191,114,.14)" if hi else "#0d0d0b"};display:flex;align-items:center;justify-content:center;font-size:23px;font-weight:700;color:#E8DDB8;letter-spacing:.04em;text-align:center">{t}</div>'
items = ["DOMAIN", "WEBSITE", "GOOGLE<br>PROFILE", "FACEBOOK<br>PAGE"]
xs = [80, 312, 544, 776]
lns = "".join(f'<line x1="540" y1="660" x2="{x+112}" y2="660" stroke="#BA9941" stroke-width="2.5"/><line x1="{x+112}" y1="660" x2="{x+112}" y2="710" stroke="#BA9941" stroke-width="2.5"/>' for x in xs)
POSTS["p3_blueprint_1.jpg"] = bp(1, f"""
<div style="position:absolute;left:80px;top:150px"><div class=os style="font-size:124px;color:var(--paper)">who has<br><span style="color:var(--gold2)">the keys?</span></div></div>
<div style="position:absolute;right:80px;top:190px">{KEY(260)}</div>
<svg width=1080 height=1350 style="position:absolute;left:0;top:0"><line x1="540" y1="612" x2="540" y2="660" stroke="#BA9941" stroke-width="2.5"/>{lns}</svg>
{bx(380, 520, 320, "YOUR BUSINESS", True)}{"".join(bx(x, 710, 224, t) for x, t in zip(xs, items))}
<div class=mo style="position:absolute;left:80px;right:80px;top:870px;font-size:27px;line-height:1.7;color:#CFC9BA">
4 logins every owner should have<br>in their own name.<br>
<span style="color:#8d8676">// swipe &rarr;</span></div>""")

notes = [
    ("01", "your domain<br>name.", "yourbusiness.com: the address<br>for your website and email.",
     "registered to you, with<br>a login you can get into.",
     "if it lapses or sits in someone<br>else's account, your site and<br>email can go with it."),
    ("02", "your<br>website.", "the site itself, and where<br>it's hosted.",
     "you have a login, or know<br>exactly who does.",
     "if the person who built it<br>disappears, every change<br>gets stuck."),
    ("03", "your google<br>profile.", "your listing on google<br>search and maps.",
     "you're the owner. anyone<br>helping you is added<br>as a manager.",
     "the owner decides who<br>else gets access."),
    ("04", "your facebook<br>page.", "your business page.",
     "you have full control<br>of it.",
     "if the only admin is an old<br>employee, getting it back<br>is a headache."),
]
def note(lbl, t):
    return f'<div style="display:flex;gap:28px;padding:20px 0;border-top:1.5px dashed rgba(217,191,114,.45)"><div style="width:170px;flex:none;color:var(--gold2);font-weight:700">{lbl}</div><div>{t}</div></div>'
for i, (n, title, what, should, why) in enumerate(notes):
    POSTS[f"p3_blueprint_{i+2}.jpg"] = bp(i + 2, f"""
<div style="position:absolute;left:80px;top:150px;display:flex;align-items:flex-start;gap:34px">
<div class=os style="font-size:150px;color:var(--gold2);line-height:.8">{n}</div>
<div class=os style="font-size:108px;color:var(--paper)">{title}</div></div>
<div class=mo style="position:absolute;left:80px;right:80px;top:500px;font-size:27px;line-height:1.5;color:#CFC9BA">
{note("WHAT", what)}{note("SHOULD BE", should)}{note("WHY", why)}
<div style="border-top:1.5px dashed rgba(217,191,114,.45)"></div></div>""")

POSTS["p3_blueprint_6.jpg"] = bp(6, f"""
<div style="position:absolute;left:80px;top:150px"><div class=os style="font-size:150px;color:var(--paper)">missing<br><span style="color:var(--gold2)">a key?</span></div></div>
<div style="position:absolute;right:80px;top:200px">{KEY(260)}</div>
<div style="position:absolute;left:80px;right:80px;top:560px">
<div style="font:700 66px/1.06 CG;color:var(--paper)">send us a message.<br><i style="color:var(--gold2)">we&rsquo;ll help you figure out who has it.</i></div>
<div class=mo style="font-size:26px;line-height:1.6;color:#CFC9BA;margin-top:44px">domain &middot; website &middot; google profile &middot; facebook page<br><b style="color:#E8DDB8">that&rsquo;s where we come in.</b></div></div>""")

# ---------- Thu Dec 10 · Behind GroundWerx · look 11 3D iPHONE Messages: need a change? you talk to one of us ----------
W2 = 540; s2 = W2 / 390
bubble = L.bubble
msgs = f"""<div style="position:absolute;inset:0;background:#fff"></div>
{L.statusbar(W2, '#000', '2:31')}
<div style="position:absolute;left:0;right:0;top:{int(W2*.12)}px;height:{int(98*s2)}px;background:rgba(246,246,246,.94);border-bottom:1px solid #d8d8dc;{IOS}">
<div style="position:absolute;left:{int(10*s2)}px;top:{int(16*s2)}px;color:#007AFF;font-size:{int(30*s2)}px;font-weight:400">&#8249;</div>
<div style="position:absolute;left:0;right:0;top:{int(8*s2)}px;text-align:center">
<div style="width:{int(52*s2)}px;height:{int(52*s2)}px;border-radius:50%;margin:0 auto;background:linear-gradient(#a5a9b3,#858a96);color:#fff;font-weight:600;font-size:{int(21*s2)}px;display:flex;align-items:center;justify-content:center">T</div>
<div style="font-size:{int(12*s2)}px;color:#000;margin-top:{int(5*s2)}px">Tyler GroundWerx &#8250;</div></div></div>
<div style="position:absolute;left:0;right:0;top:{int(W2*.12)+int(112*s2)}px">
<div style="text-align:center;font-size:{int(11.5*s2)}px;color:#8a8a8e;margin-bottom:{int(8*s2)}px;{IOS}"><b style="font-weight:600">Text Message</b><br>Today 9:14 AM</div>
{bubble("Hey Tyler, we started doing gutter guards.", True, s2, False)}
{bubble("Can you add that to our stuff?", True, s2)}
<div style="height:{int(8*s2)}px"></div>
{bubble("Yep, we'll add it to your Google profile and your website.", False, s2)}
<div style="text-align:center;font-size:{int(11.5*s2)}px;color:#8a8a8e;margin:{int(12*s2)}px 0 {int(8*s2)}px;{IOS}">2:30 PM</div>
{bubble("All set. Gutter guards are up on both.", False, s2)}
<div style="height:{int(8*s2)}px"></div>
{bubble("Perfect, thanks!", True, s2)}
<div style="text-align:right;font-size:{int(11*s2)}px;color:#8a8a8e;margin:{int(3*s2)}px {int(16*s2)}px 0;{IOS}">Delivered</div></div>
<div style="position:absolute;left:0;right:0;bottom:0;height:{int(90*s2)}px;background:#fff;display:flex;align-items:flex-start;gap:{int(9*s2)}px;padding:{int(8*s2)}px {int(12*s2)}px;{IOS}">
<div style="width:{int(34*s2)}px;height:{int(34*s2)}px;border-radius:50%;background:#e9e9eb;color:#7c7c80;font-size:{int(24*s2)}px;display:flex;align-items:center;justify-content:center">+</div>
<div style="flex:1;height:{int(34*s2)}px;border:1px solid #c8c8cc;border-radius:{int(18*s2)}px;color:#a0a0a5;font-size:{int(16*s2)}px;display:flex;align-items:center;padding-left:{int(12*s2)}px">Text Message &middot; SMS</div></div>"""
POSTS["p4_iphone_one_of_us.jpg"] = page(f"""
<div style="position:absolute;inset:0;background:linear-gradient(160deg,#D9BF72,#BA9941 70%)"></div>
<div style="position:absolute;left:80px;top:100px;width:920px">
<div style="font:600 21px In;letter-spacing:.3em;color:#2a2416">HOW WE WORK</div>
<div style="font:700 92px/0.98 CG;color:#0B0B0B;margin-top:22px">need something changed?<br><i>you talk to one of us.</i></div></div>
<div style="position:absolute;left:80px;top:480px;width:360px;font:500 30px/1.45 In;color:#1d1a12">no tickets.<br>no account manager.<br>no dashboard to log into.<br><br><b style="color:#0B0B0B">you reach Tyler or Cade, and we handle it.</b></div>
<div style="position:absolute;left:80px;top:1010px;font:600 18px In;letter-spacing:.24em;color:#2a2416">EXAMPLE TEXTS</div>
<div style="position:absolute;inset:0;perspective:2000px;perspective-origin:30% 40%;transform-style:preserve-3d">
{L.iphone3d(msgs, W2, "left:500px;top:460px;transform:translateZ(-210px) rotateY(-24deg) rotateX(5deg) rotateZ(3deg)", depth=38)}</div>""",
"#BA9941", "ink")

# ---------- Fri Dec 11 · From Tyler · CLASSIC quote card (dark) ----------
POSTS["p5_quote_tyler_dark.jpg"] = page("""
<div style="position:absolute;inset:0;background:radial-gradient(ellipse 900px 700px at 85% -10%,rgba(186,153,65,.14),transparent 60%)"></div>
<div style="position:absolute;inset:36px;border:1.5px solid rgba(186,153,65,.35)"></div>
<div style="position:absolute;left:96px;right:96px;top:110px">
<div style="font:700 330px/.7 CG;color:var(--gold);height:150px;margin-top:30px">&ldquo;</div>
<div style="font:700 96px/1.02 CG;color:var(--paper);margin-top:10px">the best work you did<br>this year is your<br>best marketing.<br><i style="color:var(--gold2)">most of it never<br>made it online.</i></div>
<div style="width:120px;height:3px;background:var(--gold);margin:56px 0 44px"></div>
<div style="font:600 32px In;color:var(--paper)">Tyler Maas</div>
<div style="font:600 24px In;letter-spacing:.24em;text-transform:uppercase;color:#9A9483;margin-top:10px">co-founder, groundwerx digital</div></div>""",
"#0B0B0B", "dark", "from tyler")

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
