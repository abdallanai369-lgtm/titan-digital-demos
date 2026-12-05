import json, re, os
here = os.path.dirname(os.path.abspath(__file__))
c = json.load(open(os.path.join(here, 'content.json')))
real = open(os.path.join(here, '..', 'ziad-khalil-clinic-real', 'index.html'), encoding='utf8').read()
BOOK = re.search(r'class="btn btn-wa js-wa-book" href="([^"]+)"', real).group(1)
PHOTOS = re.search(r'class="btn btn-wa js-wa-photos" href="([^"]+)"', real).group(1)
WA = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="%s"/></svg>' % c['wa']
CLOCK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="8.6"/><path d="M12 7.2V12l3.4 2"/></svg>'
CHEV = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M15 6l-6 6 6 6"/></svg>'
NUM = ['٠١', '٠٢', '٠٣', '٠٤', '٠٥']
A = '../ziad-khalil-clinic-real/assets/'
EN = '../ziad-khalil-clinic-real/en/'
HEAD = """<!doctype html>
<html lang="ar" dir="rtl"><head><meta charset="UTF-8" /><meta name="viewport" content="width=device-width, initial-scale=1" />
<title>%(title)s</title><meta name="robots" content="noindex" />
<link rel="preconnect" href="https://fonts.googleapis.com" /><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="%(fonts)s" rel="stylesheet" />
<style>
*,*::before,*::after{box-sizing:border-box}
html{scrollbar-width:none}html::-webkit-scrollbar{width:0;height:0}
body{margin:0;-webkit-font-smoothing:antialiased}
img{display:block;max-width:100%%}a{color:inherit;text-decoration:none}svg{display:block}
%(css)s
@media(max-width:380px){.hours{grid-template-columns:1fr!important;gap:8px!important}.hours .cl,.hours>svg{display:none!important}.only{white-space:nowrap;justify-self:start}.hours b{white-space:nowrap!important}}
</style></head><body>
%(body)s
</body></html>
"""
CSS, BODY, LI, FONTS, TITLES = {}, {}, {}, {}, {}
G = 'https://fonts.googleapis.com/css2?family='

