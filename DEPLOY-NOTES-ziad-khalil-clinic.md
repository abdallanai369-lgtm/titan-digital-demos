# Dr. Ziad Khalil clinic site — deploy notes

Folder that matters: `ziad-khalil-clinic-real/` (Arabic `index.html` + `en/index.html` + `assets/` + `robots.txt`).
Other folders with similar names (`ziad-khalil-clinic/`, `dr-ziad-khalil-dental/`, `32-dental/`, `ace-dental/`, `grin-dental/`) are older demos and are NOT the live site.

## Where it is live
- https://ziadclinic.pages.dev/ and /en/ — Cloudflare Pages project `ziadclinic` (direct upload, no git build).
- https://abdallanai369-lgtm.github.io/titan-digital-demos/ziad-khalil-clinic-real/ and /en/ — GitHub Pages from this repo, `main` branch, that folder.

## How to deploy
1. Edit files in `ziad-khalil-clinic-real/`, commit, push to `main`. GitHub Pages serves it about 1-2 minutes later.
2. Cloudflare Pages: `cd ziad-khalil-clinic-real && zip -r /tmp/site.zip index.html en assets robots.txt` (do not include this notes file), then in the Cloudflare dashboard open Workers & Pages -> ziadclinic -> Create deployment and upload that zip (the page accepts a zip or a folder drag). Deploys take a few seconds.
3. Verify both hosts by byte size and a browser load, with a `?v=` cache-buster.

## Content rules for this client (do not break these)
- Never invent content: no prices, no testimonials, no patient counts, no extra phone numbers.
- The only phone number is the clinic WhatsApp `+20 155 199 2359` (confirmed by the doctor). It lives in `WHATSAPP_NUMBER` in each page's script and in the static `wa.me` hrefs on the four WhatsApp buttons per language.
- Gallery uses clinic photos 8-22 only. Photos 1-7 show another clinic's sign and must not come back.
- Hours: 2 PM - 10 PM, appointment only.
- Address: Clinic B114, Ozone Medical Mall, Fifth Settlement, next to Fatma El-Sherbiny. Map: https://maps.app.goo.gl/Jj5XVTu7NhiWuNq29?g_st=ic
- Theme is black-on-beige by the doctor's explicit request. Do not restyle it.

## Current state (Dec 5, 2026)
- Both languages complete and matching: 8 sections, 15 gallery photos, 2 before/after pairs, 4 WhatsApp buttons each.
- Images are WebP (site ~0.97 MB total, was 3.17 MB with JPEGs). `assets/logo.jpg` is kept only for og:image.
- JSON-LD `Dentist` block per language: phone, geo, map link, opening hours, 5 services.
- Open: `canonical`, `hreflang` and `og:image` point at https://drziadkhalil.com/ which is not connected yet. Either attach that domain to the Cloudflare Pages project or switch those tags to the live host.
