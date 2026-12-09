"""Render GroundWerx posts for the week of Dec 14 - 18, 2026.
Usage: python3 templates/week11_build.py [file.jpg ...]
Outputs 1080x1350 JPGs to images/2026-12-w3/.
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

OUT = ROOT / "images/2026-12-w3"; OUT.mkdir(parents=True, exist_ok=True)
TMP = ROOT / "templates/_tmp_w11"; TMP.mkdir(exist_ok=True)
POSTS = {}

# ---------- Mon Dec 14 · Money you're losing · look 12 LAPTOP ON A TABLE: who gets your website's quote requests? ----------
LW, LH, LD = 700, 448, 400
site = f"""<div style="position:absolute;inset:0;background:#fff;{IOS}">
<div style="height:34px;background:#ececec;border-bottom:1px solid #d4d4d4;display:flex;align-items:center;padding:0 12px;gap:6px">
<span style="width:9px;height:9px;border-radius:50%;background:#ff5f57"></span><span style="width:9px;height:9px;border-radius:50%;background:#febc2e"></span><span style="width:9px;height:9px;border-radius:50%;background:#28c840"></span>
<div style="margin:0 auto;width:260px;height:20px;border-radius:6px;background:#fff;font-size:11px;color:#444;display:flex;align-items:center;justify-content:center">exampleroofing.com/quote</div></div>
<div style="height:42px;display:flex;align-items:center;justify-content:space-between;padding:0 22px;border-bottom:1px solid #eee">
<b style="font-size:15px;color:#1d2a3a;letter-spacing:.02em">EXAMPLE ROOFING</b>
<div style="background:#e8742c;color:#fff;font-weight:700;font-size:11px;padding:6px 11px;border-radius:5px">Call (555) 010-4471</div></div>
<div style="position:absolute;left:0;right:0;top:76px;bottom:0;background:linear-gradient(90deg,rgba(18,30,46,.95) 40%,rgba(18,30,46,.7)),repeating-linear-gradient(115deg,#4a5a6a 0 18px,#3c4b5a 18px 36px);padding:34px 28px;color:#fff">
<div style="font-size:11px;letter-spacing:.2em;color:#f2a26b;font-weight:700">FREE ROOF INSPECTION</div>
<div style="font-size:30px;font-weight:700;line-height:1.1;margin-top:10px;width:250px">Request a quote.</div>
<div style="font-size:13px;color:#cdd5de;margin-top:10px;width:240px">Tell us what's going on and we'll get back to you.</div>
<div style="position:absolute;right:28px;top:24px;width:330px;background:#fff;border-radius:10px;padding:18px 18px 16px;color:#1d2a3a">
<div style="font-size:11px;color:#6b7684">Name</div><div style="height:26px;border:1px solid #cfd5dc;border-radius:5px;margin:4px 0 9px;font-size:12px;padding:5px 8px">Dana K.</div>
<div style="font-size:11px;color:#6b7684">Phone</div><div style="height:26px;border:1px solid #cfd5dc;border-radius:5px;margin:4px 0 9px;font-size:12px;padding:5px 8px">(555) 010-6627</div>
<div style="font-size:11px;color:#6b7684">What do you need?</div><div style="height:44px;border:1px solid #cfd5dc;border-radius:5px;margin:4px 0 10px;font-size:12px;padding:5px 8px;line-height:1.3">Shingles blew off after the wind last night. Can you come look?</div>
<div style="background:#2f9e5b;color:#fff;font-weight:700;font-size:13px;padding:9px;border-radius:6px;text-align:center">&#10003;&nbsp; Thanks! Your request was sent.</div></div></div></div>"""
keyrow = lambda n, h, first=0: '<div style="display:flex;gap:5px;margin-bottom:5px">' + (f'<div style="flex:{first} 0 0;height:{h}px;background:#1d1d1f;border-radius:4px"></div>' if first else '') + "".join(f'<div style="flex:1;height:{h}px;background:#1d1d1f;border-radius:4px"></div>' for _ in range(n)) + "</div>"
keys = keyrow(14, 18) + keyrow(13, 34, 1) + keyrow(13, 34, 1.4) + keyrow(12, 34, 1.8) + keyrow(11, 34, 2.4) + \
    '<div style="display:flex;gap:5px">' + "".join(f'<div style="flex:{f};height:34px;background:#1d1d1f;border-radius:4px"></div>' for f in [1, 1, 1, 1.3, 5.5, 1.3, 1, 3]) + '</div>'