# ================= v16 classic
FONTS['v16'] = G + 'Amiri:wght@400;700&family=Cairo:wght@400;600;700&display=swap'
TITLES['v16'] = 'اتجاه ١٦ — كلاسيك'
CSS['v16'] = """
:root{--paper:#F7F0E1;--ink:#2B1A1A;--ox:#5A1F26;--gold:#A98241;--mut:#6E5B50}
body{background:var(--paper);color:var(--ink);font-family:'Cairo',serif;line-height:1.8;padding:12px}
.frame{border:1px solid var(--gold);padding:5px}
.frame>.in{border:1px solid rgba(169,130,65,.5);padding:0 0 8px}
h1,h2,h3{font-family:'Amiri','Cairo',serif}
.hdr{text-align:center;padding:16px 16px 0;position:relative}
.hdr img{height:30px;width:auto;margin:0 auto}
.lang{position:absolute;inset-inline-start:12px;top:8px;display:inline-flex;align-items:center;justify-content:center;min-width:44px;min-height:44px;font-size:12px;font-weight:700;color:var(--ox)}
.orn{display:flex;align-items:center;gap:10px;justify-content:center;margin:14px 28px;color:var(--gold)}
.orn::before,.orn::after{content:"";flex:1;height:1px;background:var(--gold);opacity:.7}
.orn i{width:7px;height:7px;background:var(--gold);transform:rotate(45deg);display:block}
.hero{text-align:center;padding:4px 22px 26px}
.tag{font-size:13px;font-weight:600;color:var(--gold)}
h1{font-weight:700;font-size:34px;line-height:1.5;margin:6px 0 0;color:var(--ox);text-wrap:balance}
h1 em{font-style:normal;display:block;font-size:30px;color:var(--ink)}
.lead{font-size:14px;color:var(--mut);margin:10px auto 0;max-width:33ch;line-height:1.95}
.hours{display:grid;grid-template-columns:auto 1fr;align-items:center;gap:8px 12px;margin:22px 0 0;padding:12px 14px;border:3px double var(--gold);text-align:start}
.hours .only{grid-column:1/-1;justify-self:start}
.hours .cl{color:var(--gold)}.hours .cl svg{width:22px;height:22px}
.hours b{display:block;font-family:'Amiri',serif;font-size:17px;line-height:1.5}
.hours small{display:block;font-size:12px;color:var(--mut)}
.only{font-size:11px;font-weight:700;color:var(--ox);border:1px solid var(--ox);padding:2px 10px}
.ctas{display:grid;gap:10px;margin-top:18px}
.cta{display:flex;align-items:center;justify-content:center;gap:9px;min-height:54px;font-family:'Amiri',serif;font-size:18px;font-weight:700;border:3px double var(--ox)}
.cta svg{width:18px;height:18px}
.cta.primary{background:var(--ox);color:#F7F0E1;border-color:var(--ox);box-shadow:inset 0 0 0 2px var(--paper)}
.cta.ghost{color:var(--ox)}
.svc{text-align:center;padding:0 22px 16px}
.k{font-size:13px;font-weight:600;color:var(--gold)}
.svc h2{font-weight:700;font-size:28px;line-height:1.55;margin:4px 0 0;color:var(--ox)}
.head p{font-size:13px;color:var(--mut);margin:6px auto 0;line-height:1.9;max-width:34ch}
.svc-i{padding:18px 0 4px}
.svc-i .ic{width:46px;height:46px;margin:0 auto;border:1px solid var(--gold);transform:rotate(45deg);display:grid;place-items:center;color:var(--gold)}
.svc-i .ic svg{width:22px;height:22px;transform:rotate(-45deg)}
.svc-i h3{margin:14px 0 0;font-size:21px;font-weight:700;color:var(--ink);line-height:1.5}
.svc-i p{margin:2px auto 0;font-size:13px;color:var(--mut);line-height:1.85;max-width:32ch}
"""
BODY['v16'] = """<div class="frame"><div class="in">
<header class="hdr"><a class="lang" href="%(EN)s" hreflang="en" lang="en">EN</a><a href="#top"><img src="%(A)slogo-ink.webp" alt="د. زياد خليل — تقويم الأسنان" /></a></header>
<div class="orn"><i></i></div>
<section class="hero" id="top">
  <span class="tag">%(badge)s</span>
  <h1>%(line1)s<em>%(accent)s</em></h1>
  <p class="lead">%(lead)s</p>
  <div class="hours"><span class="cl">%(CLOCK)s</span><div><b>%(hours_b)s</b><small>%(hours_s)s</small></div><span class="only">%(only)s</span></div>
  <div class="ctas"><a class="cta primary" href="%(BOOK)s">%(WA)s%(book)s</a><a class="cta ghost" href="%(PHOTOS)s">%(photos_btn)s</a></div>
</section>
<div class="orn"><i></i></div>
<section class="svc" id="services">
  <div class="head"><span class="k">%(kicker)s</span><h2>%(h2)s</h2><p>%(sp)s</p></div>
  %(items)s
</section></div></div>"""
LI['v16'] = lambda i, x: ('<div class="orn" style="margin:12px 40px 0"><i></i></div>' if i else '') + '<div class="svc-i"><div class="ic">%s</div><h3>%s</h3><p>%s</p></div>' % (x['icon'], x['title'], x['desc'])

