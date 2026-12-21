"""Holiday deal posts v2 (Dec 21, 2026): every post focused on the two holiday deals. Ends Dec 31.
Official pricing (strategy.md "Pricing and packages"):
  Website Package  $650 upfront + $97/month  -> holiday $450 upfront (save $200, 30.8%)
  Full Service     $800 upfront + $297/month -> holiday $550 upfront (save $250, 31.3%)
  Monthly prices don't change. Separately: 4 x $97 = $388/month; bundle $297 -> save $91/month, $1,092/year, 23.5%.
  Holiday: Full Service is only $100 more upfront than the Website Package.
Claim the deal: send us a message for the discount code. No receipts (Tyler, Dec 21).
Usage: python3 templates/holiday_v2.py [file.jpg ...] -> images/2026-12-holiday-v2/
"""
import asyncio, pathlib, sys
from playwright.async_api import async_playwright
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "templates"))
from holiday_build import (L, pg, flake, SNOW, hat, bow, lights, confetti, PINE, PINE2, RED, CREAM, GOLD, GOLD2, NAVY, DEAL_END, P as OLD)

OUT = ROOT / "images/2026-12-holiday-v2"; OUT.mkdir(parents=True, exist_ok=True)
TMP = ROOT / "templates/_tmp_holiday_v2"; TMP.mkdir(exist_ok=True)
PINE_BG = f"radial-gradient(ellipse 900px 800px at 30% 30%,#22503d,{PINE} 55%,{PINE2})"
NAVY_BG = f"radial-gradient(ellipse 900px 800px at 70% 20%,#1d3150,{NAVY} 60%,#080f1c)"
SNOWC = "".join(flake(x, y, z, o) for x, y, z, o in [(30, 170, 30, .3), (820, 300, 26, .25), (40, 520, 28, .2), (980, 640, 30, .22), (520, 40, 22, .25)])
CODE = "send us a message for your holiday discount code"

def was(v, sz, c="#9fb5a8"):
    return f'<span style="font:600 {sz}px In;color:{c};text-decoration:line-through;text-decoration-thickness:{max(3,sz//12)}px;text-decoration-color:{RED};white-space:nowrap">${v}</span>'
def badge(t, bg=RED, c="#fff", fs=23):
    return f'<span style="display:inline-block;background:{bg};color:{c};font:700 {fs}px In;letter-spacing:.04em;padding:10px 18px;border-radius:999px;text-transform:uppercase;white-space:nowrap">{t}</span>'
def arrow_url(c=GOLD2, fs=36):
    return f'<div style="display:flex;align-items:center;gap:14px;margin-top:10px"><svg width="34" height="34" viewBox="0 0 24 24"><path d="M4 12h14M13 6l6 6-6 6" fill="none" stroke="{c}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg><span style="font:700 {fs}px In;letter-spacing:-.01em;color:{c}">groundwerxdigital.com/learn-more</span></div>'
def foot(c=CREAM, c2=GOLD2, cta=CODE):
    return f'<div style="position:absolute;left:80px;right:80px;bottom:150px"><div style="font:600 30px In;color:{c}">{cta}</div>{arrow_url(c2)}</div>'
def cnt(n, tot=5, c="#9fb5a8"):
    return f'<div style="position:absolute;right:80px;top:84px;font:600 22px In;letter-spacing:.26em;color:{c}">{n} / {tot}</div>'

WEB = ["custom, professionally designed website", "mobile-friendly design", "hosting &amp; maintenance", "ongoing website support"]
EXTRA = [("Missed Call Text Back", "can&rsquo;t pick up? the caller gets a text back automatically."),
         ("Review Automation", "every customer gets asked for a review, automatically."),
         ("Google Business Profile", "kept optimized, so it&rsquo;s easier for people nearby to find you.")]

P = {}