laptop = f"""
<div style="position:absolute;left:{(1080-LW)//2}px;top:480px;width:{LW}px;height:{LH}px;transform-style:preserve-3d">
  <div style="position:absolute;left:0;top:{LH}px;width:{LW}px;height:{LD}px;transform-origin:50% 0;transform:rotateX(90deg);transform-style:preserve-3d;
       background:linear-gradient(180deg,#b9babe,#d4d5d8 40%,#c3c4c8);border-radius:4px 4px 22px 22px">
    <div style="position:absolute;left:68px;right:68px;top:30px;padding:9px;background:#0f0f10;border-radius:10px">{keys}</div>
    <div style="position:absolute;left:50%;top:{LD-160}px;width:300px;height:132px;margin-left:-150px;border-radius:14px;background:linear-gradient(#c8c9cd,#d9dadd);box-shadow:inset 0 0 0 1.5px #a9aaae"></div>
    <div style="position:absolute;left:0;bottom:0;width:{LW}px;height:16px;transform-origin:50% 100%;transform:rotateX(-90deg);background:linear-gradient(#a3a4a8,#6f7074);border-radius:0 0 18px 18px"></div>
    <div style="position:absolute;inset:0;transform:translateZ(-17px);border-radius:4px 4px 22px 22px;box-shadow:0 0 80px 30px rgba(0,0,0,.55)"></div>
  </div>
  <div style="position:absolute;left:0;top:0;width:{LW}px;height:{LH}px;transform-origin:50% 100%;transform:rotateX(-12deg);transform-style:preserve-3d">
    <div style="position:absolute;inset:0;transform:translateZ(-7px);border-radius:22px 22px 6px 6px;background:#9fa0a4"></div>
    <div style="position:absolute;inset:0;border-radius:22px 22px 6px 6px;background:#0c0c0d;box-shadow:inset 0 0 0 2px #a6a7ab">
      <div style="position:absolute;left:50%;top:0;width:96px;height:15px;margin-left:-48px;background:#0c0c0d;border-radius:0 0 8px 8px;z-index:3"></div>
      <div style="position:absolute;left:16px;right:16px;top:16px;bottom:16px;border-radius:6px;overflow:hidden;background:#000">{site}
        <div style="position:absolute;inset:0;background:linear-gradient(120deg,rgba(255,255,255,.10),rgba(255,255,255,0) 38%)"></div></div>
    </div>
  </div>
</div>"""
POSTS["p1_laptop_quote_form.jpg"] = page(f"""
<div style="position:absolute;inset:0;bottom:400px;background:radial-gradient(ellipse 900px 700px at 70% 30%,#2a2519,#0B0B0B 70%)"></div>
<div style="position:absolute;left:0;right:0;bottom:0;height:400px;overflow:hidden;background:linear-gradient(#6e4c30,#553a22 35%,#3a2715 75%,#26180c)">
<div style="position:absolute;left:-300px;right:-300px;top:0;height:900px;transform:perspective(600px) rotateX(62deg);transform-origin:50% 0;opacity:.6;background:repeating-linear-gradient(90deg,rgba(0,0,0,0) 0 41px,rgba(30,16,6,.38) 41px 43px,rgba(0,0,0,0) 43px 67px,rgba(255,220,170,.07) 67px 70px,rgba(0,0,0,0) 70px 96px)"></div>
<div style="position:absolute;inset:0;background:radial-gradient(ellipse 760px 200px at 50% 0%,rgba(255,210,150,.16),transparent 70%)"></div></div>
<div style="position:absolute;left:80px;top:96px;width:920px">
<div style="font:600 21px In;letter-spacing:.3em;color:var(--gold)">YOUR WEBSITE</div>
<div style="font:700 80px/0.98 CG;color:var(--paper);margin-top:20px;white-space:nowrap">someone asked for a quote.<br><i style="color:var(--gold2)">who got the email?</i></div>
<div style="font:400 29px/1.45 In;color:#CFC9BA;margin-top:26px">old inbox? someone who left? it&rsquo;s sitting unread.</div></div>
<div style="position:absolute;inset:0;perspective:1700px;perspective-origin:50% 8%;transform-style:preserve-3d">{laptop}</div>
<div style="position:absolute;right:80px;bottom:76px;width:520px;font:600 27px/1.4 In;color:#f1e6cf;text-align:right">not sure where yours goes?<br><span style="color:#D9BF72">send us a message. we&rsquo;ll check it.</span></div>
<div style="position:absolute;right:80px;bottom:36px;font:600 16px In;letter-spacing:.24em;color:#b9a58a">EXAMPLE WEBSITE</div>""",
"#0B0B0B", "dark")

