# Dr. Ziad Khalil clinic site — deploy notes

Folder that matters: `ziad-khalil-clinic-real/` (Arabic `index.html` + `en/index.html` + `assets/` + `robots.txt`).
Other folders with similar names (`ziad-khalil-clinic/`, `dr-ziad-khalil-dental/`, `32-dental/`, `ace-dental/`, `grin-dental/`) are older demos and are NOT the live site.

## Where it is live
- https://ziadclinic.pages.dev/ and /en/ — Cloudflare Pages project `ziadclinic` (direct upload, no git build).
- https://abdallanai369-lgtm.github.io/titan-digital-demos/ziad-khalil-clinic-real/ and /en/ — GitHub Pages from this repo, `main` branch, that folder.

## How to deploy
1. Edit files in `ziad-khalil-clinic-real/`, commit, push to `main`. That is all: the Cloudflare Pages project is now connected to this repo (6 Dec 2026) and builds every push to `main` automatically (build command empty, build output directory `ziad-khalil-clinic-real`, automatic deployments on). GitHub Pages serves the mirror about 1-2 minutes later.
2. Do not use the dashboard "Create deployment" zip upload any more. It stalls at "Preparing upload / 0 B" in the cloud browser (three attempts, 6 Dec 2026); the Git route replaced it.
3. Verify both hosts by byte size and a browser load, with a `?v=` cache-buster.

## Content rules for this client (do not break these)
- Never invent content: no prices, no testimonials, no patient counts, no extra phone numbers.
- The only phone number is the clinic WhatsApp `+20 155 199 2359` (confirmed by the doctor). It lives in `WHATSAPP_NUMBER` in each page's script and in the static `wa.me` hrefs on the four WhatsApp buttons per language.
- Gallery uses clinic photos 8-22 only. Photos 1-7 show another clinic's sign and must not come back.
- Hours: 2 PM - 10 PM, appointment only.
- Address: Clinic B114, Ozone Medical Mall, Fifth Settlement, next to Fatma El-Sherbiny.
- Clinic name is **Bloom** (عيادة بلوم / Bloom Clinic); Ozone is the medical mall it sits inside, not a second clinic (doctor, 6 Dec 2026). The CV title says "Founder of Bloom Dental Clinic". Keep both: the name is Bloom, the location is Ozone Medical Mall, B114. Map: https://maps.app.goo.gl/Jj5XVTu7NhiWuNq29?g_st=ic
- Theme is navy + gold + cream (the design the doctor chose on Dec 6, 2026: photo hero under a navy wash, gold accents, cream sections, white cards with navy icon tiles). It replaced the earlier ink-on-cream theme at his request; a screenshot of the design he approved is what the site now matches. Do not restyle it again without his word.

## Design details (do not regress)
- No emoji as icons anywhere. Every icon is an inline SVG line icon: `stroke-width 1.6`, `stroke="currentColor"`, gold `#A67C2E` accents. Icons in use: clock, tooth, sparkle, sliders, trending-up, shield-check, graduation cap, certificate, gem, flag (replaces the US flag emoji), WhatsApp.
- Logos are transparent WebP wordmarks cut from the original script: `assets/logo-ink.webp` (ink `#16120B`, on cream) for the hero card, `assets/logo-light.webp` (`#F5EDDB`, on the dark bar) for the header and footer. `assets/logo.webp` (the old black photo banner) is gone; `assets/logo.jpg` stays only for og:image / JSON-LD.
- Location card holds a static map, `assets/location-map.webp` (1200x760, OpenStreetMap tiles z16 around 30.0014246,31.4532730, beige wash, gold pin, attribution baked in), wrapped in a link to the clinic's Google Maps pin. EN page references it as `../assets/location-map.webp` - watch the relative path on any new subfolder.

## Current state (Dec 5, 2026)
- Both languages complete and matching: 8 sections, 15 gallery photos, 2 before/after pairs, 4 WhatsApp buttons each.
- Images are WebP (site ~0.97 MB total, was 3.17 MB with JPEGs). `assets/logo.jpg` is kept only for og:image.
- JSON-LD `Dentist` block per language: phone, geo, map link, opening hours, 5 services.
- 5 Dec round: emoji icons replaced with SVG line icons, static map in the location card, transparent wordmark logos in header/hero/footer.
- 6 Dec: doctor's own CV added to the credentials section in both languages (degrees with universities and years, 11+ centres, full treatment list, "Founder of Bloom Dental Clinic" title line). Layout and theme unchanged.

## Domain and absolute URLs
`canonical`, `hreflang`, `og:url`, `og:image` and the JSON-LD `@id` / `url` / `image` all point at **https://ziadclinic.pages.dev** right now, because that is the host that actually serves the site.
When the doctor points **drziadkhalil.com** at the Cloudflare Pages project `ziadclinic`, switch every one of them in both pages:
```
cd ziad-khalil-clinic-real
sed -i 's|https://ziadclinic.pages.dev|https://drziadkhalil.com|g' index.html en/index.html
grep -n 'canonical\|hreflang\|og:url\|og:image\|"url"\|"image"' index.html en/index.html
```
then redeploy. Nothing else needs to change; the `en/` paths carry over (`https://drziadkhalil.com/en/`).
The GitHub Pages mirror will then have a canonical pointing at the custom domain, which is fine - it is a preview only.