# ===================== THIS WEEK (Christmas) =====================
# Mon Dec 21: website gift, $450
P["d1_mon_website_450.jpg"] = pg(f"""{SNOW}
<div style="position:absolute;left:930px;top:0;bottom:0;width:70px;background:linear-gradient(90deg,#8a1c25,{RED} 30%,#c23a44 50%,{RED} 70%,#8a1c25)"></div>
{bow(965, 150, 1.05)}
<div style="position:absolute;left:80px;top:96px;width:560px">
<div class=lab style="color:{GOLD2}">our christmas gift</div>
<div class=serif style="font-size:100px;color:{CREAM};margin-top:26px">a professional website for</div>
<div style="display:flex;align-items:flex-end;gap:18px;margin-top:20px"><div class=h style="font-size:180px;color:{GOLD2};line-height:.8">$450</div>
<div style="font:600 28px/1.2 In;color:#cfdcd3;margin-bottom:8px">upfront</div></div>
<div style="display:flex;align-items:center;gap:18px;margin-top:22px">{was(650, 48)}{badge("save $200 &middot; over 30% off")}</div></div>
<div style="position:absolute;left:660px;top:330px;width:230px;height:300px;transform:rotate(-6deg);transform-origin:50% 0">
<svg style="position:absolute;left:105px;top:-150px" width="30" height="160"><path d="M15 0 C 5 50, 25 100, 15 160" stroke="{CREAM}" stroke-width="2.5" fill="none"/></svg>
<div style="position:absolute;inset:0;background:{CREAM};clip-path:polygon(25% 0,75% 0,100% 16%,100% 100%,0 100%,0 16%);padding:74px 22px 20px;box-shadow:0 10px 30px rgba(0,0,0,.35)">
<div style="position:absolute;left:50%;top:24px;width:22px;height:22px;margin-left:-11px;border-radius:50%;background:{PINE2}"></div>
<div class=hand style="font-size:38px;color:#2a2a2a;line-height:1.15">To: local<br>businesses</div>
<div class=hand style="font-size:38px;color:{RED};line-height:1.15;margin-top:16px">From:<br>Tyler &amp; Cade</div></div></div>
<div style="position:absolute;left:80px;right:200px;top:730px;font:600 32px/1.4 In;color:{CREAM}">then $97/month for hosting, maintenance and support. no long-term contract.</div>
<div style="position:absolute;left:80px;right:200px;top:840px;font:500 30px/1.45 In;color:#cfdcd3">look as good online as you do in person. ends {DEAL_END}.</div>
{foot()}""", PINE_BG)

# Tue Dec 22: Full Service, the whole package wrapped up, $550
orn = lambda t, s, c: f'<div style="display:flex;align-items:flex-start;gap:20px;margin-bottom:20px"><svg width="46" height="54" viewBox="0 0 54 62" style="flex:none"><rect x="20" y="0" width="14" height="10" rx="2" fill="{GOLD}"/><circle cx="27" cy="35" r="24" fill="{c}"/><ellipse cx="19" cy="27" rx="6" ry="9" fill="#fff" opacity=".35"/></svg><div><div style="font:700 32px In;letter-spacing:-.01em;color:#1d1d1d">{t}</div><div style="font:400 24px In;color:#555;margin-top:2px">{s}</div></div></div>'
P["d2_tue_fullservice_550.jpg"] = pg(f"""{lights(0)}
<div style="position:absolute;left:80px;top:170px">
<div class=lab style="color:{RED}">the whole package, wrapped up</div>
<div class=serif style="font-size:92px;color:{PINE};margin-top:20px">your whole online<br>presence, handled.</div></div>
<div style="position:absolute;left:80px;right:80px;top:450px">
{orn("A professional website", "hosting, maintenance and support included", RED)}
{"".join(orn(t, s, c) for (t, s), c in zip(EXTRA, [PINE, GOLD, RED]))}</div>
<div style="position:absolute;left:80px;right:80px;top:890px;background:{PINE};border-radius:22px;padding:30px 36px;display:flex;justify-content:space-between;align-items:center">
{hat(-30, -60, 110)}
<div><div style="font:700 20px In;letter-spacing:.2em;color:{GOLD2}">FULL SERVICE &middot; BEST VALUE</div>
<div style="display:flex;align-items:flex-end;gap:16px;margin-top:8px"><div class=h style="font-size:110px;color:#fff;line-height:.82">$550</div><div style="font:600 24px In;color:#cfdcd3">upfront</div>{was(800, 36, "#9fb5a8")}</div>
<div style="font:600 28px In;color:{CREAM};margin-top:12px">then $297/month &middot; no long-term contract</div></div>
<div style="text-align:right">{badge("save $250")}<div style="font:600 22px In;color:{GOLD2};margin-top:10px">over 30% off</div></div></div>
<div style="position:absolute;right:80px;bottom:78px;text-align:right;font:600 25px/1.4 In;color:{PINE}">{CODE}<br><span style="color:{RED}">ends {DEAL_END} &middot; groundwerxdigital.com/learn-more</span></div>""",
f"linear-gradient(180deg,#FBF7EE,{CREAM})", "ink")

