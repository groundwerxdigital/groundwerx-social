"""Website offer creatives (Dec 21, 2026), styled after the running Meta ads.
Offer facts must match groundwerxdigital.com/learn-more exactly: $650, first month included, then $97/month;
custom 10-15 page website; hosting, maintenance & ongoing support included; checkout online (Stripe).
No drawn buttons (Meta: no fake clickable UI). No timelines. No Google logo. No reviews without consent.
Usage: python3 templates/offer_creatives_dec21.py -> images/offer/*.jpg
"""
import asyncio, pathlib, sys
from playwright.async_api import async_playwright
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "templates"))
_argv = sys.argv; sys.argv = [_argv[0], "__import_only__"]
import looks_library as L
sys.argv = _argv

OUT = ROOT / "images/offer"; OUT.mkdir(parents=True, exist_ok=True)
TMP = ROOT / "templates/_tmp_offer"; TMP.mkdir(exist_ok=True)
CSS = L.CSS + """
.h{font-family:In;font-weight:700;letter-spacing:-.04em;line-height:.98;color:#0B0B0B}
.g{color:#A8852F}
.lab{font:700 20px In;letter-spacing:.22em;color:#8a6f28;text-transform:uppercase}
"""
BG = "linear-gradient(180deg,#EFE9DC,#E4DCCB)"
def pg(inner, bg=BG):
    return f"""<!doctype html><html><head><meta charset=utf-8><style>{CSS}</style></head>
<body><div class=pg style="background:{bg}">{inner}</div></body></html>"""
def bar(line1="custom 10&ndash;15 page website", line2="first month included, then $97/month"):
    return f"""<div style="position:absolute;left:0;right:0;bottom:0;height:250px;background:#0B0B0B;padding:44px 80px 0">
<div style="display:flex;align-items:center;gap:30px">
<div class=h style="font-size:104px;color:#D9BF72">$650</div>
<div style="font:500 26px/1.4 In;color:#d8d2c4">{line1}<br><span style="color:#fff;font-weight:700">{line2}</span></div></div>
<div style="display:flex;justify-content:space-between;align-items:center;margin-top:26px">
<img src="{L.LOGO}" style="height:44px;mix-blend-mode:lighten">
<div style="font:600 24px In;color:#D9BF72">groundwerxdigital.com/learn-more</div></div></div>"""

def bar_learn():
    return f"""<div style="position:absolute;left:0;right:0;bottom:0;height:330px;background:#0B0B0B;padding:40px 80px 0">
<div style="font:600 22px In;letter-spacing:.2em;color:#b9b2a2;text-transform:uppercase">all the details are on our Learn More page</div>
<div style="font:500 28px/1.4 In;color:#fff;margin-top:12px">what&rsquo;s included, sites we&rsquo;ve built, and checkout:</div>
<div style="display:flex;align-items:center;gap:18px;margin-top:20px">
<svg width="46" height="46" viewBox="0 0 24 24"><path d="M4 12h14M13 6l6 6-6 6" fill="none" stroke="#D9BF72" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>
<div style="font:700 50px In;letter-spacing:-.02em;color:#D9BF72">groundwerxdigital.com/learn-more</div></div>
<div style="position:absolute;left:80px;bottom:44px"><img src="{L.LOGO}" style="height:44px;mix-blend-mode:lighten"></div>
<div style="position:absolute;right:80px;bottom:52px;font:500 24px In;color:#b9b2a2">$650 &middot; first month included, then $97/month</div></div>"""

P = {}

# ---------- 1. INVOICE: a custom website for $650 ----------
items = [("Custom design &middot; 10&ndash;15 pages", "INCLUDED"), ("Hosting", "INCLUDED"),
         ("Maintenance &amp; support", "INCLUDED"), ("First month", "INCLUDED")]
