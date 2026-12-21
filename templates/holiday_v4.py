"""Holiday deal posts v4 (varied backgrounds per post, Dec 20 per Tyler). Based on v3:
Holiday deal posts v3 (Dec 21, 2026): more festive (Santa, elves, Santa hats on prices; New Year fireworks,
champagne, confetti poppers), clearer math. Illustrations: brand/holiday/ (Higgsfield, laptop logo removed).
Pricing (strategy.md): Website $650 -> holiday $450 upfront (save $200), + $97/month.
Full Service $800 -> holiday $550 upfront (save $250), + $297/month. Separately 4 x $97 = $388/month vs $297:
save $91/month = $1,092/year. Holiday: Full Service is $100 more upfront than Website. Ends Dec 31.
Claim: message us for the holiday discount code.
Usage: python3 templates/holiday_v3.py [file.jpg ...] -> images/2026-12-holiday-v3/
"""
import asyncio, pathlib, sys
from playwright.async_api import async_playwright
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "templates"))
from holiday_build import L, pg, hat, lights, confetti, flake, PINE, PINE2, RED, CREAM, GOLD, GOLD2, NAVY, DEAL_END
from holiday_v2 import was, badge, arrow_url, foot, cnt, SNOWC, PINE_BG, NAVY_BG, CODE, EXTRA, card, P as V2

OUT = ROOT / "images/2026-12-holiday-v4"; OUT.mkdir(parents=True, exist_ok=True)
TMP = ROOT / "templates/_tmp_holiday_v4"; TMP.mkdir(exist_ok=True)
A = lambda n: (ROOT / "brand/holiday" / n).as_uri()
def img(n, x, y, w, extra=""):
    return f'<img src="{A(n)}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;filter:drop-shadow(0 18px 24px rgba(0,0,0,.28));{extra}">'
FW_BG = f"linear-gradient(180deg,rgba(8,15,28,0) 0%,rgba(8,15,28,.35) 45%,rgba(8,15,28,.85) 100%),url({A('fireworks_bg.jpg')}) center -120px/1080px auto no-repeat,#0c1530"

def price(v, sz, c, hat_w=None, hat_dx=-38, hat_dy=None, rot=-16):
    hw = hat_w or int(sz * .62)
    hy = hat_dy if hat_dy is not None else -int(sz * .42)
    return f'<span style="position:relative;display:inline-block"><span class=h style="font-size:{sz}px;color:{c};line-height:.82">${v}</span><span style="position:absolute;left:{hat_dx}px;top:{hy}px">{hat(0, 0, hw, rot)}</span></span>'

PLATE = lambda c: f'<div style="position:absolute;left:58px;top:1204px;width:310px;height:96px;border-radius:16px;background:{c};box-shadow:0 8px 20px rgba(0,0,0,.25)"></div>'
BG = lambda n: f"url({A(n + '.jpg')}) center/cover no-repeat"
def bros(x=600, w=480, fade=None):
    h = int(w * 1000 / 993)
    return f'<img src="{A("brothers_hats_cut.png")}" style="position:absolute;left:{x}px;top:{1350-h}px;width:{w}px;filter:drop-shadow(0 20px 30px rgba(0,0,0,.35))">' + (f'<div style="position:absolute;left:{x-40}px;width:{w+80}px;top:1290px;height:60px;background:linear-gradient(rgba(0,0,0,0),{fade})"></div>' if fade else "")
def baubles(items):
    out = ""
    for x, ln, r, c in items:
        out += f'<div style="position:absolute;left:{x}px;top:0;width:2px;height:{ln}px;background:rgba(246,240,227,.5)"></div>'
        out += f'<svg style="position:absolute;left:{x-r}px;top:{ln-6}px;filter:drop-shadow(0 12px 16px rgba(0,0,0,.35))" width="{2*r}" height="{2*r+14}" viewBox="0 0 {2*r} {2*r+14}"><rect x="{r-9}" y="0" width="18" height="14" rx="3" fill="{GOLD}"/><circle cx="{r}" cy="{r+12}" r="{r}" fill="{c}"/><ellipse cx="{r*0.65}" cy="{r*0.8+12}" rx="{r*0.22}" ry="{r*0.34}" fill="#fff" opacity=".35"/><path d="M{r*0.25} {r+12} Q {r} {r*1.35+12} {r*1.75} {r+12}" stroke="{GOLD2}" stroke-width="4" fill="none" opacity=".8"/></svg>'
    return out