# ---------- Tue Dec 15 · Quick wins · look 8 GIANT SEARCH BAR carousel (4): they add the town ----------
MAG = '<svg width=48 height=48 viewBox="0 0 24 24"><circle cx=10 cy=10 r=7 fill=none stroke="#8a6f28" stroke-width=2.6 /><line x1=15.2 y1=15.2 x2=21 y2=21 stroke="#8a6f28" stroke-width=2.8 stroke-linecap=round /></svg>'
def sbar(q, sugs, top):
    s = "".join(f'<div style="padding:22px 44px 22px 118px;font:400 34px In;color:#55503f">{x}</div>' for x in sugs)
    return f"""<div style="position:absolute;left:60px;right:60px;top:{top}px;background:#fff;border-radius:60px;box-shadow:0 24px 60px rgba(11,11,11,.16);overflow:hidden">
<div style="display:flex;align-items:center;gap:26px;padding:34px 44px;font:500 48px In;color:#0B0B0B">{MAG}
<span>{q}<span style="display:inline-block;width:4px;height:50px;background:#BA9941;vertical-align:-8px;margin-left:4px"></span></span></div>
{f'<div style="border-top:1.5px solid #ece6d6">{s}</div>' if sugs else ''}</div>"""
def chip(t, ok=True):
    st = "background:#0B0B0B;color:#F2EEE4" if ok else "background:transparent;color:#8a6f28;border:3px dashed #BA9941"
    return f'<div style="{st};font:600 34px In;padding:18px 30px;border-radius:999px">{"&#10003; " if ok else "+ "}{t}</div>'
def cnt(n): return f'<div style="position:absolute;right:80px;top:84px;font:600 22px In;letter-spacing:.26em;color:#7d776a">{n} / 4</div>'
POSTS["p2_search_town_1.jpg"] = page(f"""{cnt(1)}
<div style="position:absolute;left:80px;right:80px;top:150px"><div style="font:700 112px/0.96 CG;color:#0B0B0B">they don&rsquo;t just<br>search the job.</div>
<div style="font:700 italic 84px CG;color:#8a6f28;margin-top:22px">they add the town.</div></div>
{sbar("water heater repair shak", ["water heater repair <b>shakopee</b>", "water heater repair <b>shakopee mn</b>", "water heater repair <b>shakopee open now</b>"], 600)}
<div style="position:absolute;left:80px;right:80px;top:1060px;font:500 32px/1.45 In;color:#3b382f">does your google profile and website say you work there? <b style="color:#0B0B0B">swipe &rarr;</b></div>""",
"#F2EEE4", "ink", "example search", "#7d776a")

POSTS["p2_search_town_2.jpg"] = page(f"""{cnt(2)}
<div style="position:absolute;left:80px;right:80px;top:150px">
<div style="font:600 24px In;letter-spacing:.3em;color:#8a6f28">01 &middot; YOUR GOOGLE PROFILE</div>
<div class=os style="font-size:118px;color:#0B0B0B;margin-top:22px">list the towns<br>you drive to.</div></div>
<div style="position:absolute;left:80px;right:80px;top:560px;background:#fff;border-radius:34px;box-shadow:0 24px 60px rgba(11,11,11,.12);padding:40px 44px">
<div style="font:600 24px In;letter-spacing:.2em;color:#7d776a">SERVICE AREAS</div>
<div style="display:flex;flex-wrap:wrap;gap:16px;margin-top:26px">{chip("Chaska")}{chip("Eden Prairie")}{chip("Savage")}{chip("Shakopee", False)}</div></div>
<div style="position:absolute;left:80px;right:80px;top:960px;font:500 32px/1.45 In;color:#3b382f">your profile&rsquo;s service areas tell people where you work. <b style="color:#0B0B0B">if a town you serve is missing, add it.</b></div>""",
"#F2EEE4", "ink", "example business", "#7d776a")

