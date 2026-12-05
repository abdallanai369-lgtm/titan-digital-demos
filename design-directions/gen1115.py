import json, re, os
here = os.path.dirname(os.path.abspath(__file__))
c = json.load(open(os.path.join(here, 'content.json')))
real = open(os.path.join(here, '..', 'ziad-khalil-clinic-real', 'index.html'), encoding='utf8').read()
BOOK = re.search(r'class="btn btn-wa js-wa-book" href="([^"]+)"', real).group(1)
PHOTOS = re.search(r'class="btn btn-wa js-wa-photos" href="([^"]+)"', real).group(1)
WA = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="%s"/></svg>' % c['wa']
CLOCK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="8.6"/><path d="M12 7.2V12l3.4 2"/></svg>'
ARR = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M19 12H5M11 6l-6 6 6 6"/></svg>'
CHEV = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M15 6l-6 6 6 6"/></svg>'
NUM = ['٠١', '٠٢', '٠٣', '٠٤', '٠٥']
A = '../ziad-khalil-clinic-real/assets/'
HEAD = """<!doctype html>
<html lang="ar" dir="rtl"><head><meta charset="UTF-8" /><meta name="viewport" content="width=device-width, initial-scale=1" />
<title>%(title)s</title><meta name="robots" content="noindex" />
<link rel="preconnect" href="https://fonts.googleapis.com" /><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Almarai:wght@700;800&family=Cairo:wght@400;600;700;800&display=swap" rel="stylesheet" />
<style>
*,*::before,*::after{box-sizing:border-box}
html{scrollbar-width:none}html::-webkit-scrollbar{width:0;height:0}
body{margin:0;font-family:'Cairo',system-ui,sans-serif;line-height:1.7;-webkit-font-smoothing:antialiased}
img{display:block;max-width:100%%}a{color:inherit;text-decoration:none}svg{display:block}
h1,h2,h3{font-family:'Almarai','Cairo',sans-serif}
%(css)s
@media(max-width:380px){.hours{grid-template-columns:1fr!important;gap:8px!important}.hours .cl,.hours>svg{display:none!important}.only{white-space:nowrap;justify-self:start}.hours b{white-space:nowrap!important}}
</style></head><body>
%(body)s
</body></html>
"""
CSS = {}
BODY = {}
LI = {}

