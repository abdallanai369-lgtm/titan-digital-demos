# Clinic demo generator

One JSON file per clinic in `clinics/`, one command:

    python3 generate.py --configs clinics --out dist

writes `dist/<slug>.html` for every config plus `dist/manifest.json` (slug, name, area,
specialty, phone, whatsapp, live URL, which sections rendered, generated_at).

Deploy = copy `dist/*.html` into the repo folder that GitHub Pages serves
(this repo: `/clinics/`), so the live URL is
`https://abdallanai369-lgtm.github.io/titan-digital-demos/clinics/<slug>.html`.

## Honest degradation

A field the config does not supply is left out of the page. Nothing is filled in
with a guess: no services block without `services`, no hours block without `hours`,
no address row without `address`, no FAQ without `faq` (or the fields its auto
questions need). Every page keeps the "نموذج مقترح من TITAN Digital" strip at the
top and the note in the footer.

## Config fields

| field | what it does |
|---|---|
| `slug` (required) | file name / URL: `derma-allen` -> `clinics/derma-allen.html` |
| `name_ar` (required) | clinic name as its page writes it |
| `name_latin` | brand line in the header (defaults to `name_ar`) |
| `monogram` | 2-3 chars in the brand mark and the hero disc |
| `ref_name` / `ref_of` | footer wording / top-strip wording ("عيادة ديرما ألين — فرع شبرا") |
| `specialty` | header subtitle, e.g. "جلدية وتجميل وليزر" |
| `specialty_long` | hero + title, e.g. "عيادة جلدية وتجميل وليزر" |
| `area`, `city` | badge, visit card, title suffix |
| `address` | full address line exactly as the clinic publishes it |
| `phone` | shown + `tel:` link |
| `whatsapp` | every WhatsApp button (`wa.me/<intl>?text=<wa_text>`) |
| `whatsapp_extra` | extra WhatsApp numbers listed in the visit card only |
| `hours` | `[{"days": "...", "time": "..."}]` -> hours table |
| `hours_short` | one-line hours for the hero card |
| `hours_note`, `visit_note` | small honest notes (branch, "call first", ...) |
| `services` | `[{"title","desc","icon"}]`; omit the field = no services section |
| `facts` | "why us" cards; auto-built from hours/address/whatsapp/services when omitted |
| `faq` | `[{"q","a"}]`; auto: how to book / where / hours, from the fields present |
| `voice` | `m` (default) or `f` -> احجز / احجزي |
| `palette` | `rosewood` `mauve` `plum` `teal` `green`, or explicit hex overrides |
| `wa_text` | prefilled WhatsApp message |
| `lead`, `hero_h1`, `badge` | hero copy overrides |
| `meta_type` | schema.org type, `MedicalClinic` default, `Dentist` for dental |

Icons available: laser, drop, needle, sparkle, wave, tooth, shield, clock, pin,
chat, medal, activity, bone, scan, layers.