POSTS["p2_search_town_3.jpg"] = page(f"""{cnt(3)}
<div style="position:absolute;left:80px;right:80px;top:150px">
<div style="font:600 24px In;letter-spacing:.3em;color:#8a6f28">02 &middot; YOUR WEBSITE</div>
<div class=os style="font-size:118px;color:#0B0B0B;margin-top:22px">name them<br>there too.</div></div>
<div style="position:absolute;left:80px;right:80px;top:560px;background:#fff;border-radius:34px;box-shadow:0 24px 60px rgba(11,11,11,.12);padding:40px 44px;{IOS}">
<div style="font:700 40px In;color:#1d2a3a">Water heater repair</div>
<div style="font:400 30px/1.45 In;color:#55503f;margin-top:14px">Same-week repairs and replacements for homes in</div>
<div style="font:700 30px/1.45 In;color:#1d2a3a;margin-top:6px">Chaska &middot; Eden Prairie &middot; Savage &middot; <span style="background:#F5E7B8;padding:0 8px">Shakopee</span></div></div>
<div style="position:absolute;left:80px;right:80px;top:960px;font:500 32px/1.45 In;color:#3b382f">someone in shakopee wants to see shakopee. <b style="color:#0B0B0B">say the towns you serve, in plain words.</b></div>""",
"#F2EEE4", "ink", "example business", "#7d776a")

POSTS["p2_search_town_4.jpg"] = page(f"""{cnt(4)}
<div style="position:absolute;left:80px;right:80px;top:150px"><div style="font:700 104px/0.98 CG;color:#0B0B0B">not sure yours<br>say it?</div>
<div style="font:700 italic 74px/1.05 CG;color:#8a6f28;margin-top:26px">that&rsquo;s where we come in.</div></div>
{sbar("your business + your towns", [], 600)}
<div style="position:absolute;left:80px;right:80px;top:820px;font:500 36px/1.45 In;color:#3b382f">send us a message with your business name and the towns you work in.<br><b style="color:#0B0B0B">we&rsquo;ll check your google profile and website for you.</b></div>""",
"#F2EEE4", "ink", "", "#7d776a")

# ---------- Wed Dec 16 · Behind GroundWerx · look 2 WORK ORDER: our part vs. your part ----------
checks = ["google profile updates posted", "review request after every job", "missed calls texted back", "website kept current", "1 straight report: calls,<br>booked jobs, reviews earned"]
rows = "".join(f"""<div style="display:flex;align-items:center;gap:22px;padding:16px 0;border-bottom:1.5px solid #cfc6b0">
<div style="width:40px;height:40px;border:2.5px solid #0B0B0B;position:relative;flex:none"><div style="position:absolute;left:-4px;top:-26px;font:700 64px Hw;color:#a5812c">&#10003;</div></div>
<div class=mo style="font-size:28px;line-height:1.3;color:#1a1814">{t}</div></div>""" for t in checks)
POSTS["p3_workorder_your_part.jpg"] = page(f"""
<div style="position:absolute;left:96px;right:96px;top:84px;transform:rotate(-1.8deg);background:#F7F3E8;padding:54px 56px 48px;
box-shadow:0 30px 60px rgba(0,0,0,.35),0 2px 0 #ddd3bb">
<div style="position:absolute;left:50%;top:-34px;width:230px;height:70px;margin-left:-115px;background:linear-gradient(#3a3a3a,#111);border-radius:14px"></div>
<div style="display:flex;justify-content:space-between;align-items:flex-end;border-bottom:4px solid #0B0B0B;padding-bottom:18px">
<div class=os style="font-size:78px;color:#0B0B0B">work order</div><div class=mo style="font-size:26px;color:#6b6352">EVERY MONTH</div></div>
<div class=mo style="display:grid;grid-template-columns:auto 1fr;gap:12px 26px;margin-top:28px;font-size:25px;color:#6b6352">
<div>CUSTOMER</div><div style="color:#0B0B0B;font-weight:700">YOUR BUSINESS</div>
<div>JOB</div><div style="color:#0B0B0B;font-weight:700">YOUR MARKETING</div>
<div>DONE BY</div><div style="color:#0B0B0B;font-weight:700">TYLER &amp; CADE</div></div>
<div style="margin-top:22px">{rows}</div>
<div style="display:flex;justify-content:space-between;align-items:flex-end;margin-top:30px">
<div><div class=mo style="font-size:22px;color:#6b6352">YOUR PART:</div><div style="font:700 62px Hw;color:#0B0B0B;line-height:1;margin-top:4px">run the jobs.</div></div>
<div style="text-align:right"><div style="font:700 56px Hw;color:#a5812c;transform:rotate(-4deg)">GroundWerx</div>
<div class=mo style="font-size:18px;color:#6b6352;border-top:1.5px solid #0B0B0B;padding-top:6px;width:260px;margin-left:auto">DONE FOR YOU</div></div></div>
</div>""", "linear-gradient(160deg,#D9BF72,#BA9941 75%)", "ink", "how we work", "#2a2416")