# Wed Dec 23: comparison carousel (5)
card = "background:#FBF7EE;border-radius:22px;box-shadow:0 20px 50px rgba(0,0,0,.35)"
P["d3_wed_compare_1.jpg"] = pg(f"""{SNOWC}{cnt(1)}
<div style="position:absolute;left:80px;top:84px" class=lab><span style="color:{GOLD2}">two holiday deals</span></div>
<div style="position:absolute;left:80px;right:80px;top:200px"><div class=serif style="font-size:130px;color:{CREAM}">which one&rsquo;s<br>right for you?</div></div>
<div style="position:absolute;left:80px;right:80px;top:620px;display:flex;gap:24px">
<div style="flex:1;{card};padding:34px 32px"><div class=lab style="color:#6b6b6b">website package</div><div class=h style="font-size:100px;color:{PINE};margin-top:14px">$450</div><div style="margin-top:8px">{was(650, 34, "#999")} <span style="font:500 22px In;color:#666">upfront</span></div></div>
<div style="flex:1;{card};padding:34px 32px;box-shadow:0 0 0 5px {GOLD},0 20px 50px rgba(0,0,0,.35)"><div class=lab style="color:{RED}">full service</div><div class=h style="font-size:100px;color:{PINE};margin-top:14px">$550</div><div style="margin-top:8px">{was(800, 34, "#999")} <span style="font:500 22px In;color:#666">upfront</span></div></div></div>
<div style="position:absolute;left:80px;right:80px;top:960px;font:600 34px In;color:{CREAM}">over 30% off both, through {DEAL_END}. <span style="color:{GOLD2}">swipe &rarr;</span></div>""", PINE_BG)

def pkg_card(name, price, reg, monthly, items, who, best=False):
    li = "".join(f'<div style="display:flex;gap:12px;padding:14px 0;font:500 27px/1.3 In;color:#2a2a2a"><span style="color:{RED};font-weight:700">&#10003;</span><span>{t}</span></div>' for t in items)
    top = f'<div style="position:absolute;top:-22px;left:50%;transform:translateX(-50%)">{badge("best value", GOLD, "#1d1d1d", 20)}</div>' if best else ""
    ring = f"box-shadow:0 0 0 5px {GOLD},0 20px 50px rgba(0,0,0,.35)" if best else ""
    return f"""<div style="position:relative;flex:1;{card};{ring};padding:44px 30px 34px;display:flex;flex-direction:column">{top}
<div class=lab style="color:{RED if best else '#6b6b6b'}">{name}</div>
<div style="display:flex;align-items:flex-end;gap:10px;margin-top:16px"><div class=h style="font-size:92px;color:{PINE};line-height:.82">${price}</div>{was(reg, 30, "#999")}</div>
<div style="font:600 22px In;color:#666;margin-top:6px">upfront</div>
<div style="font:700 34px In;color:#1d1d1d;margin-top:16px">+ ${monthly}/month</div>
<div style="border-top:2px dashed #ddd3bd;margin:18px 0 8px"></div>{li}
<div style="font:600 24px/1.35 In;color:#6b6b6b;margin-top:auto;padding-top:20px">{who}</div></div>"""
P["d3_wed_compare_2.jpg"] = pg(f"""{SNOWC}{cnt(2)}
<div style="position:absolute;left:80px;top:84px" class=lab><span style="color:{GOLD2}">side by side</span></div>
<div style="position:absolute;left:60px;right:60px;top:170px;height:840px;display:flex;gap:22px;align-items:stretch">
{pkg_card("website package", 450, 650, 97, ["custom, professional website", "mobile-friendly design", "hosting &amp; maintenance", "ongoing support"], "for businesses that need a better website.")}
{pkg_card("full service", 550, 800, 297, ["everything in Website, plus:", "missed call text back", "review automation", "Google Business Profile optimization"], "for businesses that want everything working together.", True)}</div>
<div style="position:absolute;left:80px;right:80px;bottom:150px;font:500 26px In;color:#cfdcd3">holiday prices through {DEAL_END}. no long-term contracts on either.</div>""", PINE_BG)