# ---------------- v11 warm photo arch
CSS['v11'] = """
:root{--bg:#FAF6EE;--ink:#2B1A12;--acc:#B4572E;--mut:#76675C;--line:rgba(43,26,18,.12)}
body{background:var(--bg);color:var(--ink)}
.hdr{display:flex;align-items:center;justify-content:space-between;padding:14px 22px}
.hdr img{height:26px;width:auto}
.lang{display:inline-flex;align-items:center;justify-content:center;min-width:46px;min-height:44px;font-size:12px;font-weight:800;color:var(--acc)}
.hero{padding:6px 22px 0}
.tag{font-size:12px;font-weight:700;color:var(--acc)}
h1{font-weight:800;font-size:34px;line-height:1.3;margin:10px 0 0;text-wrap:balance}
h1 em{font-style:normal;color:var(--acc);display:block}
.lead{font-size:14px;color:var(--mut);margin:12px 0 0;line-height:1.9}
.arch{margin-top:24px;position:relative}
.arch .ph{height:330px;border-radius:200px 200px 26px 26px;overflow:hidden;background:#E8DCCB}
.arch img{width:100%;height:100%;object-fit:cover;object-position:50% 40%}
.hours{position:absolute;inset-inline:14px;bottom:-34px;background:#fff;border-radius:18px;padding:14px 14px;display:grid;grid-template-columns:auto 1fr auto;gap:10px;align-items:center;box-shadow:0 14px 34px rgba(43,26,18,.12)}
.hours svg{width:22px;height:22px;color:var(--acc)}
.hours b{display:block;white-space:nowrap;font-size:14px;font-weight:800;line-height:1.5}
.hours small{display:block;font-size:12px;color:var(--mut)}
.only{font-size:10px;font-weight:800;color:var(--acc);background:rgba(180,87,46,.1);border-radius:999px;padding:4px 9px;white-space:nowrap}
.ctas{display:grid;gap:12px;margin-top:58px}
.cta{display:flex;align-items:center;justify-content:center;gap:9px;min-height:54px;border-radius:999px;font-size:14.5px;font-weight:800}
.cta svg{width:18px;height:18px}
.cta.primary{background:var(--acc);color:#fff}
.cta.link{min-height:44px;color:var(--ink);text-decoration:underline;text-underline-offset:6px;text-decoration-color:rgba(43,26,18,.3)}
.svc{padding:42px 22px 50px}
.k{font-size:12px;font-weight:700;color:var(--acc)}
.svc h2{font-weight:800;font-size:24px;line-height:1.45;margin:6px 0 0}
.head p{font-size:13px;color:var(--mut);margin:8px 0 0;line-height:1.85}
.list{margin-top:20px}
.row{display:grid;grid-template-columns:52px 1fr;gap:16px;align-items:start;padding:20px 0;border-top:1px solid var(--line)}
.row:last-child{border-bottom:1px solid var(--line)}
.row .ic{width:52px;height:52px;border-radius:50%;background:rgba(180,87,46,.1);display:grid;place-items:center;color:var(--acc)}
.row .ic svg{width:24px;height:24px}
.row h3{margin:2px 0 0;font-size:16px;font-weight:800;line-height:1.5}
.row p{margin:4px 0 0;font-size:13px;color:var(--mut);line-height:1.8}
"""
BODY['v11'] = """<header class="hdr"><a href="#top"><img src="%(A)slogo-ink.webp" alt="د. زياد خليل — تقويم الأسنان" /></a><a class="lang" href="../ziad-khalil-clinic-real/en/" hreflang="en" lang="en">EN</a></header>
<section class="hero" id="top">
  <span class="tag">%(badge)s</span>
  <h1>%(line1)s<em>%(accent)s</em></h1>
  <p class="lead">%(lead)s</p>
  <div class="arch"><div class="ph"><img src="%(A)sgallery/clinic-8.webp" alt="استقبال عيادة د. زياد خليل" /></div>
  <div class="hours">%(CLOCK)s<div><b>%(hours_b)s</b><small>%(hours_s)s</small></div><span class="only">%(only)s</span></div></div>
  <div class="ctas"><a class="cta primary" href="%(BOOK)s">%(WA)s%(book)s</a><a class="cta link" href="%(PHOTOS)s">%(photos_btn)s</a></div>
</section>
<section class="svc" id="services">
  <div class="head"><span class="k">%(kicker)s</span><h2>%(h2)s</h2><p>%(sp)s</p></div>
  <div class="list">%(items)s</div>
</section>"""
LI['v11'] = lambda i, x: '<div class="row"><div class="ic">%s</div><div><h3>%s</h3><p>%s</p></div></div>' % (x['icon'], x['title'], x['desc'])