# ---------- Thu Dec 17 · Money you're losing · CLASSIC dark editorial: the mailbox is full ----------
POSTS["p4_editorial_mailbox_full.jpg"] = page("""
<div style="position:absolute;inset:0;background:radial-gradient(ellipse 900px 700px at 85% -10%,rgba(186,153,65,.14),transparent 60%)"></div>
<div style="position:absolute;inset:36px;border:1.5px solid rgba(186,153,65,.35)"></div>
<div style="position:absolute;left:96px;right:96px;top:150px">
<div style="font:600 22px In;letter-spacing:.3em;color:var(--gold)">MONEY YOU&rsquo;RE LOSING</div>
<div style="font:500 26px In;letter-spacing:.06em;color:#8d8676;margin-top:46px">a new customer calls you and hears:</div>
<div style="font:700 100px/1.02 CG;color:var(--paper);margin-top:22px">&ldquo;the mailbox is full and cannot accept any messages.&rdquo;</div>
<div style="font:700 italic 64px/1.05 CG;color:var(--gold2);margin-top:34px">so they call the next number.</div>
<div style="width:120px;height:3px;background:var(--gold);margin:50px 0 40px"></div>
<div style="font:400 30px/1.5 In;color:#CFC9BA">with missed-call text-back, they get a text from you in seconds instead.<br><b style="color:var(--paper)">send us a message and we&rsquo;ll get it set up for you.</b></div></div>""",
"#0B0B0B", "dark")

# ---------- Fri Dec 18 · Offers · look 9 TEAR-OFF FLYER: free online presence review before spring ----------
tabs = "".join(f"""<div style="flex:1 1 0;min-width:0;border-left:2px dashed #b9b09a;{'background:#14120f;border-color:transparent;color:transparent;' if i == 4 else ''}display:flex;align-items:center;justify-content:center">
<div style="transform:rotate(-90deg);white-space:nowrap;font:700 21px Mo;text-align:center;line-height:1.3">GroundWerx<br>(952) 333-8122</div></div>""" for i in range(7))
POSTS["p5_flyer_spring_review.jpg"] = page(f"""
<div style="position:absolute;inset:0;background:radial-gradient(#2a2620 1.2px,transparent 1.5px) 0 0/14px 14px,linear-gradient(#1b1915,#11100d)"></div>
<div style="position:absolute;left:110px;right:110px;top:80px;height:1120px;background:#F7F3E8;transform:rotate(1.4deg);box-shadow:0 30px 60px rgba(0,0,0,.6);display:flex;flex-direction:column">
<div style="position:absolute;left:50%;top:-14px;width:46px;height:46px;margin-left:-23px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#f2dc96,#BA9941 55%,#6d5620);box-shadow:0 8px 12px rgba(0,0,0,.5)"></div>
<div style="padding:80px 64px 0;flex:1">
<div class=os style="font-size:142px;color:#0B0B0B">ready for<br>spring?</div>
<div style="background:#0B0B0B;color:#D9BF72;display:inline-block;font:700 36px Os;letter-spacing:.06em;padding:12px 24px;margin-top:30px;text-transform:uppercase">free online presence review</div>
<div style="font:400 29px/1.5 In;color:#2b2820;margin-top:30px">send us your business name. we&rsquo;ll look over your google profile, reviews, website and social pages, and send back the few fixes we&rsquo;d make first. <b>keep the list, with us or without us.</b></div>
<img src="{L.LOGO_INK}" style="height:54px;margin-top:36px"></div>
<div style="height:270px;border-top:2px dashed #b9b09a;display:flex;margin:0 0 0 -2px;color:#1a1814">{tabs}</div></div>""",
"#11100d", "none")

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