row = lambda t, s: f'<div style="display:flex;gap:24px;align-items:flex-start;padding:34px 0;border-bottom:1.5px solid rgba(246,240,227,.2)"><div style="width:46px;height:46px;border-radius:50%;background:{GOLD2};color:{PINE};font:700 26px In;display:flex;align-items:center;justify-content:center;flex:none">+</div><div><div style="font:700 42px In;color:#fff">{t}</div><div style="font:400 29px/1.4 In;color:#cfdcd3;margin-top:6px">{s}</div></div></div>'
P["d3_wed_compare_3.jpg"] = pg(f"""{SNOWC}{cnt(3)}
<div style="position:absolute;left:80px;top:84px" class=lab><span style="color:{GOLD2}">this holiday</span></div>
<div style="position:absolute;left:80px;right:80px;top:170px"><div class=serif style="font-size:110px;color:{CREAM}">only <span style="color:{GOLD2}">$100 more</span><br>upfront gets you:</div></div>
<div style="position:absolute;left:80px;right:80px;top:480px">{"".join(row(t, s) for t, s in EXTRA)}</div>
<div style="position:absolute;left:80px;right:80px;top:1020px;font:500 26px/1.4 In;color:#cfdcd3">$550 vs. $450 upfront with holiday pricing. full service is $297/month, website is $97/month.</div>""", PINE_BG)

bar = lambda w, segs, col: f'<div style="display:flex;height:84px;width:{w}px;border-radius:14px;overflow:hidden;gap:4px">' + "".join(f'<div style="flex:1;background:{col};display:flex;align-items:center;justify-content:center;font:700 24px In;color:{PINE}">{s}</div>' for s in segs) + '</div>'
P["d3_wed_compare_4.jpg"] = pg(f"""{SNOWC}{cnt(4)}
<div style="position:absolute;left:80px;top:84px" class=lab><span style="color:{GOLD2}">the monthly math</span></div>
<div style="position:absolute;left:80px;right:80px;top:170px"><div class=serif style="font-size:110px;color:{CREAM}">bundle it.<br><span style="color:{GOLD2}">save every month.</span></div></div>
<div style="position:absolute;left:80px;right:80px;top:500px">
<div style="font:600 28px In;color:#cfdcd3">each service bought separately</div>
<div style="display:flex;align-items:center;gap:24px;margin-top:14px">{bar(700, ["$97","$97","$97","$97"], "#9fb5a8")}<div class=h style="font-size:52px;color:#9fb5a8">$388</div></div>
<div style="font:600 28px In;color:{CREAM};margin-top:40px">full service package</div>
<div style="display:flex;align-items:center;gap:24px;margin-top:14px">{bar(536, ["all four services"], GOLD2)}<div class=h style="font-size:52px;color:{GOLD2}">$297</div></div></div>
<div style="position:absolute;left:80px;right:80px;top:900px;display:flex;gap:16px;flex-wrap:wrap">{badge("save $91/month", RED, "#fff", 26)}{badge("$1,092 a year", RED, "#fff", 26)}{badge("over 23% off", RED, "#fff", 26)}</div>
<div style="position:absolute;left:80px;right:80px;top:1000px;font:500 24px In;color:#cfdcd3">per month, compared to buying each service separately.</div>""", PINE_BG)

P["d3_wed_compare_5.jpg"] = pg(f"""{SNOWC}{cnt(5)}
<div style="position:absolute;left:80px;right:80px;top:150px">
<div class=lab style="color:{GOLD2}">ends {DEAL_END}</div>
<div class=serif style="font-size:120px;color:{CREAM};margin-top:20px">ready to<br>claim yours?</div>
<div style="font:600 36px/1.45 In;color:#fff;margin-top:40px">send us a message for your holiday discount code.</div>
<div style="font:500 30px/1.45 In;color:#cfdcd3;margin-top:24px">not sure which one fits? ask us. you&rsquo;ll talk to Tyler or Cade, not a sales team.</div></div>
<div style="position:absolute;left:80px;right:80px;top:820px;display:flex;gap:16px;flex-wrap:wrap">{badge("website $450 upfront", GOLD2, PINE, 26)}{badge("full service $550 upfront", GOLD2, PINE, 26)}</div>
<div style="position:absolute;left:80px;right:80px;bottom:150px"><div style="font:600 28px In;color:{CREAM}">all the details:</div>{arrow_url()}</div>""", PINE_BG)