# ---------------- v12 swiss cobalt grid
CSS['v12'] = """
:root{--ink:#0C0D12;--acc:#2146E8;--mut:#5F6472;--line:#0C0D12}
body{background:#fff;color:var(--ink)}
.hdr{display:flex;align-items:center;justify-content:space-between;padding:14px 20px;border-bottom:1px solid var(--line)}
.hdr img{height:24px;width:auto}
.lang{display:inline-flex;align-items:center;justify-content:center;min-width:44px;min-height:44px;font-size:12px;font-weight:800;color:var(--acc)}
.hero{padding:34px 20px 0}
.tag{font-size:12px;font-weight:800;color:var(--acc)}
h1{font-weight:800;font-size:42px;line-height:1.2;margin:12px 0 0;letter-spacing:-.5px}
h1 em{font-style:normal;color:var(--acc);display:block}
.lead{font-size:14px;color:var(--mut);margin:16px 0 0;line-height:1.9;max-width:36ch}
.stats{display:grid;grid-template-columns:1fr 1.5fr 1fr;margin:28px -20px 0;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.stats>div{padding:16px 14px;border-inline-start:1px solid var(--line)}
.stats>div:first-child{border-inline-start:0}
.stats b{display:block;font-family:'Almarai',sans-serif;font-size:22px;line-height:1.2;font-weight:800}
.stats span{display:block;font-size:11px;color:var(--mut);margin-top:4px;line-height:1.5;font-weight:600}
.ctas{display:grid;gap:10px;margin-top:24px}
.cta{display:flex;align-items:center;justify-content:center;gap:9px;min-height:56px;border-radius:2px;font-size:14.5px;font-weight:800}
.cta svg{width:19px;height:19px}
.cta.primary{background:var(--acc);color:#fff}
.cta.ghost{border:1px solid var(--ink)}
.svc{padding:46px 20px 0}
.k{font-size:12px;font-weight:800;color:var(--acc)}
.svc h2{font-weight:800;font-size:27px;line-height:1.35;margin:8px 0 0;letter-spacing:-.3px}
.head p{font-size:13px;color:var(--mut);margin:10px 0 0;line-height:1.85}
.cells{display:grid;grid-template-columns:1fr 1fr;margin:26px -1px 0 0;border-top:1px solid var(--line);border-inline-start:1px solid var(--line)}
.cell{padding:18px 14px 20px;border-bottom:1px solid var(--line);border-inline-end:1px solid var(--line);min-height:208px;display:flex;flex-direction:column}
.cell.wide{grid-column:1/-1;min-height:0}
.cell .ic{color:var(--acc);margin-bottom:auto}
.cell .ic svg{width:30px;height:30px}
.cell .n{font-family:'Almarai',sans-serif;font-size:12px;font-weight:800;color:var(--mut);margin-bottom:22px;display:block}
.cell h3{margin:18px 0 0;font-size:15px;font-weight:800;line-height:1.5}
.cell p{margin:6px 0 0;font-size:12px;color:var(--mut);line-height:1.75}
.cell.wide{flex-direction:row;gap:16px;align-items:center}
.cell.wide .ic{margin:0}
.cell.wide h3{margin:0}
.pad{height:46px}
"""
BODY['v12'] = """<header class="hdr"><a href="#top"><img src="%(A)slogo-ink.webp" alt="د. زياد خليل — تقويم الأسنان" /></a><a class="lang" href="../ziad-khalil-clinic-real/en/" hreflang="en" lang="en">EN</a></header>
<section class="hero" id="top">
  <span class="tag">%(badge)s</span>
  <h1>%(line1)s<em>%(accent)s</em></h1>
  <p class="lead">%(lead)s</p>
  <div class="stats"><div><b>١٤</b><span>سنة خبرة</span></div><div><b>٢ — ١٠</b><span>من ٢ ظهراً حتى ١٠ مساءً</span></div><div><b>بالحجز</b><span>المسبق فقط</span></div></div>
  <div class="ctas"><a class="cta primary" href="%(BOOK)s">%(WA)s%(book)s</a><a class="cta ghost" href="%(PHOTOS)s">%(photos_btn)s</a></div>
</section>
<section class="svc" id="services">
  <div class="head"><span class="k">%(kicker)s</span><h2>%(h2)s</h2><p>%(sp)s</p></div>
  <div class="cells">%(items)s</div><div class="pad"></div>
</section>"""
def li12(i, x):
    wide = i == len(c['cards']) - 1 and len(c['cards']) % 2
    if wide:
        return '<div class="cell wide"><div class="ic">%s</div><div><h3>%s</h3><p>%s</p></div></div>' % (x['icon'], x['title'], x['desc'])
    return '<div class="cell"><span class="n">%s</span><div class="ic">%s</div><h3>%s</h3><p>%s</p></div>' % (NUM[i], x['icon'], x['title'], x['desc'])
LI['v12'] = li12

