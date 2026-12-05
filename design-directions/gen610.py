import json, re, os
here = os.path.dirname(os.path.abspath(__file__))
c = json.load(open(os.path.join(here, 'content.json')))
real = open(os.path.join(here, '..', 'ziad-khalil-clinic-real', 'index.html'), encoding='utf8').read()
BOOK = re.search(r'class="btn btn-wa js-wa-book" href="([^"]+)"', real).group(1)
PHOTOS = re.search(r'class="btn btn-wa js-wa-photos" href="([^"]+)"', real).group(1)
WA = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="%s"/></svg>' % c['wa']
CLOCK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="8.6"/><path d="M12 7.2V12l3.4 2"/></svg>'
LOGO = '../ziad-khalil-clinic-real/assets/'
CSS = """*,*::before,*::after{box-sizing:border-box}
html{scrollbar-width:none}html::-webkit-scrollbar{width:0;height:0}
:root{%(vars)s}
body{margin:0;background:var(--bg);color:var(--ink);font-family:'Cairo',system-ui,sans-serif;line-height:1.7;-webkit-font-smoothing:antialiased}
img{display:block;max-width:100%%}a{color:inherit;text-decoration:none}svg{display:block}
.top{background:var(--hero);color:var(--hfg)}
.hdr{display:flex;align-items:center;justify-content:space-between;padding:12px 20px;border-bottom:1px solid var(--hline)}
.hdr img{height:25px;width:auto}
.lang{display:inline-flex;align-items:center;justify-content:center;min-width:46px;min-height:44px;border:1px solid var(--hline);border-radius:12px;font-size:11.5px;font-weight:700;color:var(--hmut)}
.hero{padding:30px 20px 36px}
.kick{display:flex;align-items:center;gap:8px;font-size:11.5px;font-weight:700;color:var(--hmut)}
.kick i{width:6px;height:6px;border-radius:50%%;background:var(--acc);display:block}
h1{font-family:'Almarai',sans-serif;font-weight:800;font-size:32px;line-height:1.32;margin:14px 0 0;text-wrap:balance}
h1 .accent{color:var(--acc);display:block}
.lead{font-size:14px;color:var(--hmut);margin:12px 0 0;line-height:1.85}
.hours{display:grid;grid-template-columns:auto 1fr auto;align-items:center;gap:10px;margin:22px 0 0;padding:14px 16px;background:var(--hcard);border:1px solid var(--hline);border-radius:16px;color:var(--hcardfg)}
.hours .cl{color:var(--acc)}.hours .cl svg{width:22px;height:22px}
.hours b{display:block;font-size:15px;font-weight:800;line-height:1.5}
.hours small{display:block;font-size:12px;opacity:.7}
.only{font-size:10.5px;font-weight:700;color:var(--acc);background:var(--accbg);border-radius:999px;padding:5px 11px}
.ctas{display:grid;gap:10px;margin-top:16px}
.cta{display:flex;align-items:center;justify-content:center;gap:9px;min-height:52px;border-radius:14px;font-size:14.5px;font-weight:800}
.cta svg{width:18px;height:18px}
.cta.primary{background:var(--btn);color:var(--btnfg)}
.cta.ghost{border:1px solid var(--hline);color:var(--hfg);background:var(--ghost)}
.svc{padding:34px 20px 46px}
.rule{width:40px;height:2px;background:var(--acc);border-radius:2px;margin-bottom:14px}
.kicker{font-size:11.5px;font-weight:800;color:var(--acc2)}
.svc h2{font-family:'Almarai',sans-serif;font-weight:800;font-size:22px;line-height:1.5;margin:8px 0 0;color:var(--h2)}
.svc .head p{font-size:13px;color:var(--mut);margin:10px 0 0;line-height:1.8}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:22px}
.tile{background:var(--card);border-radius:18px;padding:16px 14px 18px;border:1px solid var(--cline)}
.tile .ic{width:42px;height:42px;border-radius:50%%;background:var(--icbg);display:grid;place-items:center;color:var(--acc2);margin-bottom:12px}
.tile .ic svg{width:22px;height:22px}
.tile h3{margin:0;font-size:14px;font-weight:800;line-height:1.5}
.tile p{margin:6px 0 0;font-size:12.5px;color:var(--mut);line-height:1.65}
.tile.wide{grid-column:1/-1;display:grid;grid-template-columns:auto 1fr;gap:14px;align-items:center}
.tile.wide .ic{margin:0}
"""
HTML = """<!doctype html>
<html lang="ar" dir="rtl"><head><meta charset="UTF-8" /><meta name="viewport" content="width=device-width, initial-scale=1" />
<title>%(title)s</title><meta name="robots" content="noindex" />
<link rel="preconnect" href="https://fonts.googleapis.com" /><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Almarai:wght@700;800&family=Cairo:wght@400;600;700;800&display=swap" rel="stylesheet" />
<style>
%(css)s@media(max-width:380px){.hours{grid-template-columns:1fr!important;gap:8px!important}.hours .cl,.hours>svg{display:none!important}.only{white-space:nowrap;justify-self:start}.hours b{white-space:nowrap!important}}
</style></head><body>
<div class="top">
<header class="hdr"><a href="#top"><img src="%(logo)s" alt="د. زياد خليل — تقويم الأسنان" /></a><a class="lang" href="../ziad-khalil-clinic-real/en/" hreflang="en" lang="en">EN</a></header>
<section class="hero" id="top">
  <div class="kick"><i></i>%(badge)s</div>
  <h1>%(line1)s<span class="accent">%(accent)s</span></h1>
  <p class="lead">%(lead)s</p>
  <div class="hours"><span class="cl">%(CLOCK)s</span><div><b>%(hours_b)s</b><small>%(hours_s)s</small></div><span class="only">%(only)s</span></div>
  <div class="ctas"><a class="cta primary" href="%(BOOK)s">%(WA)s%(book)s</a><a class="cta ghost" href="%(PHOTOS)s">%(photos_btn)s</a></div>
</section></div>
<section class="svc" id="services">
  <div class="head"><div class="rule"></div><span class="kicker">%(kicker)s</span><h2>%(h2)s</h2><p>%(sp)s</p></div>
  <div class="grid">%(tiles)s</div>
</section>
</body></html>
"""
P = {
 'v6': dict(t='اتجاه ٦ — رملي وفحمي', logo='light', v="--bg:#EDE3D0;--ink:#26231F;--hero:#26231F;--hfg:#F3EBDA;--hmut:#B9AE9A;--hline:rgba(243,235,218,.16);--hcard:#322E28;--hcardfg:#F3EBDA;--acc:#D2A95F;--acc2:#8F6B2A;--accbg:rgba(210,169,95,.16);--btn:#D2A95F;--btnfg:#26231F;--ghost:transparent;--card:#F8F2E5;--cline:rgba(38,35,31,.08);--icbg:rgba(143,107,42,.13);--mut:#6A6258;--h2:#26231F"),
 'v7': dict(t='اتجاه ٧ — تركواز هادئ وأبيض', logo='ink', v="--bg:#F4FAFA;--ink:#12302F;--hero:#E3F2F1;--hfg:#12302F;--hmut:#4E6F6D;--hline:rgba(18,48,47,.12);--hcard:#FFFFFF;--hcardfg:#12302F;--acc:#1B8A87;--acc2:#1B8A87;--accbg:rgba(27,138,135,.12);--btn:#1B8A87;--btnfg:#FFFFFF;--ghost:#FFFFFF;--card:#FFFFFF;--cline:rgba(18,48,47,.08);--icbg:rgba(27,138,135,.12);--mut:#58706F;--h2:#12302F"),
 'v8': dict(t='اتجاه ٨ — عنابي وكريمي', logo='light', v="--bg:#F8EFE3;--ink:#2A1216;--hero:#5B1A28;--hfg:#FBF1E4;--hmut:#DDB9B6;--hline:rgba(251,241,228,.2);--hcard:#6D2634;--hcardfg:#FBF1E4;--acc:#F0C98A;--acc2:#8E2A3E;--accbg:rgba(240,201,138,.18);--btn:#FBF1E4;--btnfg:#5B1A28;--ghost:transparent;--card:#FFFFFF;--cline:rgba(91,26,40,.09);--icbg:rgba(142,42,62,.1);--mut:#6E5A5A;--h2:#5B1A28"),
 'v9': dict(t='اتجاه ٩ — كحلي وذهبي', logo='light', v="--bg:#F6F3EC;--ink:#0F1B33;--hero:#0F1B33;--hfg:#F6F1E4;--hmut:#AEB8CE;--hline:rgba(246,241,228,.16);--hcard:#17284A;--hcardfg:#F6F1E4;--acc:#D4AF5F;--acc2:#A8832F;--accbg:rgba(212,175,95,.16);--btn:#D4AF5F;--btnfg:#0F1B33;--ghost:transparent;--card:#FFFFFF;--cline:rgba(15,27,51,.08);--icbg:rgba(168,131,47,.12);--mut:#5C6678;--h2:#0F1B33"),
 'v10': dict(t='اتجاه ١٠ — مريمي وأبيض دافئ', logo='ink', v="--bg:#FBFAF5;--ink:#1F2A22;--hero:#E4EBDD;--hfg:#1F2A22;--hmut:#5B6A5D;--hline:rgba(31,42,34,.12);--hcard:#FFFFFF;--hcardfg:#1F2A22;--acc:#5E7F57;--acc2:#5E7F57;--accbg:rgba(94,127,87,.14);--btn:#2F4A33;--btnfg:#F4F7EF;--ghost:#FFFFFF;--card:#F1F5EC;--cline:rgba(31,42,34,.07);--icbg:rgba(94,127,87,.16);--mut:#5E6B60;--h2:#1F2A22"),
}
def tile(i, x):
    cls = 'tile wide' if i == len(c['cards']) - 1 and len(c['cards']) % 2 else 'tile'
    if 'wide' in cls:
        return '<div class="%s"><div class="ic">%s</div><div><h3>%s</h3><p>%s</p></div></div>' % (cls, x['icon'], x['title'], x['desc'])
    return '<div class="%s"><div class="ic">%s</div><h3>%s</h3><p>%s</p></div>' % (cls, x['icon'], x['title'], x['desc'])
tiles = ''.join(tile(i, x) for i, x in enumerate(c['cards']))
for n, p in P.items():
    d = dict(c, CLOCK=CLOCK, WA=WA, BOOK=BOOK, PHOTOS=PHOTOS, tiles=tiles, title=p['t'], css=CSS % dict(vars=p['v']), logo=LOGO + ('logo-light.webp' if p['logo'] == 'light' else 'logo-ink.webp'))
    open(os.path.join(here, n + '.html'), 'w', encoding='utf8').write(HTML % d)
print('ok')