def foot_narrow(c=CREAM, c2=GOLD2, cta=CODE, w=500):
    return f'<div style="position:absolute;left:80px;width:{w}px;bottom:150px"><div style="font:600 28px/1.35 In;color:{c}">{cta}</div><div style="font:700 28px In;color:{c2};margin-top:12px">&rarr; groundwerxdigital.com/<br>learn-more</div></div>'
P = {}

# ===================== THIS WEEK (Christmas) =====================
# Mon Dec 21: website $450, Santa with a laptop
P["d1_mon_website_450.jpg"] = pg(f"""<div style="position:absolute;inset:0;background:linear-gradient(90deg,rgba(12,6,6,.86) 0%,rgba(12,6,6,.66) 52%,rgba(12,6,6,.15) 100%)"></div>
<div style="position:absolute;left:80px;top:150px;width:560px">
<div class=lab style="color:{GOLD2}">our christmas gift</div>
<div class=serif style="font-size:96px;color:{CREAM};margin-top:24px">a professional website for</div>
<div style="display:flex;align-items:flex-end;gap:16px;margin-top:60px">{price(450, 176, GOLD2)}<span style="font:600 28px In;color:#cfdcd3;margin-bottom:8px">upfront</span></div>
<div style="display:flex;align-items:center;gap:16px;margin-top:22px">{was(650, 46)}{badge("save $200 &middot; over 30% off")}</div></div>
{baubles([(720, 190, 46, RED), (840, 300, 58, GOLD), (960, 160, 40, "#3f8f5c")])}{bros(590, 490)}
<div style="position:absolute;left:80px;width:500px;top:780px;font:600 31px/1.4 In;color:{CREAM}">then $97/month for hosting, maintenance and support. no long-term contract.</div>
<div style="position:absolute;left:80px;width:500px;top:920px;font:500 28px/1.45 In;color:#cfdcd3">look as good online as you do in person. ends {DEAL_END}.</div>
{foot_narrow()}""", BG("bg_plaid"))

# Tue Dec 22: Full Service $550, elves with the gift
orn = lambda t, s, c: f'<div style="display:flex;align-items:flex-start;gap:20px;margin-bottom:18px"><svg width="46" height="54" viewBox="0 0 54 62" style="flex:none"><rect x="20" y="0" width="14" height="10" rx="2" fill="{GOLD}"/><circle cx="27" cy="35" r="24" fill="{c}"/><ellipse cx="19" cy="27" rx="6" ry="9" fill="#fff" opacity=".35"/></svg><div><div style="font:700 32px In;letter-spacing:-.01em;color:#1d1d1d">{t}</div><div style="font:400 24px In;color:#555;margin-top:2px">{s}</div></div></div>'
P["d2_tue_fullservice_550.jpg"] = pg(f"""{lights(0)}
<div style="position:absolute;left:80px;top:160px">
<div class=lab style="color:{RED}">the whole package, wrapped up</div>
<div class=serif style="font-size:88px;color:{PINE};margin-top:20px">your whole online<br>presence, handled.</div></div>
{img("elves.png", 720, 150, 300)}
<div style="position:absolute;left:80px;right:80px;top:450px">
{orn("A professional website", "hosting, maintenance and support included", RED)}
{"".join(orn(t, s, c) for (t, s), c in zip(EXTRA, [PINE, GOLD, RED]))}</div>
<div style="position:absolute;left:80px;right:80px;top:850px;background:{PINE};border-radius:22px;padding:34px 36px 30px;display:flex;justify-content:space-between;align-items:center">
<div><div style="font:700 20px In;letter-spacing:.2em;color:{GOLD2}">FULL SERVICE &middot; BEST VALUE</div>
<div style="display:flex;align-items:flex-end;gap:16px;margin-top:54px">{price(550, 110, "#fff")}<div style="font:600 24px In;color:#cfdcd3">upfront</div>{was(800, 36)}</div>
<div style="font:600 28px In;color:{CREAM};margin-top:12px">then $297/month &middot; no long-term contract</div></div>
<div style="text-align:right">{badge("save $250")}<div style="font:600 22px In;color:{GOLD2};margin-top:10px">over 30% off</div></div></div>
<div style="position:absolute;right:80px;bottom:78px;text-align:right;font:600 25px/1.4 In;color:{PINE}">{CODE}<br><span style="color:{RED}">ends {DEAL_END} &middot; groundwerxdigital.com/learn-more</span></div>""",
f"linear-gradient(180deg,#FBF7EE,{CREAM})", "ink")