# Thu Dec 24: note from the brothers (both deals)
P["d4_thu_note_brothers.jpg"] = pg(f"""{SNOW}
<div style="position:absolute;left:110px;right:110px;top:110px;bottom:200px;background:{CREAM};border-radius:10px;transform:rotate(-1.5deg);box-shadow:0 30px 60px rgba(0,0,0,.4);padding:70px 70px 0">
<div style="position:absolute;left:24px;right:24px;top:24px;bottom:24px;border:2px solid {GOLD};border-radius:6px"></div>
{hat(640, -60, 150, 12)}
<div class=lab style="color:{RED}">a note from the brothers</div>
<div class=serif style="font-size:78px;color:{PINE};margin-top:22px">merry christmas eve.</div>
<div class=hand style="font-size:44px;line-height:1.25;color:#2a2a2a;margin-top:28px">To every business owner who trusted two brothers with their website this year: thank you. It means more than you know.<br><br>And if a new website is on your list for 2027, we&rsquo;re paying it forward with over 30% off both packages through {DEAL_END}.</div>
<div class=hand style="font-size:58px;color:{RED};margin-top:20px">&ndash; Tyler &amp; Cade</div>
<div style="position:absolute;left:70px;right:70px;bottom:62px;border-top:2px dashed #d9cfb8;padding-top:26px">
<div style="display:flex;gap:14px;flex-wrap:wrap">{badge("website $450 <s>$650</s>", RED, "#fff", 22)}{badge("full service $550 <s>$800</s>", PINE, "#fff", 22)}</div>
<div style="font:600 24px In;color:{PINE};margin-top:14px">upfront prices &middot; message us for the code</div></div></div>
<div style="position:absolute;right:80px;bottom:88px;font:600 26px In;color:{GOLD2}">details: groundwerxdigital.com/learn-more</div>""",
f"radial-gradient(ellipse 900px 800px at 50% 30%,#b8323c,{RED} 50%,#7d1a22)")

# Fri Dec 25: Merry Christmas card (unchanged)
P["d5_fri_merry_christmas.jpg"] = OLD["h5_merry_christmas.jpg"]

# ===================== NEXT WEEK (New Year) =====================
def duo(c1=CREAM, sub="#cfdcd3", wasc="#9fb5a8"):
    blk = lambda n, p, r, m: f'<div style="flex:1"><div class=lab style="color:{GOLD2}">{n}</div><div style="display:flex;align-items:flex-end;gap:12px;margin-top:10px"><div class=h style="font-size:96px;color:{c1};line-height:.82">${p}</div>{was(r, 32, wasc)}</div><div style="font:500 23px In;color:{sub};margin-top:8px">upfront, then ${m}/month</div></div>'
    return f'<div style="display:flex;gap:30px">{blk("website", 450, 650, 97)}{blk("full service", 550, 800, 297)}</div>'

# Mon Dec 28: still time (calendar)
P["d6_mon_still_time.jpg"] = pg(f"""{SNOW}
<div style="position:absolute;left:80px;top:96px;width:540px"><div class=lab style="color:{GOLD2}">holiday pricing</div>
<div class=serif style="font-size:110px;color:{CREAM};margin-top:24px">there&rsquo;s still time.</div>
<div style="margin-top:28px">{badge("over 30% off both packages")}</div></div>
<div style="position:absolute;left:660px;top:150px;width:320px;height:400px;background:#fff;border-radius:14px;box-shadow:0 30px 60px rgba(0,0,0,.45);overflow:hidden;transform:rotate(4deg)">
<div style="height:104px;background:{RED};display:flex;align-items:center;justify-content:center;font:700 52px In;letter-spacing:.12em;color:#fff">DEC</div>
<div class=h style="font-size:210px;color:#1d1d1d;text-align:center;margin-top:28px">31</div></div>
{hat(830, 70, 140, 16)}
<div style="position:absolute;left:80px;right:80px;top:640px">{duo()}</div>
<div style="position:absolute;left:80px;right:80px;top:880px;font:500 30px/1.45 In;color:{CREAM}">walk into the new year looking as good online as you do in person.</div>
{foot()}""", PINE_BG)

# Tue Dec 29: New Year's resolution, Full Service
P["d7_tue_resolution.jpg"] = pg(f"""{confetti(3)}
<div style="position:absolute;left:80px;top:96px"><div class=lab style="color:{GOLD2}">new year&rsquo;s resolution</div>
<div class=serif style="font-size:104px;color:#fff;margin-top:24px">stop doing your<br><span style="color:{GOLD2}">own marketing.</span></div>
<div style="font:500 30px In;color:#c9d1de;margin-top:22px">be ready before the busy season. Full Service handles it all:</div></div>
<div style="position:absolute;left:80px;right:80px;top:530px">{"".join(f'<div style="display:flex;align-items:center;gap:22px;padding:16px 0;border-bottom:1.5px solid rgba(230,204,133,.3)"><span style="width:16px;height:16px;border-radius:50%;background:{GOLD2};flex:none"></span><span style="font:600 33px In;color:#fff">{t}</span></div>' for t in ["a professional website, hosted &amp; maintained", "missed call text back", "review automation", "Google Business Profile optimization"])}</div>
<div style="position:absolute;left:80px;right:80px;top:910px;display:flex;align-items:flex-end;gap:18px">
<div class=h style="font-size:130px;color:{GOLD2};line-height:.82">$550</div>{was(800, 40, "#8f9bb0")}<div style="font:600 26px/1.35 In;color:#c9d1de">upfront<br>then $297/month</div></div>
<div style="position:absolute;left:80px;right:80px;top:1060px">{badge("save $250 &middot; holiday pricing ends " + DEAL_END)}</div>
<div style="position:absolute;right:80px;bottom:78px;font:600 24px In;color:#fff;text-align:right">message us for the code<br><span style="color:{GOLD2}">groundwerxdigital.com/learn-more</span></div>""", NAVY_BG)