# ---------------- v13 plum, hours dial, accent-bar cards
CSS['v13'] = """
:root{--plum:#2C1830;--rose:#E9B3C0;--bg:#F7EFF0;--ink:#2C1830;--mut:#6E5C70}
body{background:var(--bg);color:var(--ink)}
.top{background:var(--plum);color:#F8ECEE;border-radius:0 0 40px 40px;padding-bottom:36px}
.hdr{display:flex;align-items:center;justify-content:space-between;padding:14px 20px}
.hdr img{height:25px;width:auto}
.lang{display:inline-flex;align-items:center;justify-content:center;min-width:46px;min-height:44px;border-radius:999px;background:rgba(248,236,238,.1);font-size:11.5px;font-weight:800}
.hero{padding:18px 22px 0;text-align:center}
.tag{display:inline-block;font-size:11.5px;font-weight:700;color:var(--rose);border:1px solid rgba(233,179,192,.4);border-radius:999px;padding:4px 14px}
h1{font-weight:800;font-size:30px;line-height:1.38;margin:16px 0 0;text-wrap:balance}
h1 em{font-style:normal;color:var(--rose);display:block}
.lead{font-size:13.5px;color:rgba(248,236,238,.72);margin:12px auto 0;line-height:1.9;max-width:34ch}
.dial{width:132px;height:132px;border-radius:50%;margin:26px auto 0;border:1px solid rgba(233,179,192,.55);display:grid;place-items:center;position:relative}
.dial::before{content:"";position:absolute;inset:7px;border-radius:50%;border:1px solid rgba(233,179,192,.22)}
.dial b{display:block;font-family:'Almarai',sans-serif;font-size:27px;line-height:1.1;font-weight:800;color:#fff}
.dial small{display:block;font-size:10.5px;color:var(--rose);font-weight:700;margin-top:4px}
.sub{font-size:12.5px;color:rgba(248,236,238,.72);margin-top:12px}
.ctas{display:grid;gap:10px;margin-top:22px}
.cta{display:flex;align-items:center;justify-content:center;gap:9px;min-height:54px;border-radius:999px;font-size:14.5px;font-weight:800}
.cta svg{width:18px;height:18px}
.cta.primary{background:var(--rose);color:var(--plum)}
.cta.ghost{border:1px solid rgba(248,236,238,.3)}
.svc{padding:38px 20px 48px}
.k{font-size:12px;font-weight:800;color:#9A4A63}
.svc h2{font-weight:800;font-size:23px;line-height:1.45;margin:6px 0 0}
.head p{font-size:13px;color:var(--mut);margin:8px 0 0;line-height:1.85}
.stack{display:grid;gap:12px;margin-top:22px}
.card{background:#fff;border-radius:16px;padding:16px 16px 16px 14px;display:grid;grid-template-columns:auto 1fr;gap:14px;align-items:center;position:relative;overflow:hidden}
.card::before{content:"";position:absolute;inset-block:16px;inset-inline-start:0;width:3px;border-radius:0 3px 3px 0;background:#9A4A63}
.card .ic{width:46px;height:46px;border-radius:14px;background:rgba(154,74,99,.1);color:#9A4A63;display:grid;place-items:center}
.card .ic svg{width:24px;height:24px}
.card h3{margin:0;font-size:15.5px;font-weight:800;line-height:1.5}
.card p{margin:3px 0 0;font-size:12.5px;color:var(--mut);line-height:1.75}
"""
BODY['v13'] = """<div class="top"><header class="hdr"><a href="#top"><img src="%(A)slogo-light.webp" alt="د. زياد خليل — تقويم الأسنان" /></a><a class="lang" href="../ziad-khalil-clinic-real/en/" hreflang="en" lang="en">EN</a></header>
<section class="hero" id="top">
  <span class="tag">%(badge)s</span>
  <h1>%(line1)s<em>%(accent)s</em></h1>
  <p class="lead">%(lead)s</p>
  <div class="dial"><div><b>٢ — ١٠</b><small>ظهراً — مساءً</small></div></div>
  <div class="sub">%(only)s · %(hours_s)s</div>
  <div class="ctas"><a class="cta primary" href="%(BOOK)s">%(WA)s%(book)s</a><a class="cta ghost" href="%(PHOTOS)s">%(photos_btn)s</a></div>
</section></div>
<section class="svc" id="services">
  <div class="head"><span class="k">%(kicker)s</span><h2>%(h2)s</h2><p>%(sp)s</p></div>
  <div class="stack">%(items)s</div>
</section>"""
LI['v13'] = lambda i, x: '<div class="card"><div class="ic">%s</div><div><h3>%s</h3><p>%s</p></div></div>' % (x['icon'], x['title'], x['desc'])