# Wed Dec 23: comparison carousel (5)
def mini(name, p, r, best=False):
    ring = f"box-shadow:0 0 0 5px {GOLD},0 20px 50px rgba(0,0,0,.35)" if best else ""
    tag = f'<div style="position:absolute;top:-20px;right:24px">{badge("best value", GOLD, "#1d1d1d", 19)}</div>' if best else ""
    return f"""<div style="position:relative;{card};{ring};padding:34px 34px 24px;margin-bottom:30px">{tag}
<div class=lab style="color:{RED if best else '#6b6b6b'}">{name}</div>
<div style="display:flex;align-items:flex-end;gap:14px;margin-top:58px">{price(p, 96, PINE, hat_dx=-30)}{was(r, 34, "#999")}</div>
<div style="font:600 22px In;color:#666;margin-top:8px">upfront</div></div>"""
P["d3_wed_compare_1.jpg"] = pg(f"""{cnt(1)}
<div style="position:absolute;left:80px;top:150px;width:920px">
<div class=lab style="color:{GOLD2}">santa&rsquo;s deal list</div>
<div class=serif style="font-size:100px;color:{CREAM};margin-top:20px">two holiday deals.<br><span style="color:{GOLD2}">which one&rsquo;s on your list?</span></div></div>
<div style="position:absolute;left:80px;width:470px;top:520px">{mini("website package", 450, 650)}{mini("full service", 550, 800, True)}</div>
{img("santa_list.png", 580, 470, 440)}
<div style="position:absolute;left:80px;right:80px;top:1090px;font:600 30px In;color:{CREAM}">over 30% off both, through {DEAL_END}. <span style="color:{GOLD2}">swipe &rarr;</span></div>""", BG("bg_cranberry"))

def pkg_card(name, p, reg, monthly, items, who, best=False):
    li = "".join(f'<div style="display:flex;gap:12px;padding:12px 0;font:500 26px/1.3 In;color:#2a2a2a"><span style="color:{RED};font-weight:700">&#10003;</span><span>{t}</span></div>' for t in items)
    top = f'<div style="position:absolute;top:-22px;left:50%;transform:translateX(-50%)">{badge("best value", GOLD, "#1d1d1d", 20)}</div>' if best else ""
    ring = f"box-shadow:0 0 0 5px {GOLD},0 20px 50px rgba(0,0,0,.35)" if best else ""
    return f"""<div style="position:relative;flex:1;{card};{ring};padding:46px 30px 30px;display:flex;flex-direction:column">{top}
<div class=lab style="color:{RED if best else '#6b6b6b'}">{name}</div>
<div style="display:flex;align-items:flex-end;gap:10px;margin-top:40px">{price(p, 90, PINE, hat_dx=-26)}{was(reg, 30, "#999")}</div>
<div style="font:600 22px In;color:#666;margin-top:6px">upfront, one time</div>
<div style="font:700 32px In;color:#1d1d1d;margin-top:14px">+ ${monthly}/month</div>
<div style="border-top:2px dashed #ddd3bd;margin:16px 0 6px"></div>{li}
<div style="font:600 23px/1.35 In;color:#6b6b6b;margin-top:auto;padding-top:16px">{who}</div></div>"""
P["d3_wed_compare_2.jpg"] = pg(f"""{cnt(2)}
<div style="position:absolute;left:60px;right:60px;top:170px;height:880px;display:flex;gap:22px;align-items:stretch">
{pkg_card("website package", 450, 650, 97, ["custom, professional website", "mobile-friendly design", "hosting &amp; maintenance", "ongoing support"], "for businesses that need a better website.")}
{pkg_card("full service", 550, 800, 297, ["everything in Website, plus:", "missed call text back", "review automation", "Google Business Profile optimization"], "for businesses that want everything working together.", True)}</div>
<div style="position:absolute;left:80px;right:80px;top:1085px;font:600 26px In;color:{CREAM}">holiday prices through {DEAL_END}. no long-term contracts.</div>""", BG("bg_cranberry"))