# ================= v17 luxury
FONTS['v17'] = G + 'Amiri:wght@400;700&family=Cairo:wght@300;400;600;700&family=Cormorant+Garamond:wght@500;600&display=swap'
TITLES['v17'] = 'اتجاه ١٧ — فخامة'
CSS['v17'] = """
:root{--bg:#0D0C0A;--bg2:#15130F;--gold:#C8A560;--cream:#EFE6D2;--mut:#A89E8A;--line:rgba(200,165,96,.28)}
body{background:var(--bg);color:var(--cream);font-family:'Cairo',sans-serif;line-height:1.85}
h1,h2,h3{font-family:'Amiri','Cairo',serif}
.hdr{display:flex;align-items:center;justify-content:space-between;padding:18px 24px}
.hdr img{height:26px;width:auto}
.lang{display:inline-flex;align-items:center;justify-content:center;min-width:46px;min-height:44px;border:1px solid var(--line);font-size:11px;font-weight:600;letter-spacing:1.5px;color:var(--gold)}
.hero{padding:52px 28px 56px;text-align:center}
.tag{font-size:11.5px;font-weight:600;color:var(--gold);letter-spacing:1px}
.rule{width:1px;height:46px;background:var(--gold);margin:22px auto}
h1{font-weight:400;font-size:36px;line-height:1.55;margin:0;color:var(--cream);text-wrap:balance}
h1 em{font-style:normal;display:block;color:var(--gold);font-weight:700;margin-top:4px}
.lead{font-size:13.5px;font-weight:300;color:var(--mut);margin:22px auto 0;max-width:32ch;line-height:2.05}
.hours{display:grid;grid-template-columns:1fr;justify-items:center;gap:2px;margin:40px 0 0;padding:20px 0;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.hours .cl{display:none}
.hours b{display:block;font-family:'Amiri',serif;font-size:21px;font-weight:700;color:var(--cream);line-height:1.6}
.hours small{font-size:12px;color:var(--mut)}
.only{font-size:11px;letter-spacing:1px;color:var(--gold);margin-top:6px;font-weight:600}
.ctas{display:grid;gap:12px;margin-top:34px}
.cta{display:flex;align-items:center;justify-content:center;gap:10px;min-height:56px;font-size:14px;font-weight:700;letter-spacing:.3px}
.cta svg{width:18px;height:18px}
.cta.primary{background:var(--gold);color:#16120B}
.cta.ghost{border:1px solid var(--gold);color:var(--gold)}
.svc{background:var(--bg2);padding:62px 28px 64px}
.k{font-size:11.5px;font-weight:600;color:var(--gold);letter-spacing:1px}
.svc h2{font-weight:400;font-size:30px;line-height:1.6;margin:10px 0 0}
.head p{font-size:13px;font-weight:300;color:var(--mut);margin:12px 0 0;line-height:2}
.list{margin-top:34px}
.row{display:grid;grid-template-columns:44px 1fr;gap:20px;padding:26px 0;border-top:1px solid var(--line);align-items:start}
.row:last-child{border-bottom:1px solid var(--line)}
.row .ic{color:var(--gold)}.row .ic svg{width:32px;height:32px;stroke-width:1.2}
.row h3{margin:0;font-size:21px;font-weight:700;color:var(--cream);line-height:1.5}
.row p{margin:4px 0 0;font-size:12.5px;font-weight:300;color:var(--mut);line-height:1.95}
"""
BODY['v17'] = """<header class="hdr"><a href="#top"><img src="%(A)slogo-light.webp" alt="د. زياد خليل — تقويم الأسنان" /></a><a class="lang" href="%(EN)s" hreflang="en" lang="en">EN</a></header>
<section class="hero" id="top">
  <span class="tag">%(badge)s</span>
  <div class="rule"></div>
  <h1>%(line1)s<em>%(accent)s</em></h1>
  <p class="lead">%(lead)s</p>
  <div class="hours"><span class="cl">%(CLOCK)s</span><div style="text-align:center"><b>%(hours_b)s</b><small>%(hours_s)s</small></div><span class="only">%(only)s</span></div>
  <div class="ctas"><a class="cta primary" href="%(BOOK)s">%(WA)s%(book)s</a><a class="cta ghost" href="%(PHOTOS)s">%(photos_btn)s</a></div>
</section>
<section class="svc" id="services">
  <div class="head"><span class="k">%(kicker)s</span><h2>%(h2)s</h2><p>%(sp)s</p></div>
  <div class="list">%(items)s</div>
</section>"""
LI['v17'] = lambda i, x: '<div class="row"><div class="ic">%s</div><div><h3>%s</h3><p>%s</p></div></div>' % (x['icon'].replace('stroke-width="1.6"', 'stroke-width="1.2"'), x['title'], x['desc'])

