import json, re, os
here = os.path.dirname(os.path.abspath(__file__))
c = json.load(open(os.path.join(here, 'content.json')))
real = open(os.path.join(here, '..', 'ziad-khalil-clinic-real', 'index.html'), encoding='utf8').read()
BOOK = re.search(r'class="btn btn-wa js-wa-book" href="([^"]+)"', real).group(1)
PHOTOS = re.search(r'class="btn btn-wa js-wa-photos" href="([^"]+)"', real).group(1)
WA = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="%s"/></svg>' % c['wa']
CLOCK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="8.6"/><path d="M12 7.2V12l3.4 2"/></svg>'
ARR = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M19 12H5M11 6l-6 6 6 6"/></svg>'
NUM = ['٠١', '٠٢', '٠٣', '٠٤', '٠٥']
LOGO = '../ziad-khalil-clinic-real/assets/'
HEAD = """<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>%(title)s</title>
<meta name="robots" content="noindex" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Almarai:wght@700;800&family=Cairo:wght@400;600;700;800;900&family=Cormorant+Garamond:wght@500;600&display=swap" rel="stylesheet" />
<style>
%(css)s
@media(max-width:380px){.hours{grid-template-columns:1fr!important;gap:8px!important}.hours .cl,.hours>svg{display:none!important}.only{white-space:nowrap;justify-self:start}.hours b{white-space:nowrap!important}}
</style>
</head>
<body>
%(body)s
</body>
</html>
"""
BASE = """*,*::before,*::after{box-sizing:border-box}
html{scrollbar-width:none}html::-webkit-scrollbar{width:0;height:0}
body{margin:0;font-family:'Cairo',system-ui,sans-serif;line-height:1.7;-webkit-font-smoothing:antialiased}
img{display:block;max-width:100%}
a{color:inherit;text-decoration:none}
svg{display:block}
"""

# ------------------------------------------------ V4: deep green, editorial, horizontal cards
CSS4 = BASE + """
:root{--g:#16302A;--g2:#1F4037;--sand:#EFE6D3;--gold:#D4B16A;--ink:#10201C;--mut:#9DB3AA}
body{background:var(--sand);color:var(--ink)}
.hero{background:var(--g);color:#F4EEDF;padding:0 0 46px;border-radius:0 0 34px 34px;position:relative;overflow:hidden}
.hero::before{content:"";position:absolute;width:320px;height:320px;border-radius:50%;border:1px solid rgba(212,177,106,.22);top:-130px;left:-110px}
.hero::after{content:"";position:absolute;width:200px;height:200px;border-radius:50%;border:1px solid rgba(212,177,106,.16);top:-60px;left:-40px}
.hdr{display:flex;align-items:center;justify-content:space-between;padding:14px 20px;position:relative;z-index:1}
.hdr img{height:24px;width:auto}
.lang{display:inline-flex;align-items:center;justify-content:center;min-width:44px;min-height:44px;border-radius:50%;background:rgba(244,238,223,.1);font-size:11.5px;font-weight:700;color:#F4EEDF}
.in{padding:22px 22px 0;position:relative;z-index:1}
.tag{display:inline-block;font-size:11.5px;font-weight:700;color:var(--gold);letter-spacing:.2px}
h1{font-family:'Almarai',sans-serif;font-weight:800;font-size:37px;line-height:1.22;margin:12px 0 0;letter-spacing:-.4px}
h1 .accent{display:block;color:var(--gold);font-size:28px;margin-top:10px;font-weight:700}
.lead{font-size:14px;color:rgba(244,238,223,.76);margin:18px 0 0;line-height:1.9;max-width:34ch}
.stat{display:flex;align-items:center;gap:14px;margin-top:26px}
.stat b{font-family:'Almarai',sans-serif;font-size:58px;line-height:1;color:var(--gold);font-weight:800}
.stat span{font-size:13px;line-height:1.5;color:rgba(244,238,223,.8);font-weight:600}
.hours{display:flex;align-items:center;gap:12px;margin-top:26px;padding:14px 0 0;border-top:1px solid rgba(244,238,223,.16)}
.hours svg{width:22px;height:22px;color:var(--gold)}
.hours b{display:block;font-size:14.5px;font-weight:800;line-height:1.5}
.hours small{display:block;font-size:12px;color:var(--mut)}
.only{margin-inline-start:auto;font-size:10.5px;font-weight:800;color:var(--g);background:var(--gold);border-radius:6px;padding:4px 9px}
.ctas{display:grid;gap:10px;margin-top:24px}
.cta{display:flex;align-items:center;justify-content:center;gap:9px;min-height:54px;border-radius:10px;font-size:14.5px;font-weight:800}
.cta svg{width:19px;height:19px}
.cta.primary{background:var(--gold);color:var(--g)}
.cta.ghost{border:1px solid rgba(244,238,223,.3);color:#F4EEDF}
.svc{padding:40px 0 48px}
.head{padding:0 22px}
.k{font-size:11.5px;font-weight:800;color:#8A6A24}
.svc h2{font-family:'Almarai',sans-serif;font-weight:800;font-size:26px;line-height:1.35;margin:6px 0 0;color:var(--g)}
.head p{font-size:13px;color:#5C6B65;margin:10px 0 0;line-height:1.8}
.rail{display:grid;gap:12px;padding:24px 22px 0}
.card{background:var(--g);color:#F4EEDF;border-radius:22px;padding:20px 18px;display:grid;grid-template-columns:auto 1fr;gap:16px;align-items:center;position:relative;overflow:hidden}
.card:nth-child(even){background:#fff;color:var(--ink)}
.card .n{display:none;position:absolute;top:8px;left:16px;font-family:'Almarai',sans-serif;font-size:34px;font-weight:800;line-height:1;color:rgba(212,177,106,.28)}
.card:nth-child(even) .n{color:rgba(138,106,36,.2)}
.card .ic{width:54px;height:54px;border-radius:16px;border:1px solid rgba(212,177,106,.5);display:grid;place-items:center;color:var(--gold)}
.card:nth-child(even) .ic{color:#8A6A24;border-color:rgba(138,106,36,.4)}
.card .ic svg{width:26px;height:26px}
.card h3{margin:0;font-size:16px;font-weight:800;line-height:1.5}
.card p{margin:4px 0 0;font-size:12.5px;line-height:1.75;opacity:.75}
.hint{display:flex;align-items:center;gap:8px;padding:10px 22px 0;font-size:11.5px;font-weight:700;color:#8A6A24}
.hint svg{width:16px;height:16px}
"""
def card4(i, c_):
    return '<div class="card"><span class="n">%s</span><div class="ic">%s</div><div><h3>%s</h3><p>%s</p></div></div>' % (NUM[i], c_['icon'], c_['title'], c_['desc'])