row = lambda t, s: f'<div style="display:flex;gap:24px;align-items:flex-start;padding:30px 0;border-bottom:1.5px solid rgba(246,240,227,.2)"><div style="width:46px;height:46px;border-radius:50%;background:{GOLD2};color:{PINE};font:700 26px In;display:flex;align-items:center;justify-content:center;flex:none">+</div><div><div style="font:700 40px In;color:#fff">{t}</div><div style="font:400 28px/1.4 In;color:#cfdcd3;margin-top:6px">{s}</div></div></div>'
P["d3_wed_compare_3.jpg"] = pg(f"""{cnt(3)}
<div style="position:absolute;left:80px;right:80px;top:150px"><div class=lab style="color:{GOLD2}">this holiday</div>
<div class=serif style="font-size:104px;color:{CREAM};margin-top:20px">only <span style="color:{GOLD2}">$100 more</span><br>upfront gets you:</div></div>
<div style="position:absolute;left:80px;right:80px;top:470px">{"".join(row(t, s) for t, s in EXTRA)}</div>
<div style="position:absolute;left:80px;width:560px;top:1000px;font:500 25px/1.45 In;color:#cfdcd3">Full Service $550 vs. Website $450 upfront, with holiday pricing.</div>
{img("elves.png", 700, 990, 300)}""", BG("bg_cranberry"))

bar = lambda w, segs, col: f'<div style="display:flex;height:84px;width:{w}px;border-radius:14px;overflow:hidden;gap:4px">' + "".join(f'<div style="flex:1;background:{col};display:flex;align-items:center;justify-content:center;font:700 24px In;color:{PINE}">{s}</div>' for s in segs) + '</div>'
P["d3_wed_compare_4.jpg"] = pg(f"""{cnt(4)}
<div style="position:absolute;left:80px;right:80px;top:150px"><div class=lab style="color:{GOLD2}">the monthly math</div>
<div class=serif style="font-size:100px;color:{CREAM};margin-top:20px">all four services.<br><span style="color:{GOLD2}">$91 less a month.</span></div></div>
<div style="position:absolute;left:80px;right:80px;top:490px">
<div style="font:600 28px In;color:#cfdcd3">buying the 4 services one at a time</div>
<div style="display:flex;align-items:center;gap:24px;margin-top:14px">{bar(680, ["$97","$97","$97","$97"], "#9fb5a8")}<div class=h style="font-size:56px;color:#9fb5a8">$388<span style="font-size:24px">/mo</span></div></div>
<div style="font:600 28px In;color:{CREAM};margin-top:40px">all 4 together in Full Service</div>
<div style="display:flex;align-items:center;gap:24px;margin-top:14px">{bar(520, ["website + 3 services"], GOLD2)}<div class=h style="font-size:56px;color:{GOLD2}">$297<span style="font-size:24px">/mo</span></div></div></div>
<div style="position:absolute;left:80px;right:80px;top:890px;background:{CREAM};border-radius:18px;padding:26px 32px">
<div style="font:700 36px In;color:{PINE}">you save $91 every month.</div>
<div style="font:500 27px In;color:#444;margin-top:6px">that&rsquo;s $1,092 a year, over 23% off buying them separately.</div></div>""", BG("bg_cranberry"))

P["d3_wed_compare_5.jpg"] = pg(f"""{cnt(5)}
<div style="position:absolute;left:80px;width:480px;top:150px">
<div class=lab style="color:{GOLD2}">only until {DEAL_END}</div>
<div class=serif style="font-size:108px;color:{CREAM};margin-top:20px">ready to<br>claim<br>yours?</div>
<div style="font:600 32px/1.45 In;color:#fff;margin-top:34px">send us a message for your holiday discount code.</div>
<div style="font:500 26px/1.45 In;color:#cfdcd3;margin-top:18px">not sure which one fits? ask. you&rsquo;ll talk to Tyler or Cade.</div></div>
{baubles([(700, 150, 36, CREAM), (800, 200, 44, GOLD), (900, 290, 56, RED)])}{bros(560, 520)}
<div style="position:absolute;left:80px;width:470px;top:740px;display:flex;flex-direction:column;align-items:flex-start;gap:14px">{badge("website $450 <s>$650</s> upfront", GOLD2, PINE, 24)}{badge("full service $550 <s>$800</s> upfront", GOLD2, PINE, 24)}</div>
{foot_narrow(cta="all the details:", w=470)}""", BG("bg_cranberry"))