# ================= v18 minimal
FONTS['v18'] = G + 'IBM+Plex+Sans+Arabic:wght@300;400;500;600&display=swap'
TITLES['v18'] = 'اتجاه ١٨ — مينيمال'
CSS['v18'] = """
:root{--ink:#161616;--mut:#8A8A8A;--acc:#E4572E;--line:#E8E8E8}
body{background:#fff;color:var(--ink);font-family:'IBM Plex Sans Arabic','Cairo',sans-serif;font-size:12.5px;line-height:1.9}
h1,h2,h3{font-family:'IBM Plex Sans Arabic','Cairo',sans-serif}
.hdr{display:flex;align-items:center;justify-content:space-between;padding:20px 24px}
.hdr img{height:20px;width:auto}
.lang{display:inline-flex;align-items:center;justify-content:center;min-width:44px;min-height:44px;font-size:11px;font-weight:500;color:var(--mut)}
.hero{padding:64px 24px 44px}
.tag{display:flex;align-items:center;gap:8px;font-size:11px;color:var(--mut)}
.tag::before{content:"";width:6px;height:6px;border-radius:50%;background:var(--acc)}
h1{font-weight:300;font-size:30px;line-height:1.55;margin:22px 0 0;letter-spacing:-.2px}
h1 em{font-style:normal;font-weight:600;display:block}
.lead{font-size:12.5px;color:var(--mut);margin:20px 0 0;max-width:34ch;line-height:2}
.hours{display:flex;flex-wrap:wrap;align-items:center;gap:4px 12px;margin:40px 0 0;font-size:12px;color:var(--ink)}
.hours .cl{display:none}
.hours b{font-weight:600;font-size:12.5px}
.hours small{color:var(--mut);font-size:12px}
.only{color:var(--acc);font-weight:500}
.ctas{display:flex;flex-direction:column;gap:6px;margin-top:34px}
.cta{display:flex;align-items:center;gap:10px;min-height:48px;font-size:13px;font-weight:500}
.cta svg{width:16px;height:16px}
.cta.primary{background:var(--ink);color:#fff;justify-content:center;border-radius:2px;min-height:52px}
.cta.ghost{justify-content:flex-start;color:var(--ink);border-bottom:1px solid var(--line);border-radius:0;padding:0 2px}
.svc{padding:48px 24px 56px;border-top:1px solid var(--line)}
.k{font-size:11px;color:var(--acc);font-weight:500}
.svc h2{font-weight:300;font-size:21px;line-height:1.6;margin:8px 0 0}
.head p{font-size:12px;color:var(--mut);margin:8px 0 0;line-height:2}
.list{margin-top:26px}
.row{display:grid;grid-template-columns:30px 1fr 18px;gap:12px;align-items:start;padding:18px 0;border-top:1px solid var(--line)}
.row:last-child{border-bottom:1px solid var(--line)}
.row .n{font-size:11px;color:var(--mut);padding-top:2px}
.row h3{margin:0;font-size:14px;font-weight:500;line-height:1.7}
.row p{margin:2px 0 0;font-size:12px;color:var(--mut);line-height:1.95}
.row .ic{color:var(--ink);padding-top:3px}.row .ic svg{width:18px;height:18px;stroke-width:1.2}
"""
BODY['v18'] = """<header class="hdr"><a href="#top"><img src="%(A)slogo-ink.webp" alt="د. زياد خليل — تقويم الأسنان" /></a><a class="lang" href="%(EN)s" hreflang="en" lang="en">EN</a></header>
<section class="hero" id="top">
  <span class="tag">%(badge)s</span>
  <h1>%(line1)s<em>%(accent)s</em></h1>
  <p class="lead">%(lead)s</p>
  <div class="hours"><span class="cl">%(CLOCK)s</span><b>%(hours_b)s</b><small>%(hours_s)s</small><span class="only">%(only)s</span></div>
  <div class="ctas"><a class="cta primary" href="%(BOOK)s">%(WA)s%(book)s</a><a class="cta ghost" href="%(PHOTOS)s">%(photos_btn)s</a></div>
</section>
<section class="svc" id="services">
  <div class="head"><span class="k">%(kicker)s</span><h2>%(h2)s</h2><p>%(sp)s</p></div>
  <div class="list">%(items)s</div>
</section>"""
LI['v18'] = lambda i, x: '<div class="row"><span class="n">%s</span><div><h3>%s</h3><p>%s</p></div><span class="ic">%s</span></div>' % (NUM[i], x['title'], x['desc'], x['icon'].replace('stroke-width="1.6"', 'stroke-width="1.2"'))