# ---------------- v14 olive timeline
CSS['v14'] = """
:root{--bg:#F1EEE2;--olive:#34402A;--must:#C2972E;--mut:#66705A;--ink:#222B1B}
body{background:var(--bg);color:var(--ink)}
.hdr{position:relative;display:flex;justify-content:center;padding:14px 20px 0}
.hdr img{height:28px;width:auto}
.lang{position:absolute;inset-inline-start:16px;top:8px;display:inline-flex;align-items:center;justify-content:center;min-width:44px;min-height:44px;font-size:12px;font-weight:800;color:var(--olive)}
.hero{padding:30px 22px 34px;text-align:center}
.tag{font-size:12px;font-weight:700;color:var(--must)}
.dots{display:flex;justify-content:center;gap:6px;margin:12px 0 0}
.dots i{width:5px;height:5px;border-radius:50%;background:var(--must);opacity:.5}
.dots i:nth-child(2){opacity:1}
h1{font-weight:800;font-size:31px;line-height:1.38;margin:16px 0 0;color:var(--olive);text-wrap:balance}
h1 em{font-style:normal;display:block;color:var(--must)}
.lead{font-size:13.5px;color:var(--mut);margin:12px auto 0;line-height:1.9;max-width:34ch}
.pill{display:inline-flex;align-items:center;gap:10px;margin-top:22px;padding:10px 18px;border:1px solid rgba(52,64,42,.25);border-radius:999px;font-size:13.5px;font-weight:700;color:var(--olive)}
.pill svg{width:20px;height:20px;color:var(--must)}
.pill small{font-weight:600;color:var(--mut);font-size:11.5px}
.ctas{display:grid;gap:10px;margin-top:20px}
.cta{display:flex;align-items:center;justify-content:center;gap:9px;min-height:54px;border-radius:12px;font-size:14.5px;font-weight:800}
.cta svg{width:18px;height:18px}
.cta.primary{background:var(--olive);color:#F4F1E4}
.cta.ghost{border:1px solid rgba(52,64,42,.35);color:var(--olive)}
.svc{background:#fff;border-radius:30px 30px 0 0;padding:38px 22px 50px}
.k{font-size:12px;font-weight:800;color:var(--must)}
.svc h2{font-weight:800;font-size:23px;line-height:1.45;margin:6px 0 0;color:var(--olive)}
.head p{font-size:13px;color:var(--mut);margin:8px 0 0;line-height:1.85}
.tl{margin-top:26px;position:relative}
.tl::before{content:"";position:absolute;inset-inline-start:21px;top:12px;bottom:12px;width:1px;background:rgba(52,64,42,.22)}
.step{display:grid;grid-template-columns:44px 1fr;gap:16px;padding-bottom:26px;position:relative}
.step:last-child{padding-bottom:0}
.node{width:44px;height:44px;border-radius:50%;background:var(--olive);color:#F4F1E4;display:grid;place-items:center;position:relative;z-index:1;box-shadow:0 0 0 6px #fff}
.node svg{width:21px;height:21px}
.step h3{margin:0;font-size:15.5px;font-weight:800;color:var(--olive);line-height:1.5;padding-top:2px}
.step p{margin:4px 0 0;font-size:12.5px;color:var(--mut);line-height:1.8}
.step .n{font-size:11px;font-weight:800;color:var(--must)}
"""
BODY['v14'] = """<header class="hdr"><a class="lang" href="../ziad-khalil-clinic-real/en/" hreflang="en" lang="en">EN</a><a href="#top"><img src="%(A)slogo-ink.webp" alt="د. زياد خليل — تقويم الأسنان" /></a></header>
<section class="hero" id="top">
  <span class="tag">%(badge)s</span>
  <h1>%(line1)s<em>%(accent)s</em></h1>
  <p class="lead">%(lead)s</p>
  <div class="pill">%(CLOCK)s<span>%(hours_b)s <small>· %(only)s</small></span></div>
  <div class="ctas"><a class="cta primary" href="%(BOOK)s">%(WA)s%(book)s</a><a class="cta ghost" href="%(PHOTOS)s">%(photos_btn)s</a></div>
</section>
<section class="svc" id="services">
  <div class="head"><span class="k">%(kicker)s</span><h2>%(h2)s</h2><p>%(sp)s</p></div>
  <div class="tl">%(items)s</div>
</section>"""
LI['v14'] = lambda i, x: '<div class="step"><div class="node">%s</div><div><span class="n">%s</span><h3>%s</h3><p>%s</p></div></div>' % (x['icon'], NUM[i], x['title'], x['desc'])