# Thu Dec 24: note from the brothers (v2 + elves peeking)
P["d4_thu_note_brothers.jpg"] = pg(f"""{PLATE("rgba(14,9,5,.82)")}
<div style="position:absolute;left:90px;right:90px;top:400px;bottom:170px;background:{CREAM};border-radius:10px;transform:rotate(-1.2deg);box-shadow:0 30px 60px rgba(0,0,0,.4);padding:280px 64px 0">
<div style="position:absolute;left:22px;right:22px;top:22px;bottom:22px;border:2px solid {GOLD};border-radius:6px"></div>
<div class=lab style="color:{RED}">a note from the brothers</div>
<div class=hand style="font-size:38px;line-height:1.2;color:#2a2a2a;margin-top:14px">To every business owner who trusted two brothers with their website this year: thank you. It means more than you know. And if a new website is on your list for 2027, we&rsquo;re paying it forward with over 30% off both packages through {DEAL_END}.</div>
<div class=hand style="font-size:50px;color:{RED};margin-top:6px">&ndash; Tyler &amp; Cade</div>
<div style="position:absolute;left:64px;right:64px;bottom:40px;display:flex;gap:12px;flex-wrap:wrap;align-items:center">{badge("website $450 <s>$650</s>", RED, "#fff", 21)}{badge("full service $550 <s>$800</s>", PINE, "#fff", 21)}<span style="font:600 22px In;color:{PINE}">message us for the code</span></div></div>
<div style="position:absolute;left:300px;top:70px;width:480px;background:#fff;padding:20px 20px 70px;transform:rotate(3deg);box-shadow:0 24px 50px rgba(0,0,0,.45)">
<div style="width:440px;height:440px;background:url({A("brothers_hats_photo.jpg")}) center 30%/cover"></div>
<div class=hand style="position:absolute;left:0;right:0;bottom:14px;text-align:center;font-size:40px;color:#2a2a2a">merry christmas eve!</div></div>
<div style="position:absolute;left:470px;top:50px;width:140px;height:44px;background:rgba(230,204,133,.75);transform:rotate(-4deg)"></div>
<div style="position:absolute;right:80px;bottom:80px;font:600 24px In;color:#fff;background:rgba(20,12,6,.7);padding:8px 14px;border-radius:8px">details: groundwerxdigital.com/learn-more</div>""",
BG("bg_woodtable"))
# Fri Dec 25: Merry Christmas card + elves
P["d5_fri_merry_christmas.jpg"] = pg(f"""{PLATE("rgba(12,30,44,.85)")}{flake(470, 170, 130, .95, GOLD2)}
<div style="position:absolute;left:0;right:0;top:340px;text-align:center">
<div class=serif style="font-size:150px;color:{CREAM}">merry<br>christmas.</div>
<div style="width:120px;height:3px;background:{GOLD};margin:40px auto 34px"></div>
<div style="font:500 32px/1.5 In;color:#cfdcd3">to every business owner, crew and client:<br>thank you for a great year.</div>
<div class=hand style="font-size:60px;color:{GOLD2};margin-top:26px">&ndash; Tyler &amp; Cade</div></div>
{img("elves.png", 620, 1000, 320)}""", BG("bg_twilight"))

# ===================== NEXT WEEK (New Year) =====================
def duo(c1=CREAM, sub="#cfdcd3", wasc="#9fb5a8", hats=True):
    pr = (lambda v: price(v, 96, c1, hat_dx=-30)) if hats else (lambda v: f'<span class=h style="font-size:96px;color:{c1};line-height:.82">${v}</span>')
    blk = lambda n, p, r, m: f'<div style="flex:1"><div class=lab style="color:{GOLD2}">{n}</div><div style="display:flex;align-items:flex-end;gap:12px;margin-top:{40 if hats else 12}px">{pr(p)}{was(r, 32, wasc)}</div><div style="font:500 23px In;color:{sub};margin-top:8px">upfront, then ${m}/month</div></div>'
    return f'<div style="display:flex;gap:30px">{blk("website", 450, 650, 97)}{blk("full service", 550, 800, 297)}</div>'