# ================= v19 bold editorial
FONTS['v19'] = G + 'Cairo:wght@400;600;800;900&display=swap'
TITLES['v19'] = 'اتجاه ١٩ — عصري تحريري'
CSS['v19'] = """
:root{--bg:#F1EFE8;--ink:#0E0E0E;--acc:#FF5B1F;--mut:#55534D}
body{background:var(--bg);color:var(--ink);font-family:'Cairo',sans-serif;line-height:1.7}
h1,h2,h3{font-family:'Cairo',sans-serif}
.hdr{display:flex;align-items:center;justify-content:space-between;padding:14px 20px;border-bottom:3px solid var(--ink)}
.hdr img{height:24px;width:auto}
.lang{display:inline-flex;align-items:center;justify-content:center;min-width:46px;min-height:44px;background:var(--ink);color:#fff;font-size:12px;font-weight:800}
.hero{padding:26px 20px 0}
.tag{display:inline-block;background:var(--ink);color:var(--bg);font-size:11.5px;font-weight:700;padding:3px 12px}
h1{font-weight:900;font-size:52px;line-height:1.12;margin:18px 0 0;letter-spacing:-1px}
h1 em{font-style:normal;display:inline-block;background:var(--acc);color:var(--ink);padding:0 10px;margin-top:8px;transform:rotate(-1.5deg)}
.lead{font-size:14px;font-weight:600;color:var(--mut);margin:26px 0 0;margin-inline-start:34px;line-height:1.9}
.big{display:grid;grid-template-columns:auto 1fr;gap:14px;align-items:end;margin:30px 0 0;padding-top:16px;border-top:3px solid var(--ink)}
.big b{font-size:78px;font-weight:900;line-height:.85;color:var(--acc)}
.big span{font-size:13px;font-weight:800;line-height:1.5;padding-bottom:4px}
.hours{display:grid;grid-template-columns:1fr;gap:8px;align-items:center;margin:20px 0 0;padding:14px 16px;border:3px solid var(--ink);background:#fff;margin-inline-end:34px}
.hours .only{justify-self:start}
.hours .cl{display:none}
.hours b{display:block;font-size:15px;font-weight:900;line-height:1.5}
.hours small{display:block;font-size:12px;color:var(--mut);font-weight:600}
.only{background:var(--ink);color:#fff;font-size:10.5px;font-weight:800;padding:3px 10px}
.ctas{display:grid;gap:0;margin:24px -20px 0}
.cta{display:flex;align-items:center;justify-content:space-between;padding:0 20px;min-height:66px;font-size:16px;font-weight:900}
.cta svg{width:24px;height:24px}
.cta.primary{background:var(--ink);color:#fff}
.cta.ghost{background:var(--acc);color:var(--ink)}
.svc{padding:44px 20px 0}
.k{font-size:12px;font-weight:800;color:var(--acc)}
.svc h2{font-weight:900;font-size:34px;line-height:1.25;margin:8px 0 0;letter-spacing:-.5px}
.head p{font-size:13px;font-weight:600;color:var(--mut);margin:12px 0 0;margin-inline-start:34px;line-height:1.9}
.list{margin:30px -20px 0}
.row{display:grid;grid-template-columns:auto 1fr;gap:6px 14px;padding:18px 20px 22px;border-top:3px solid var(--ink)}
.row:nth-child(even){background:#E7E4DA}
.row .n{font-size:40px;font-weight:900;line-height:1;color:var(--acc);grid-row:span 2}
.row h3{margin:0;font-size:21px;font-weight:900;line-height:1.35}
.row p{margin:0;font-size:12.5px;font-weight:600;color:var(--mut);line-height:1.85;margin-inline-end:20px}
.row .ic{display:none}
.row:last-child{border-bottom:3px solid var(--ink)}
"""
BODY['v19'] = """<header class="hdr"><a href="#top"><img src="%(A)slogo-ink.webp" alt="د. زياد خليل — تقويم الأسنان" /></a><a class="lang" href="%(EN)s" hreflang="en" lang="en">EN</a></header>
<section class="hero" id="top">
  <span class="tag">%(badge)s</span>
  <h1>%(line1)s<br /><em>%(accent)s</em></h1>
  <p class="lead">%(lead)s</p>
  <div class="big"><b>١٤</b><span>سنة خبرة في<br />تقويم الأسنان</span></div>
  <div class="hours"><span class="cl">%(CLOCK)s</span><div><b>%(hours_b)s</b><small>%(hours_s)s</small></div><span class="only">%(only)s</span></div>
  <div class="ctas"><a class="cta primary" href="%(BOOK)s"><span>%(book)s</span>%(WA)s</a><a class="cta ghost" href="%(PHOTOS)s"><span>%(photos_btn)s</span>%(CHEV)s</a></div>
</section>
<section class="svc" id="services">
  <div class="head"><span class="k">%(kicker)s</span><h2>%(h2)s</h2><p>%(sp)s</p></div>
  <div class="list">%(items)s</div>
</section>"""
LI['v19'] = lambda i, x: '<div class="row"><span class="n">%s</span><h3>%s</h3><p>%s</p></div>' % (NUM[i], x['title'], x['desc'])

