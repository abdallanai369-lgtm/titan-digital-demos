import json, re
c = json.load(open('/tmp/content.json'))
WA = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="%s"/></svg>' % c['wa']
CLOCK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="8.6"/><path d="M12 7.2V12l3.4 2"/></svg>'
NUM = ['٠١','٠٢','٠٣','٠٤','٠٥']

def icon(i, w=1.6):
    return c['cards'][i]['icon'].replace('stroke-width="1.6"', 'stroke-width="%s"' % w)

HEAD = """<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>%(title)s</title>
<meta name="robots" content="noindex" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Almarai:wght@700;800&family=Cairo:wght@400;600;700;800&family=Cormorant+Garamond:wght@500;600&display=swap" rel="stylesheet" />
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

# ---------------------------------------------------------------- V1 classic
CSS1 = """
*,*::before,*::after{box-sizing:border-box}
html{scrollbar-width:none}html::-webkit-scrollbar{width:0;height:0}
body{margin:0;background:#F2E9D7;color:#16120B;font-family:'Cairo',system-ui,sans-serif;line-height:1.7;-webkit-font-smoothing:antialiased}
img{display:block;max-width:100%}
a{color:inherit;text-decoration:none}
:root{--ink:#16120B;--gold:#A67C2E;--muted:#6E6353;--line:rgba(22,18,11,.16)}
.hdr{display:flex;align-items:center;justify-content:space-between;padding:14px 20px;border-bottom:1px solid var(--line)}
.hdr img{height:24px;width:auto}
.lang{display:inline-flex;align-items:center;justify-content:center;min-width:44px;min-height:44px;border:1px solid var(--line);border-radius:999px;font-size:11.5px;font-weight:700;color:var(--muted)}
.hero{padding:38px 22px 42px;text-align:center}
.mono{width:68px;height:68px;border:1px solid var(--gold);border-radius:50%;margin:0 auto 26px;display:grid;place-items:center;position:relative}
.mono::before{content:"";position:absolute;inset:5px;border:1px solid rgba(166,124,46,.4);border-radius:50%}
.mono span{font-family:'Cormorant Garamond',serif;font-size:25px;font-weight:600;letter-spacing:1.5px;color:var(--gold)}
.rule{width:36px;height:1px;background:var(--gold);margin:0 auto 14px}
.badge{font-size:12px;font-weight:700;color:var(--muted);margin:0}
h1{font-family:'Almarai',sans-serif;font-weight:800;font-size:27px;line-height:1.45;margin:12px 0 0;text-wrap:balance}
h1 .accent{color:var(--gold)}
.lead{font-size:14.5px;color:var(--muted);margin:14px auto 0;max-width:32ch}
.hours{display:grid;grid-template-columns:auto 1fr auto;align-items:center;gap:10px;margin:26px 0 0;padding:16px 0;border-top:1px solid var(--line);border-bottom:1px solid var(--line);text-align:start}
.hours .cl{color:var(--gold);flex:none}
.hours .cl svg{width:22px;height:22px}
.hours b{display:block;font-size:15px;font-weight:800;line-height:1.5}
.hours small{display:block;font-size:12px;color:var(--muted)}
.only{flex:none;font-size:10.5px;font-weight:700;color:var(--gold);border:1px solid rgba(166,124,46,.45);border-radius:999px;padding:4px 10px}
.ctas{display:grid;gap:10px;margin-top:24px}
.cta{display:flex;align-items:center;justify-content:center;gap:9px;min-height:52px;border-radius:2px;font-size:14.5px;font-weight:700}
.cta svg{width:18px;height:18px}
.cta.primary{background:var(--ink);color:#F5EDDB}
.cta.ghost{border:1px solid rgba(22,18,11,.35);color:var(--ink)}
.svc{padding:40px 22px 48px;border-top:1px solid var(--line);background:#F7F0E1}
.svc .head{text-align:center}
.kicker{font-size:11px;font-weight:700;color:var(--gold)}
.svc h2{font-family:'Almarai',sans-serif;font-weight:800;font-size:22px;line-height:1.5;margin:10px 0 0}
.svc .head p{font-size:13.5px;color:var(--muted);margin:10px auto 0;max-width:34ch}
.list{margin-top:26px}
.row{display:grid;grid-template-columns:auto 1fr auto;gap:14px;align-items:start;padding:18px 0;border-bottom:1px solid var(--line)}
.row:first-child{border-top:1px solid var(--line)}
.num{font-family:'Cormorant Garamond',serif;font-size:15px;font-weight:600;color:var(--gold);padding-top:2px}
.row h3{margin:0;font-size:15.5px;font-weight:800;line-height:1.5}
.row p{margin:5px 0 0;font-size:13px;color:var(--muted);line-height:1.7}
.row .ic{color:var(--gold);padding-top:2px}
.row .ic svg{width:22px;height:22px}
"""

B1 = """
<header class="hdr">
  <a class="brand" href="#top"><img src="../ziad-khalil-clinic-real/assets/logo-ink.webp" alt="د. زياد خليل — تقويم الأسنان" /></a>
  <a class="lang" href="../ziad-khalil-clinic-real/en/" hreflang="en" lang="en">EN</a>
</header>
<section class="hero" id="top">
  <div class="mono"><span>ZK</span></div>
  <div class="rule"></div>
  <p class="badge">%(badge)s</p>
  <h1>%(line1)s<br /><span class="accent">%(accent)s</span></h1>
  <p class="lead">%(lead)s</p>
  <div class="hours">
    <span class="cl">%(clock)s</span>
    <div><b>%(hours_b)s</b><small>%(hours_s)s</small></div>
    <span class="only">%(only)s</span>
  </div>
  <div class="ctas">
    <a class="cta primary" href="#">%(wa)s %(book)s</a>
    <a class="cta ghost" href="#">%(photos)s</a>
  </div>
</section>
<section class="svc" id="services">
  <div class="head">
    <span class="kicker">%(kicker)s</span>
    <h2>%(h2)s</h2>
    <p>%(sp)s</p>
  </div>
  <div class="list">%(rows)s</div>
</section>
"""

# ---------------------------------------------------------------- V2 modern
CSS2 = """
*,*::before,*::after{box-sizing:border-box}
html{scrollbar-width:none}html::-webkit-scrollbar{width:0;height:0}
body{margin:0;background:#FAF5EA;color:#171310;font-family:'Cairo',system-ui,sans-serif;line-height:1.7;-webkit-font-smoothing:antialiased}
img{display:block;max-width:100%}
a{color:inherit;text-decoration:none}
:root{--ink:#171310;--gold:#B08733;--muted:#6F6455;--line:rgba(23,19,16,.1)}
.hdr{display:flex;align-items:center;justify-content:space-between;padding:11px 18px;background:#FFFDF8;border-bottom:1px solid var(--line)}
.brand{display:flex;align-items:center;gap:10px}
.mark{width:32px;height:32px;border:1px solid var(--gold);border-radius:10px;display:grid;place-items:center;font-family:'Cormorant Garamond',serif;font-size:14px;font-weight:600;letter-spacing:1px;color:var(--gold);flex:none}
.brand img{height:25px;width:auto}
.lang{display:inline-flex;align-items:center;justify-content:center;min-width:44px;min-height:44px;border:1px solid var(--line);border-radius:12px;font-size:11.5px;font-weight:700;color:var(--muted)}
.hero{padding:28px 18px 34px;background:linear-gradient(180deg,#FFFDF8,#FAF5EA)}
.kick{display:flex;align-items:center;gap:8px;font-size:11.5px;font-weight:700;color:var(--muted)}
.kick i{width:6px;height:6px;border-radius:50%;background:var(--gold);display:block}
h1{font-family:'Almarai',sans-serif;font-weight:800;font-size:31px;line-height:1.32;margin:14px 0 0;text-wrap:balance}
h1 .accent{color:var(--gold)}
.lead{font-size:14.5px;color:var(--muted);margin:12px 0 0;line-height:1.75}
.hours{display:grid;grid-template-columns:auto 1fr auto;align-items:center;gap:10px;margin:22px 0 0;padding:14px 16px;background:#fff;border:1px solid var(--line);border-radius:16px}
.hours .cl{color:var(--gold);flex:none}
.hours .cl svg{width:22px;height:22px}
.hours b{display:block;font-size:15px;font-weight:800;line-height:1.5}
.hours small{display:block;font-size:12px;color:var(--muted)}
.only{margin-inline-start:auto;font-size:10.5px;font-weight:700;color:var(--gold);background:rgba(176,135,51,.12);border-radius:999px;padding:5px 11px;flex:none}
.ctas{display:grid;gap:10px;margin-top:16px}
.cta{display:flex;align-items:center;justify-content:center;gap:9px;min-height:52px;border-radius:14px;font-size:14.5px;font-weight:700}
.cta svg{width:18px;height:18px}
.cta.primary{background:var(--ink);color:#F7F1E4}
.cta.ghost{border:1px solid rgba(23,19,16,.18);color:var(--ink);background:#fff}
.svc{padding:34px 18px 44px}
.svc .rule{width:40px;height:2px;background:var(--gold);border-radius:2px;margin-bottom:14px}
.kicker{font-size:11px;font-weight:700;color:var(--gold)}
.svc h2{font-family:'Almarai',sans-serif;font-weight:800;font-size:22px;line-height:1.5;margin:8px 0 0}
.svc .head p{font-size:13px;color:var(--muted);margin:10px 0 0;line-height:1.7}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:22px}
.tile{background:#fff;border-radius:18px;padding:16px 14px 18px;border:1px solid rgba(23,19,16,.05)}
.tile .ic{width:42px;height:42px;border-radius:50%;background:rgba(176,135,51,.12);display:grid;place-items:center;color:var(--gold);margin-bottom:12px}
.tile .ic svg{width:22px;height:22px}
.tile h3{margin:0;font-size:14px;font-weight:800;line-height:1.5}
.tile p{margin:6px 0 0;font-size:12.5px;color:var(--muted);line-height:1.65}
.tile.wide{grid-column:1 / -1;display:grid;grid-template-columns:auto 1fr;gap:14px;align-items:center}
.tile.wide .ic{margin:0}
"""

B2 = """
<header class="hdr">
  <a class="brand" href="#top"><span class="mark">ZK</span><img src="../ziad-khalil-clinic-real/assets/logo-ink.webp" alt="د. زياد خليل — تقويم الأسنان" /></a>
  <a class="lang" href="../ziad-khalil-clinic-real/en/" hreflang="en" lang="en">EN</a>
</header>
<section class="hero" id="top">
  <div class="kick"><i></i>%(badge)s</div>
  <h1>%(line1)s<br /><span class="accent">%(accent)s</span></h1>
  <p class="lead">%(lead)s</p>
  <div class="hours">
    <span class="cl">%(clock)s</span>
    <div><b>%(hours_b)s</b><small>%(hours_s)s</small></div>
    <span class="only">%(only)s</span>
  </div>
  <div class="ctas">
    <a class="cta primary" href="#">%(wa)s %(book)s</a>
    <a class="cta ghost" href="#">%(photos)s</a>
  </div>
</section>
<section class="svc" id="services">
  <div class="head">
    <div class="rule"></div>
    <span class="kicker">%(kicker)s</span>
    <h2>%(h2)s</h2>
    <p>%(sp)s</p>
  </div>
  <div class="grid">%(tiles)s</div>
</section>
"""

# ---------------------------------------------------------------- V3 bold
CSS3 = """
*,*::before,*::after{box-sizing:border-box}
html{scrollbar-width:none}html::-webkit-scrollbar{width:0;height:0}
body{margin:0;background:#F2E9D7;color:#16120B;font-family:'Cairo',system-ui,sans-serif;line-height:1.7;-webkit-font-smoothing:antialiased}
img{display:block;max-width:100%}
a{color:inherit;text-decoration:none}
:root{--ink:#16120B;--cream:#F5EDDB;--gold:#C9A45C;--muted:#6E6353;--line:rgba(22,18,11,.14)}
.hdr{display:flex;align-items:center;justify-content:space-between;padding:12px 18px;background:var(--ink)}
.hdr img{height:22px;width:auto}
.lang{display:inline-flex;align-items:center;justify-content:center;min-width:44px;min-height:44px;border:1px solid rgba(245,237,219,.32);border-radius:999px;font-size:11.5px;font-weight:700;color:var(--cream)}
.hero{background:var(--ink);color:var(--cream);padding:30px 20px 60px;text-align:center}
.badge{display:inline-block;font-size:11px;font-weight:700;color:var(--gold);border:1px solid rgba(201,164,92,.45);border-radius:999px;padding:5px 12px}
h1{font-family:'Almarai',sans-serif;font-weight:800;font-size:35px;line-height:1.24;margin:16px 0 0;text-wrap:balance}
h1 .accent{display:block;color:var(--gold);margin-top:6px}
.lead{font-size:13.5px;color:rgba(245,237,219,.72);margin:14px auto 0;max-width:33ch;line-height:1.8}
.hours{display:grid;grid-template-columns:auto 1fr auto;align-items:center;gap:10px;background:var(--cream);color:var(--ink);border-radius:18px;padding:15px 16px;margin:26px 0 -32px;text-align:start;box-shadow:0 10px 24px rgba(0,0,0,.18)}
.hours .cl{color:#A67C2E;flex:none}
.hours .cl svg{width:22px;height:22px}
.hours b{display:block;font-size:15px;font-weight:800;line-height:1.5}
.hours small{display:block;font-size:12px;color:var(--muted)}
.only{margin-inline-start:auto;font-size:10.5px;font-weight:700;color:#A67C2E;flex:none}
.ctas{display:grid;gap:10px;margin-top:48px;padding:0 20px}
.cta{display:flex;align-items:center;justify-content:center;gap:9px;min-height:54px;border-radius:999px;font-size:14.5px;font-weight:700}
.cta svg{width:18px;height:18px}
.cta.primary{background:var(--ink);color:var(--cream)}
.cta.ghost{border:1px solid rgba(22,18,11,.3);color:var(--ink)}
.svc{padding:38px 20px 46px}
.kicker{display:flex;align-items:center;gap:10px;font-size:11px;font-weight:700;color:#A67C2E}
.kicker::after{content:"";flex:1;height:1px;background:rgba(22,18,11,.14)}
.svc h2{font-family:'Almarai',sans-serif;font-weight:800;font-size:25px;line-height:1.4;margin:12px 0 0}
.svc .head p{font-size:13px;color:var(--muted);margin:10px 0 0;line-height:1.7}
.rows{margin-top:26px;display:grid;gap:18px}
.item{display:grid;grid-template-columns:56px 1fr;gap:16px;align-items:start}
.item .ic{width:56px;height:56px;border:1px solid rgba(166,124,46,.5);border-radius:16px;display:grid;place-items:center;color:#A67C2E;position:relative}
.item .ic svg{width:26px;height:26px}
.item h3{margin:0;font-size:16px;font-weight:800;line-height:1.5}
.item p{margin:5px 0 0;font-size:13px;color:var(--muted);line-height:1.7}
"""

B3 = """
<header class="hdr">
  <a class="brand" href="#top"><img src="../ziad-khalil-clinic-real/assets/logo-light.webp" alt="د. زياد خليل — تقويم الأسنان" /></a>
  <a class="lang" href="../ziad-khalil-clinic-real/en/" hreflang="en" lang="en">EN</a>
</header>
<section class="hero" id="top">
  <span class="badge">%(badge)s</span>
  <h1>%(line1)s<span class="accent">%(accent)s</span></h1>
  <p class="lead">%(lead)s</p>
  <div class="hours">
    <span class="cl">%(clock)s</span>
    <div><b>%(hours_b)s</b><small>%(hours_s)s</small></div>
    <span class="only">%(only)s</span>
  </div>
</section>
<div class="ctas">
  <a class="cta primary" href="#">%(wa)s %(book)s</a>
  <a class="cta ghost" href="#">%(photos)s</a>
</div>
<section class="svc" id="services">
  <div class="head">
    <span class="kicker">%(kicker)s</span>
    <h2>%(h2)s</h2>
    <p>%(sp)s</p>
  </div>
  <div class="rows">%(items)s</div>
</section>
"""

rows1 = "\n".join(
  '<div class="row"><span class="num">%s</span><div><h3>%s</h3><p>%s</p></div><span class="ic">%s</span></div>'
  % (NUM[i], c['cards'][i]['title'], c['cards'][i]['desc'], icon(i, 1.5)) for i in range(5))

tiles = []
for i in range(5):
    cls = 'tile wide' if i == 4 else 'tile'
    tiles.append('<div class="%s"><div class="ic">%s</div><div><h3>%s</h3><p>%s</p></div></div>'
                 % (cls, icon(i, 1.5), c['cards'][i]['title'], c['cards'][i]['desc']))
tiles = "\n".join(tiles)

items = "\n".join(
  '<div class="item"><div class="ic">%s</div><div><h3>%s</h3><p>%s</p></div></div>'
  % (icon(i, 1.4), c['cards'][i]['title'], c['cards'][i]['desc']) for i in range(5))

common = dict(badge=c['badge'], line1=c['line1'], accent=c['accent'], lead=c['lead'],
              hours_b=c['hours_b'], hours_s=c['hours_s'], only=c['only'], book=c['book'],
              photos=c['photos_btn'], kicker=c['kicker'], h2=c['h2'], sp=c['sp'],
              wa=WA, clock=CLOCK, rows=rows1, tiles=tiles, items=items)

for name, css, body, title in [
    ('v1', CSS1, B1, 'اتجاه ١ — كلاسيكي هادئ'),
    ('v2', CSS2, B2, 'اتجاه ٢ — حديث ونظيف'),
    ('v3', CSS3, B3, 'اتجاه ٣ — جريء')]:
    html = HEAD % dict(title=title, css=css, body=body % common)
    open('/tmp/titan-demos/design-directions/%s.html' % name, 'w', encoding='utf-8').write(html)
    print('wrote', name, len(html))