B4 = """
<section class="hero" id="top">
  <header class="hdr"><a href="#top"><img src="%(L)slogo-light.webp" alt="د. زياد خليل — تقويم الأسنان" /></a><a class="lang" href="../ziad-khalil-clinic-real/en/" hreflang="en" lang="en">EN</a></header>
  <div class="in">
    <span class="tag">%(badge)s</span>
    <h1>%(line1)s<span class="accent">%(accent)s</span></h1>
    <p class="lead">%(lead)s</p>
    <div class="stat"><b>١٤</b><span>سنة خبرة في<br />تقويم الأسنان</span></div>
    <div class="hours">%(CLOCK)s<div><b>%(hours_b)s</b><small>%(hours_s)s</small></div><span class="only">%(only)s</span></div>
    <div class="ctas">
      <a class="cta primary" href="%(BOOK)s">%(WA)s%(book)s</a>
      <a class="cta ghost" href="%(PHOTOS)s">%(photos_btn)s</a>
    </div>
  </div>
</section>
<section class="svc" id="services">
  <div class="head"><span class="k">%(kicker)s</span><h2>%(h2)s</h2><p>%(sp)s</p></div>
  <div class="rail">%(cards)s</div>
  </section>
"""

# ------------------------------------------------ V5: white, airy, big numerals, accordion-style rows, blush + terracotta-gold
CSS5 = BASE + """
:root{--ink:#1A1714;--acc:#9C6B3F;--blush:#F6E9E0;--mut:#6B625A;--line:#E9DFD6}
body{background:#FFFFFF;color:var(--ink)}
.hdr{display:flex;align-items:center;justify-content:space-between;padding:12px 20px}
.hdr img{height:26px;width:auto}
.lang{display:inline-flex;align-items:center;justify-content:center;min-width:44px;min-height:44px;font-size:12px;font-weight:800;color:var(--acc);border-bottom:2px solid var(--acc);border-radius:0;padding:0 4px}
.hero{padding:10px 20px 0}
.panel{background:var(--blush);border-radius:28px;padding:26px 22px 24px;position:relative;overflow:hidden}
.tag{font-size:11.5px;font-weight:800;color:var(--acc)}
h1{font-family:'Almarai',sans-serif;font-weight:800;font-size:29px;line-height:1.4;margin:10px 0 0}
h1 .accent{color:var(--acc)}
.lead{font-size:13.5px;color:var(--mut);margin:12px 0 0;line-height:1.85;position:relative;z-index:1}
.ctas{display:grid;gap:10px;margin-top:22px;position:relative;z-index:1}
.cta{display:flex;align-items:center;justify-content:center;gap:9px;min-height:54px;border-radius:999px;font-size:14.5px;font-weight:800}
.cta svg{width:18px;height:18px}
.cta.primary{background:var(--ink);color:#fff}
.cta.ghost{background:#fff;color:var(--ink)}
.hours{display:flex;align-items:center;gap:12px;padding:18px 4px 0}
.hours svg{width:24px;height:24px;color:var(--acc);flex:none}
.hours b{display:block;font-size:15px;font-weight:800;line-height:1.5}
.hours small{display:block;font-size:12px;color:var(--mut)}
.only{margin-inline-start:auto;font-size:10.5px;font-weight:800;color:var(--acc);border:1px solid var(--acc);border-radius:999px;padding:4px 10px;flex:none}
.svc{padding:40px 20px 52px}
.k{font-size:11.5px;font-weight:800;color:var(--acc)}
.svc h2{font-family:'Almarai',sans-serif;font-weight:800;font-size:23px;line-height:1.45;margin:6px 0 0}
.head p{font-size:13px;color:var(--mut);margin:8px 0 0;line-height:1.8}
.list{margin-top:22px;border-top:1px solid var(--line)}
details{border-bottom:1px solid var(--line)}
summary{list-style:none;display:grid;grid-template-columns:auto 1fr auto;align-items:center;gap:14px;padding:18px 0;cursor:pointer;min-height:64px}
summary::-webkit-details-marker{display:none}
summary .n{font-family:'Almarai',sans-serif;font-size:26px;font-weight:800;color:#D9C3B0;line-height:1;min-width:38px}
summary h3{margin:0;font-size:15.5px;font-weight:800;line-height:1.5}
summary .pl{width:30px;height:30px;border-radius:50%;border:1px solid var(--line);display:grid;place-items:center;color:var(--acc);font-size:18px;line-height:1;font-weight:700}
details[open] .pl{background:var(--acc);color:#fff;border-color:var(--acc)}
details[open] .pl::before{content:"−"}
details:not([open]) .pl::before{content:"+"}
.body{display:grid;grid-template-columns:auto 1fr;gap:14px;padding:0 0 20px;align-items:start}
.body .ic{width:48px;height:48px;border-radius:50%;background:var(--blush);display:grid;place-items:center;color:var(--acc);margin-inline-start:52px}
.body .ic svg{width:24px;height:24px}
.body p{margin:0;font-size:13px;color:var(--mut);line-height:1.8}
"""
def row5(i, c_):
    return '<details%s><summary><span class="n">%s</span><h3>%s</h3><span class="pl"></span></summary><div class="body"><div class="ic">%s</div><p>%s</p></div></details>' % (' open' if i < 2 else '', NUM[i], c_['title'], c_['icon'], c_['desc'])