# ================= v20 calm clinical
FONTS['v20'] = G + 'Cairo:wght@400;600;700;800&family=Almarai:wght@700;800&display=swap'
TITLES['v20'] = 'اتجاه ٢٠ — طبي هادئ'
CSS['v20'] = """
:root{--bg:#EAF4F5;--ink:#143339;--teal:#2A8190;--teal2:#1E6674;--mut:#5A7479;--card:#fff}
body{background:var(--bg);color:var(--ink);font-family:'Cairo',sans-serif;line-height:1.75}
h1,h2,h3{font-family:'Almarai','Cairo',sans-serif}
.hdr{display:flex;align-items:center;justify-content:space-between;padding:14px 18px}
.hdr img{height:26px;width:auto}
.lang{display:inline-flex;align-items:center;justify-content:center;min-width:46px;min-height:44px;border-radius:999px;background:#fff;font-size:11.5px;font-weight:800;color:var(--teal2)}
.hero{margin:0 14px;background:var(--card);border-radius:28px;padding:26px 20px 22px;box-shadow:0 10px 30px rgba(20,51,57,.07)}
.tag{display:inline-flex;align-items:center;gap:7px;font-size:11.5px;font-weight:700;color:var(--teal2);background:rgba(42,129,144,.1);padding:4px 12px;border-radius:999px}
h1{font-weight:800;font-size:29px;line-height:1.42;margin:14px 0 0}
h1 em{font-style:normal;color:var(--teal);display:block}
.lead{font-size:13.5px;color:var(--mut);margin:10px 0 0;line-height:1.9}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:16px}
.chips span{font-size:11.5px;font-weight:700;color:var(--teal2);border:1px solid rgba(42,129,144,.28);border-radius:999px;padding:3px 12px}
.hours{display:grid;grid-template-columns:auto 1fr;gap:8px 12px;align-items:center;margin-top:18px;padding:12px 14px;background:var(--bg);border-radius:18px}
.hours .only{grid-column:1/-1;justify-self:start}
.hours .cl{color:var(--teal)}.hours .cl svg{width:22px;height:22px}
.hours b{display:block;font-size:14.5px;font-weight:800;line-height:1.5}
.hours small{display:block;font-size:12px;color:var(--mut)}
.only{font-size:10.5px;font-weight:800;color:#fff;background:var(--teal);border-radius:999px;padding:4px 11px}
.ctas{display:grid;gap:10px;margin-top:16px}
.cta{display:flex;align-items:center;justify-content:center;gap:9px;min-height:54px;border-radius:16px;font-size:14.5px;font-weight:800}
.cta svg{width:18px;height:18px}
.cta.primary{background:var(--teal);color:#fff}
.cta.ghost{background:var(--bg);color:var(--teal2)}
.svc{padding:38px 14px 48px}
.head{padding:0 6px}
.k{font-size:12px;font-weight:800;color:var(--teal)}
.svc h2{font-weight:800;font-size:23px;line-height:1.5;margin:4px 0 0}
.head p{font-size:13px;color:var(--mut);margin:6px 0 0;line-height:1.85}
.group{margin-top:20px;background:var(--card);border-radius:24px;box-shadow:0 10px 30px rgba(20,51,57,.07);overflow:hidden}
.row{display:grid;grid-template-columns:46px 1fr;gap:14px;align-items:start;padding:18px 18px}
.row+.row{border-top:1px solid rgba(20,51,57,.08)}
.row .ic{width:46px;height:46px;border-radius:50%;background:rgba(42,129,144,.1);color:var(--teal);display:grid;place-items:center}
.row .ic svg{width:23px;height:23px}
.row h3{margin:0;font-size:15.5px;font-weight:800;line-height:1.5}
.row p{margin:2px 0 0;font-size:12.5px;color:var(--mut);line-height:1.8}
"""
BODY['v20'] = """<header class="hdr"><a href="#top"><img src="%(A)slogo-ink.webp" alt="د. زياد خليل — تقويم الأسنان" /></a><a class="lang" href="%(EN)s" hreflang="en" lang="en">EN</a></header>
<section class="hero" id="top">
  <span class="tag">%(badge)s</span>
  <h1>%(line1)s<em>%(accent)s</em></h1>
  <p class="lead">%(lead)s</p>
  <div class="chips"><span>١٤ سنة خبرة</span><span>معتمد من Invisalign</span></div>
  <div class="hours"><span class="cl">%(CLOCK)s</span><div><b>%(hours_b)s</b><small>%(hours_s)s</small></div><span class="only">%(only)s</span></div>
  <div class="ctas"><a class="cta primary" href="%(BOOK)s">%(WA)s%(book)s</a><a class="cta ghost" href="%(PHOTOS)s">%(photos_btn)s</a></div>
</section>
<section class="svc" id="services">
  <div class="head"><span class="k">%(kicker)s</span><h2>%(h2)s</h2><p>%(sp)s</p></div>
  <div class="group">%(items)s</div>
</section>"""
LI['v20'] = lambda i, x: '<div class="row"><div class="ic">%s</div><div><h3>%s</h3><p>%s</p></div></div>' % (x['icon'], x['title'], x['desc'])

for n in CSS:
    d = dict(c, A=A, EN=EN, CLOCK=CLOCK, WA=WA, CHEV=CHEV, BOOK=BOOK, PHOTOS=PHOTOS, items=''.join(LI[n](i, x) for i, x in enumerate(c['cards'])))
    open(os.path.join(here, n + '.html'), 'w', encoding='utf8').write(HEAD % dict(title=TITLES[n], fonts=FONTS[n], css=CSS[n], body=BODY[n] % d))
print('ok')