# ---------------- v15 photo overlay, navy and ice
CSS['v15'] = """
:root{--navy:#0B2038;--ice:#EEF3F8;--sky:#8DB8E8;--mut:#566A82;--ink:#0B2038}
body{background:var(--ice);color:var(--ink)}
.hero{position:relative;color:#fff;min-height:640px;display:flex;flex-direction:column;overflow:hidden;background:var(--navy)}
.hero>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:60% 50%}
.hero::before{content:"";position:absolute;inset:0;background:rgba(11,32,56,.66);z-index:1}
.hero>*:not(img){position:relative;z-index:2}
.hdr{display:flex;align-items:center;justify-content:space-between;padding:14px 20px}
.hdr img{height:25px;width:auto}
.lang{display:inline-flex;align-items:center;justify-content:center;min-width:46px;min-height:44px;border:1px solid rgba(255,255,255,.35);border-radius:10px;font-size:11.5px;font-weight:800}
.in{padding:26px 22px 28px;margin-top:auto}
.tag{font-size:12px;font-weight:700;color:var(--sky)}
h1{font-weight:800;font-size:35px;line-height:1.26;margin:10px 0 0;text-wrap:balance}
h1 em{font-style:normal;color:var(--sky);display:block}
.lead{font-size:13.5px;color:rgba(255,255,255,.8);margin:12px 0 0;line-height:1.9}
.hours{display:grid;grid-template-columns:auto 1fr auto;gap:10px;align-items:center;margin-top:22px;padding:14px 14px;border-radius:14px;background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.22)}
.hours svg{width:22px;height:22px;color:var(--sky)}
.hours b{display:block;white-space:nowrap;font-size:14px;font-weight:800;line-height:1.5}
.hours small{display:block;font-size:12px;color:rgba(255,255,255,.7)}
.only{font-size:10px;font-weight:800;color:var(--navy);background:var(--sky);border-radius:6px;padding:4px 8px;white-space:nowrap}
.ctas{display:grid;gap:10px;margin-top:14px}
.cta{display:flex;align-items:center;justify-content:center;gap:9px;min-height:54px;border-radius:12px;font-size:14.5px;font-weight:800}
.cta svg{width:18px;height:18px}
.cta.primary{background:#fff;color:var(--navy)}
.cta.ghost{border:1px solid rgba(255,255,255,.4)}
.svc{padding:40px 20px 50px}
.k{font-size:12px;font-weight:800;color:#2C6CB5}
.svc h2{font-weight:800;font-size:24px;line-height:1.45;margin:6px 0 0}
.head p{font-size:13px;color:var(--mut);margin:8px 0 0;line-height:1.85}
.lst{margin-top:22px;display:grid;gap:10px}
.item{display:grid;grid-template-columns:56px 1fr auto;gap:14px;align-items:center;background:#fff;border-radius:14px;padding:14px 14px 14px 12px;border:1px solid rgba(11,32,56,.07)}
.item .ic{width:56px;height:56px;border-radius:12px;background:var(--navy);color:var(--sky);display:grid;place-items:center}
.item .ic svg{width:26px;height:26px}
.item h3{margin:0;font-size:15px;font-weight:800;line-height:1.5}
.item p{margin:2px 0 0;font-size:12px;color:var(--mut);line-height:1.7}
.item .go{width:20px;height:20px;color:#2C6CB5}
"""
BODY['v15'] = """<section class="hero" id="top">
  <img src="%(A)sgallery/clinic-20.webp" alt="" />
  <header class="hdr"><a href="#top"><img src="%(A)slogo-light.webp" alt="د. زياد خليل — تقويم الأسنان" /></a><a class="lang" href="../ziad-khalil-clinic-real/en/" hreflang="en" lang="en">EN</a></header>
  <div class="in">
    <span class="tag">%(badge)s</span>
    <h1>%(line1)s<em>%(accent)s</em></h1>
    <p class="lead">%(lead)s</p>
    <div class="hours">%(CLOCK)s<div><b>%(hours_b)s</b><small>%(hours_s)s</small></div><span class="only">%(only)s</span></div>
    <div class="ctas"><a class="cta primary" href="%(BOOK)s">%(WA)s%(book)s</a><a class="cta ghost" href="%(PHOTOS)s">%(photos_btn)s</a></div>
  </div>
</section>
<section class="svc" id="services">
  <div class="head"><span class="k">%(kicker)s</span><h2>%(h2)s</h2><p>%(sp)s</p></div>
  <div class="lst">%(items)s</div>
</section>"""
LI['v15'] = lambda i, x: '<div class="item"><div class="ic">%s</div><div><h3>%s</h3><p>%s</p></div><span class="go">%s</span></div>' % (x['icon'], x['title'], x['desc'], CHEV)

TITLES = {'v11': 'اتجاه ١١ — قوس وصورة العيادة', 'v12': 'اتجاه ١٢ — شبكة سويسرية وكوبالت', 'v13': 'اتجاه ١٣ — برقوقي ووردي', 'v14': 'اتجاه ١٤ — زيتي ومسار زمني', 'v15': 'اتجاه ١٥ — صورة وكحلي'}
for n in CSS:
    d = dict(c, A=A, CLOCK=CLOCK, WA=WA, BOOK=BOOK, PHOTOS=PHOTOS, items=''.join(LI[n](i, x) for i, x in enumerate(c['cards'])))
    open(os.path.join(here, n + '.html'), 'w', encoding='utf8').write(HEAD % dict(title=TITLES[n], css=CSS[n], body=BODY[n] % d))
print('ok')