B5 = """
<header class="hdr"><a href="#top"><img src="%(L)slogo-ink.webp" alt="د. زياد خليل — تقويم الأسنان" /></a><a class="lang" href="../ziad-khalil-clinic-real/en/" hreflang="en" lang="en">EN</a></header>
<section class="hero" id="top">
  <div class="panel">
    <span class="tag">%(badge)s</span>
    <h1>%(line1)s<br /><span class="accent">%(accent)s</span></h1>
    <p class="lead">%(lead)s</p>
    <div class="ctas">
      <a class="cta primary" href="%(BOOK)s">%(WA)s%(book)s</a>
      <a class="cta ghost" href="%(PHOTOS)s">%(photos_btn)s</a>
    </div>
  </div>
  <div class="hours">%(CLOCK)s<div><b>%(hours_b)s</b><small>%(hours_s)s</small></div><span class="only">%(only)s</span></div>
</section>
<section class="svc" id="services">
  <div class="head"><span class="k">%(kicker)s</span><h2>%(h2)s</h2><p>%(sp)s</p></div>
  <div class="list">%(cards)s</div>
</section>
"""
base = dict(c, L=LOGO, WA=WA, CLOCK=CLOCK, ARR=ARR, BOOK=BOOK, PHOTOS=PHOTOS)
for name, css, body, cardf, title in [
    ('v4', CSS4, B4, card4, 'اتجاه ٤ — أخضر عميق وبطاقات أفقية'),
    ('v5', CSS5, B5, row5, 'اتجاه ٥ — فاتح وقوائم قابلة للفتح')]:
    d = dict(base, cards=''.join(cardf(i, x) for i, x in enumerate(c['cards'])))
    html = HEAD % dict(title=title, css=css, body=body % d)
    open(os.path.join(here, name + '.html'), 'w', encoding='utf8').write(html)
print('ok')