# Mon Dec 28: still time (calendar + santa hats on prices)
P["d6_mon_still_time.jpg"] = pg(f"""{PLATE("rgba(250,246,236,.95)")}
<div style="position:absolute;left:80px;top:310px;width:560px"><div class=lab style="color:{RED}">holiday pricing</div>
<div class=serif style="font-size:104px;color:{PINE};margin-top:18px">there&rsquo;s still time.</div>
<div style="margin-top:22px">{badge("over 30% off both packages")}</div></div>
<div style="position:absolute;left:690px;top:290px;width:290px;height:350px;background:#fff;border-radius:14px;box-shadow:0 24px 50px rgba(60,40,10,.3);overflow:hidden;transform:rotate(4deg)">
<div style="height:94px;background:{RED};display:flex;align-items:center;justify-content:center;font:700 48px In;letter-spacing:.12em;color:#fff">DEC</div>
<div class=h style="font-size:190px;color:#1d1d1d;text-align:center;margin-top:22px">31</div></div>
<div style="position:absolute;left:80px;right:80px;top:680px">{duo(PINE, "#555", "#999")}</div>
<div style="position:absolute;left:80px;right:80px;top:885px;font:500 28px/1.45 In;color:#3b3b3b">walk into the new year looking as good online as you do in person.</div>
<div style="position:absolute;left:80px;right:80px;top:970px"><div style="font:600 28px In;color:#2a2a2a">{CODE}</div>{arrow_url(RED, 32)}</div>""", BG("bg_cardcream"), "ink")

P["d7_tue_resolution.jpg"] = pg(f"""
<div style="position:absolute;left:80px;top:300px"><div class=lab style="color:{GOLD2}">new year&rsquo;s resolution</div>
<div class=serif style="font-size:100px;color:#fff;margin-top:20px">stop doing your<br><span style="color:{GOLD2}">own marketing.</span></div>
<div style="font:500 29px In;color:#dfe5ee;margin-top:20px">Full Service handles all of it:</div></div>
<div style="position:absolute;left:80px;width:600px;top:670px">{"".join(f'<div style="display:flex;align-items:center;gap:20px;padding:13px 0;border-bottom:1.5px solid rgba(230,204,133,.3)"><span style="width:14px;height:14px;border-radius:50%;background:{GOLD2};flex:none"></span><span style="font:600 29px In;color:#fff">{t}</span></div>' for t in ["website, hosted &amp; maintained", "missed call text back", "review automation", "Google Business Profile"])}</div>
<div style="position:absolute;left:80px;right:80px;top:975px;display:flex;align-items:flex-end;gap:18px">
<div class=h style="font-size:124px;color:{GOLD2};line-height:.82">$550</div>{was(800, 40, "#a9b4c6")}<div style="font:600 25px/1.35 In;color:#dfe5ee">upfront<br>then $297/month</div></div>
<div style="position:absolute;left:80px;right:80px;top:1100px">{badge("save $250 &middot; ends " + DEAL_END)}</div>
<div style="position:absolute;right:80px;bottom:78px;font:600 24px In;color:#fff;text-align:right">message us for the code<br><span style="color:{GOLD2}">groundwerxdigital.com/learn-more</span></div>""", BG("bg_streamers"))