irows = "".join(f'<div style="display:flex;justify-content:space-between;padding:17px 0;border-bottom:1.5px solid #e6dfcf"><span style="font:500 30px In;color:#1a1814">{a}</span><span style="font:700 20px In;letter-spacing:.16em;color:#A8852F;align-self:center">{b}</span></div>' for a, b in items)
P["offer_1_invoice.jpg"] = pg(f"""
<div style="position:absolute;left:80px;right:80px;top:84px"><div class=lab>for local business owners</div>
<div class=h style="font-size:104px;margin-top:22px">A custom website<br>for <span class=g>$650.</span></div></div>
<div style="position:absolute;left:100px;right:100px;top:390px;background:#FBF9F4;border-radius:14px;padding:38px 46px 36px;box-shadow:0 24px 60px rgba(60,45,10,.16);transform:rotate(-1.2deg)">
<div style="display:flex;justify-content:space-between;font:700 19px In;letter-spacing:.22em;color:#8d8676"><span>INVOICE</span><span>GROUNDWERX DIGITAL</span></div>
<div style="margin-top:14px">{irows}</div>
<div style="display:flex;justify-content:space-between;align-items:flex-end;margin-top:24px">
<div style="border:3px solid #A8852F;color:#A8852F;font:700 22px/1.2 In;letter-spacing:.06em;padding:12px 16px;border-radius:8px;transform:rotate(-5deg);text-transform:uppercase">no sales call.<br>check out online.</div>
<div style="text-align:right"><div style="font:700 18px In;letter-spacing:.2em;color:#8d8676">TOTAL TODAY</div>
<div class=h style="font-size:96px">$650</div><div style="font:500 22px In;color:#6b6352">then $97/month</div></div></div></div>
{bar_learn()}""")

# ---------- 2. REAL SITES WE'VE BUILT (names and towns as listed on /learn-more) ----------
clients = [("Nerea Cleaning Services", "Madison, WI"), ("Simon Inc Electrical Contractors", "Prior Lake, MN"),
           ("Blilie Construction", "Twin Cities, MN"), ("A-Line Shine", "Lakeville, MN"), ("Fox Heating &amp; Air", "Faribault, MN")]
crows = "".join(f"""<div style="display:flex;justify-content:space-between;align-items:center;background:#FBF9F4;border-radius:14px;padding:22px 30px;margin-bottom:14px;box-shadow:0 8px 24px rgba(60,45,10,.08)">
<span style="font:700 32px In;letter-spacing:-.02em;color:#0B0B0B">{n}</span><span style="font:500 24px In;color:#6b6352">{t}</span></div>""" for n, t in clients)
P["offer_2_real_sites.jpg"] = pg(f"""
<div style="position:absolute;left:80px;right:80px;top:84px"><div class=lab>real sites we&rsquo;ve built</div>
<div class=h style="font-size:96px;margin-top:22px">Local businesses.<br><span class=g>Real websites.</span></div></div>
<div style="position:absolute;left:80px;right:80px;top:380px">{crows}
<div style="font:500 26px In;color:#3b382f;margin-top:20px">see every one live at the link below. yours could be next.</div></div>
{bar()}""")

# ---------- 3. WHAT $97/MONTH COVERS ----------
cov = [("Hosting", "your site stays online. no tech stuff on your plate."),
       ("Maintenance", "updates and fixes handled for you."),
       ("Ongoing support", "need a change? message us. you talk to Tyler or Cade.")]
covr = "".join(f"""<div style="display:flex;gap:26px;align-items:flex-start;padding:26px 0;border-bottom:1.5px solid #d6cdb8">
<div style="width:52px;height:52px;border-radius:50%;background:#0B0B0B;color:#D9BF72;font:700 28px In;display:flex;align-items:center;justify-content:center;flex:none">&#10003;</div>
<div><div style="font:700 40px In;letter-spacing:-.02em;color:#0B0B0B">{a}</div><div style="font:400 27px/1.4 In;color:#4a463d;margin-top:6px">{b}</div></div></div>""" for a, b in cov)
P["offer_3_monthly.jpg"] = pg(f"""
<div style="position:absolute;left:80px;right:80px;top:84px"><div class=lab>after launch</div>
<div class=h style="font-size:100px;margin-top:22px">We don&rsquo;t build it<br>and <span class=g>disappear.</span></div></div>
<div style="position:absolute;left:80px;right:80px;top:410px">
<div style="font:600 28px In;color:#3b382f">$97/month after your first month covers:</div>{covr}</div>
{bar("custom website built, first month included.", "then $97/month. no surprises.")}""")

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); page = await b.new_page(viewport={"width": 1080, "height": 1350})
        for name, html in P.items():
            f = TMP / (name[:-4] + ".html"); f.write_text(html)
            await page.goto(f.as_uri()); await page.evaluate("document.fonts.ready"); await page.wait_for_timeout(300)
            png = TMP / (name[:-4] + ".png"); await page.screenshot(path=str(png))
            Image.open(png).convert("RGB").save(OUT / name, quality=86); print("wrote", name)
        await b.close()
asyncio.run(main())