# Wed Dec 30: bundle math (big numbers, no receipt)
P["d8_wed_bundle_math.jpg"] = pg(f"""{confetti(12, 40)}
<div style="position:absolute;left:80px;top:96px"><div class=lab style="color:{GOLD2}">full service, by the numbers</div>
<div class=serif style="font-size:100px;color:#fff;margin-top:24px">four services.<br><span style="color:{GOLD2}">one lower price.</span></div></div>
<div style="position:absolute;left:80px;right:80px;top:480px;display:grid;grid-template-columns:1fr 1fr;gap:22px">
{"".join(f'<div style="background:rgba(255,255,255,.06);border:1.5px solid rgba(230,204,133,.35);border-radius:22px;padding:30px 30px"><div class=h style="font-size:84px;color:{GOLD2}">{n}</div><div style="font:500 25px/1.35 In;color:#c9d1de;margin-top:10px">{t}</div></div>' for n, t in [("$91", "saved every month vs. buying each service separately"), ("$1,092", "saved a year vs. buying each service separately"), ("$100", "more upfront than the Website Package, with holiday pricing"), ("0", "long-term contracts")])}</div>
<div style="position:absolute;left:80px;right:80px;top:1020px;font:600 28px In;color:#fff">$550 <span style="text-decoration:line-through;text-decoration-color:{RED};color:#8f9bb0">$800</span> upfront, then $297/month. ends {DEAL_END}.</div>
<div style="position:absolute;right:80px;bottom:78px;font:600 24px In;color:#fff;text-align:right">message us for the code<br><span style="color:{GOLD2}">groundwerxdigital.com/learn-more</span></div>""", NAVY_BG)

# Thu Dec 31: last day (clock)
ticks = "".join(f'<line x1="0" y1="-118" x2="0" y2="{-100 if i%3==0 else -108}" stroke="#1d1d1d" stroke-width="{5 if i%3==0 else 2}" transform="rotate({i*30})"/>' for i in range(12))
P["d9_thu_last_day.jpg"] = pg(f"""{confetti(9, 50)}
<div style="position:absolute;left:80px;top:96px;width:560px"><div class=lab style="color:{GOLD2}">new year&rsquo;s eve</div>
<div class=serif style="font-size:110px;color:#fff;margin-top:24px">last day for <span style="color:{GOLD2}">holiday pricing.</span></div>
<div style="margin-top:26px">{badge("over 30% off ends at midnight")}</div></div>
<svg style="position:absolute;left:670px;top:170px;filter:drop-shadow(0 30px 40px rgba(0,0,0,.5))" width="320" height="320" viewBox="-130 -130 260 260">
<circle r="128" fill="{GOLD}"/><circle r="116" fill="#FBF7EE"/>{ticks}
<line x1="0" y1="0" x2="0" y2="-70" stroke="#1d1d1d" stroke-width="9" stroke-linecap="round"/>
<line x1="0" y1="0" x2="-8" y2="-98" stroke="#1d1d1d" stroke-width="5" stroke-linecap="round"/><circle r="8" fill="{RED}"/></svg>
<div style="position:absolute;left:80px;right:80px;top:640px">{duo("#fff", "#c9d1de", "#8f9bb0")}</div>
<div style="position:absolute;left:80px;right:80px;top:880px;font:500 30px/1.45 In;color:#fff">walk into 2027 with a website, and a whole online presence, that works as hard as you do.</div>
{foot("#fff")}""", NAVY_BG)

# Fri Jan 1: Happy New Year card (unchanged)
P["d10_fri_happy_new_year.jpg"] = OLD["h9_happy_new_year.jpg"]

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