# Wed Dec 30: the deal by the numbers (clear math, discount as the header)
P["d8_wed_bundle_math.jpg"] = pg(f"""{PLATE("rgba(10,6,20,.88)")}
<div style="position:absolute;left:80px;right:80px;top:250px"><div class=lab style="color:{GOLD2}">new year&rsquo;s deal &middot; full service</div>
<div class=serif style="font-size:104px;color:#fff;margin-top:18px">save <span style="color:{GOLD2}">$250</span> upfront.</div></div>
<div style="position:absolute;left:80px;right:80px;top:470px;background:rgba(14,8,30,.75);border:1.5px solid rgba(230,204,133,.4);border-radius:22px;padding:28px 34px">
<div style="font:700 20px In;letter-spacing:.2em;color:{GOLD2}">ONE-TIME, UPFRONT</div>
<div style="display:flex;align-items:center;gap:22px;margin-top:12px;font:600 34px In;color:#dfe5ee">
<span>regular {was(800, 40, "#a9b4c6")}</span><span style="color:{GOLD2}">&rarr;</span><span>holiday <b class=h style="font-size:64px;color:{GOLD2}">$550</b></span></div></div>
<div style="position:absolute;left:80px;right:80px;top:700px;background:rgba(14,8,30,.75);border:1.5px solid rgba(230,204,133,.4);border-radius:22px;padding:28px 34px">
<div style="font:700 20px In;letter-spacing:.2em;color:{GOLD2}">EVERY MONTH</div>
<div style="display:flex;justify-content:space-between;font:500 29px In;color:#dfe5ee;margin-top:14px"><span>4 services bought separately (4 &times; $97)</span><span>$388</span></div>
<div style="display:flex;justify-content:space-between;font:700 29px In;color:#fff;margin-top:10px"><span>Full Service, all 4 together</span><span style="color:{GOLD2}">$297</span></div>
<div style="border-top:1.5px solid rgba(230,204,133,.4);margin-top:16px;padding-top:14px;font:700 30px In;color:{GOLD2}">you save $91 a month = $1,092 a year</div></div>
<div style="position:absolute;left:80px;right:80px;top:1010px;font:600 26px In;color:#fff">holiday price ends {DEAL_END}. message us for the code.</div>
<div style="position:absolute;right:70px;bottom:70px;font:600 24px In;color:{GOLD2};background:rgba(10,6,20,.88);padding:10px 16px;border-radius:10px">groundwerxdigital.com/learn-more</div>""", BG("bg_confetti"))

# Thu Dec 31: last day (fireworks + champagne)
P["d9_thu_last_day.jpg"] = pg(f"""
<div style="position:absolute;left:80px;top:330px;width:620px"><div class=lab style="color:{GOLD2}">new year&rsquo;s eve</div>
<div class=serif style="font-size:104px;color:#fff;margin-top:20px">last day for <span style="color:{GOLD2}">holiday pricing.</span></div>
<div style="margin-top:24px">{badge("over 30% off ends at midnight")}</div></div>
{img("champagne.png", 740, 330, 260)}
<div style="position:absolute;left:80px;right:80px;top:790px">{duo("#fff", "#dfe5ee", "#a9b4c6", hats=False)}</div>
<div style="position:absolute;left:80px;right:80px;top:960px;font:500 29px/1.45 In;color:#fff">walk into 2027 with an online presence<br>that works as hard as you do.</div>
{foot("#fff")}""", FW_BG)

# Fri Jan 1: Happy New Year (fireworks + champagne + popper)
P["d10_fri_happy_new_year.jpg"] = pg(f"""{PLATE("rgba(6,18,14,.92)")}
<div style="position:absolute;left:0;right:0;top:280px;text-align:center">
<div class=lab style="color:{GOLD2}">happy new year</div>
<div class=h style="font-size:290px;color:{GOLD2};line-height:.85;margin-top:24px">2027</div>
<div style="font:500 34px/1.5 In;color:#dfe5ee;margin-top:40px">here&rsquo;s to a year of full schedules<br>and phones that keep ringing.</div>
<div class=hand style="font-size:60px;color:#fff;margin-top:24px">&ndash; Tyler &amp; Cade</div></div>
{img("champagne.png", 440, 930, 200)}""", BG("bg_deco"))

async def main():
    only = sys.argv[1:]
    async with async_playwright() as p:
        b = await p.chromium.launch(); page = await b.new_page(viewport={"width": 1080, "height": 1350})
        for name, html in P.items():
            if only and name not in only: continue
            f = TMP / (name[:-4] + ".html"); f.write_text(html)
            await page.goto(f.as_uri()); await page.evaluate("document.fonts.ready"); await page.wait_for_timeout(400)
            png = TMP / (name[:-4] + ".png"); await page.screenshot(path=str(png))
            Image.open(png).convert("RGB").save(OUT / name, quality=86); print("wrote", name)
        await b.close()
if __name__ == "__main__":
    asyncio.run(main())
