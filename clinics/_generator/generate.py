#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Clinic demo page generator — TITAN Digital.

One command:  python3 generate.py --configs clinics --out dist

Reads one JSON config per clinic (clinics/<slug>.json), writes
dist/<slug>.html plus dist/manifest.json.

Honest degradation rule: a field the config does not supply is left out of the
page. Nothing is filled in with a guess. Every page carries the
"نموذج مقترح من TITAN Digital" label in the top strip and the footer.

Config fields (everything optional except slug / name_ar / whatsapp or phone):
  slug            url file name, e.g. "derma-allen"
  name_ar         "ديرما ألين"
  name_latin      "Derma Allen"
  monogram        "DA"  (2-3 chars, shown in the brand mark and the hero disc)
  ref_name        "عيادة ديرما ألين"      -> footer wording
  ref_of          "لعيادة ديرما ألين"     -> top strip wording
  specialty       "جلدية وتجميل وليزر"    -> brand subtitle
  specialty_long  "عيادة جلدية وتجميل وليزر"
  area            "شبرا"
  city            "القاهرة"
  address         full address line, exactly as the clinic publishes it
  phone           "01095299840"           -> tel: link and visit card
  whatsapp        "01095299840"           -> every WhatsApp button (wa.me)
  whatsapp_extra  ["01063590647"]         -> listed under the visit card only
  hours           [{"days": "...", "time": "..."}, ...]  (only with hours_source="own")
  hours_short     "يوميًا من ٩ ص لـ ١٠ م"  -> hero card headline
  hours_note      extra line under the hours table
  hours_source    "own" = the clinic itself publishes these hours. Any other value,
                  or a missing value, and the generator drops hours / hours_short /
                  hours_note and reports a problem. A directory listing is NOT a source.
  services        [{"title": "...", "desc": "...", "icon": "laser"}, ...]
  services_head / services_sub / services_note
  facts           [{"title": "...", "desc": "...", "icon": "chat"}, ...]
                  (auto-built from hours / address / whatsapp when omitted)
  why_head / why_sub
  faq             [{"q": "...", "a": "..."}, ...]
  voice           "m" (default) or "f"     -> احجز / احجزي
  palette         "rosewood" | "mauve" | "plum" | "teal" | "green"
                  or {"accent": "#8E3E5E", "gold": "#D8B98F", "dark": "#2A1220"}
  wa_text         prefilled WhatsApp message
  lead            hero paragraph
  hero_h1         hero headline, HTML allowed ("سطر<br><span class=\"accent\">تمييز</span>")
  badge           hero badge text (default: area — city)
  visit_note      small note inside the hours card
  meta_type       schema.org type, default MedicalClinic ("Dentist" for dental)
"""

import argparse
import json
import os
import re
import sys
from datetime import datetime, timezone
from urllib.parse import quote

HERE = os.path.dirname(os.path.abspath(__file__))

PALETTES = {
    "rosewood": dict(bg="#FBF6F1", ink="#241C17", muted="#6E625A", line="#EADFD5",
                     dark="#1E1713", dark2="#2A211B", cream="#F6EDE4",
                     accent="#A96B5B", accentDeep="#8A5245", gold="#D8B98F", gold2="#C6A171",
                     tint="#F4E9DF", tintLine="#E4D3C4", stripBg="#EFE0CE", stripInk="#5B4636",
                     stripLine="#E1CDB6", goldInk="#8A6A3E", note="#8A7A6D",
                     stepMuted="#C4B39F", stepSmall="#A8977F", footerNote="#8E7F6B",
                     miniNote="#6B5540", sub="#B9A78F", nav="#E8DCCB"),
    "mauve": dict(bg="#FAF7F7", ink="#241F24", muted="#6C626C", line="#E7DDE3",
                  dark="#221C26", dark2="#2E2533", cream="#F7F1F3",
                  accent="#8C6488", accentDeep="#6E4B6B", gold="#D9C0A6", gold2="#C6A98C",
                  tint="#F3ECF1", tintLine="#E3D7E1", stripBg="#EADFE6", stripInk="#584B54",
                  stripLine="#DCCFD8", goldInk="#86694C", note="#85787F",
                  stepMuted="#C2B6BE", stepSmall="#A6979F", footerNote="#8C7F87",
                  miniNote="#64525E", sub="#B6A8B1", nav="#E7DDE3"),
    "plum": dict(bg="#FBF5F7", ink="#26171F", muted="#6F6067", line="#EDDDE3",
                 dark="#2A1220", dark2="#3A1B2C", cream="#F8EEF2",
                 accent="#8E3E5E", accentDeep="#6F2C47", gold="#D8B98F", gold2="#C6A171",
                 tint="#F4E7EC", tintLine="#E6D2DA", stripBg="#EFDCE3", stripInk="#5C3A48",
                 stripLine="#E2C9D3", goldInk="#8A6A3E", note="#8A7880",
                 stepMuted="#C6B0BA", stepSmall="#AB939D", footerNote="#8E7B84",
                 miniNote="#6B4655", sub="#BDA6AF", nav="#EFE0E6"),
    "teal": dict(bg="#F7F8F7", ink="#182226", muted="#5F6E71", line="#DCE5E3",
                 dark="#12262B", dark2="#1B353B", cream="#EEF5F3",
                 accent="#2F6F73", accentDeep="#23565A", gold="#C9A96A", gold2="#B8965A",
                 tint="#ECF2F1", tintLine="#D6E2DF", stripBg="#E3EDEB", stripInk="#3E5457",
                 stripLine="#CFDFDB", goldInk="#7E6431", note="#7B8A87",
                 stepMuted="#B4C6C3", stepSmall="#93A7A4", footerNote="#7C918E",
                 miniNote="#4A5F5C", sub="#A9BCB9", nav="#DCE9E6"),
    "green": dict(bg="#F7F8F5", ink="#1B2620", muted="#5E6E64", line="#DDE5DC",
                  dark="#1B2A22", dark2="#24382D", cream="#F0F5EF",
                  accent="#3E7A5E", accentDeep="#2E5C46", gold="#C9B27A", gold2="#B69E67",
                  tint="#EDF3EA", tintLine="#D8E3D4", stripBg="#E5EEE1", stripInk="#44564A",
                  stripLine="#D2E0CD", goldInk="#7C6A34", note="#7C8A80",
                  stepMuted="#B5C4B9", stepSmall="#94A69A", footerNote="#7E9084",
                  miniNote="#4B5F52", sub="#AABCB0", nav="#DCE9DE"),
    "radwa": dict(bg="#F5F8FE", ink="#101A2B", muted="#5C6B85", line="#DCE4F2",
                  dark="#071A3C", dark2="#0C2450", cream="#EAF1FC",
                  accent="#0051D8", accentDeep="#003AA6", gold="#E8842B", gold2="#D2701B",
                  tint="#EAF1FC", tintLine="#D2DFF6", stripBg="#E5EDFC", stripInk="#27406B",
                  stripLine="#CBDCF5", goldInk="#9A5A12", note="#6F7F99",
                  stepMuted="#B7C5DC", stepSmall="#95A6C1", footerNote="#8A9BB6",
                  miniNote="#3A4E70", sub="#A7B7CE", nav="#E3EBF9"),
}

ICONS = {
    "laser": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M12 3v4M12 17v4M3 12h4M17 12h4M6.3 6.3l2.8 2.8M14.9 14.9l2.8 2.8M17.7 6.3l-2.8 2.8M9.1 14.9l-2.8 2.8"/></svg>',
    "drop": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M12 3c3.2 4.2 5 6.7 5 9a5 5 0 0 1-10 0c0-2.3 1.8-4.8 5-9Z"/></svg>',
    "needle": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="m14.5 3.5 6 6M17.5 6.5 8 16l-4 1 1-4 9.5-9.5M8 16l-3 3"/></svg>',
    "sparkle": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="m12 3 2.4 5.6L20 11l-5.6 2.4L12 19l-2.4-5.6L4 11l5.6-2.4Z"/></svg>',
    "wave": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M4 5c6 0 10 4 10 10M8 3c6 0 12 5 12 13M4 12c3 0 5 2 5 5"/></svg>',
    "tooth": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M12 4c2.2 0 3-1 5-1 2.2 0 3 1.8 3 4 0 3.4-1.6 5.4-2.2 8.2-.4 1.9-.5 4.8-2.1 4.8-1.7 0-1.5-4.2-3.7-4.2s-2 4.2-3.7 4.2c-1.6 0-1.7-2.9-2.1-4.8C5.6 12.4 4 10.4 4 7c0-2.2.8-4 3-4 2 0 2.8 1 5 1Z"/></svg>',
    "shield": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M12 3 4 6v6c0 4.4 3.4 8.2 8 9 4.6-.8 8-4.6 8-9V6l-8-3Z"/><path d="m9 12 2 2 4-4"/></svg>',
    "clock": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7.5V12l3.2 1.9"/></svg>',
    "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M12 21s7-5.6 7-11a7 7 0 1 0-14 0c0 5.4 7 11 7 11Z"/><circle cx="12" cy="10" r="2.6"/></svg>',
    "chat": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M20 12.5c0 3.6-3.6 6.5-8 6.5-1 0-2-.15-2.9-.43L4 20l1.3-3.4C4.5 15.5 4 14 4 12.5 4 8.9 7.6 6 12 6s8 2.9 8 6.5Z"/></svg>',
    "medal": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><circle cx="12" cy="14" r="5"/><path d="m8 3 4 6 4-6"/></svg>',
    "activity": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M3 12h4l2.5-6 4 12 2.5-6h5"/></svg>',
    "bone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M7 7a2.2 2.2 0 1 0-2.8 2.8 2.2 2.2 0 1 0 2.8 2.8L14.6 20a2.2 2.2 0 1 0 2.8-2.8 2.2 2.2 0 1 0-2.8-2.8Z"/></svg>',
    "scan": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M4 8V5.5A1.5 1.5 0 0 1 5.5 4H8M16 4h2.5A1.5 1.5 0 0 1 20 5.5V8M20 16v2.5a1.5 1.5 0 0 1-1.5 1.5H16M8 20H5.5A1.5 1.5 0 0 1 4 18.5V16M4 12h16"/></svg>',
    "layers": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="m12 3 9 5-9 5-9-5 9-5Z"/><path d="m3 13 9 5 9-5"/></svg>',
}
DEFAULT_ICON = "sparkle"


def hex_to_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def rgba(h, a):
    r, g, b = hex_to_rgb(h)
    return "rgba(%d,%d,%d,%s)" % (r, g, b, a)


def intl_phone(p):
    d = re.sub(r"\D", "", p or "")
    if d.startswith("00"):
        d = d[2:]
    if d.startswith("20"):
        return d
    if d.startswith("0"):
        return "20" + d[1:]
    return d


def voice_words(voice):
    f = (voice or "m").lower().startswith("f")
    if f:
        return dict(cta="احجزي استشارة", ctaShort="احجزي على واتساب",
                    ctaLong="ابدئي الحجز على واتساب", ctaPhone="اتصلي بالعيادة",
                    stepsHead="احجزي في ٣ خطوات", step1Title="ابعتيلنا على واتساب",
                    step1Desc="اكتبي اسمك والخدمة اللي مهتمة بيها، وهنرد عليك في أسرع وقت.",
                    step2Title="تحديد الميعاد", step2Desc="بنحدد الميعاد المناسب ونشرحلك تفاصيل الجلسة قبل الحجز.",
                    step3Title="الجلسة في العيادة", step3Desc="العيادة في {area}، والمواعيد موجودة تحت.",
                    finalHead="جاهزة تحجزي؟")
    return dict(cta="احجز استشارة", ctaShort="احجز على واتساب",
                ctaLong="ابدأ الحجز على واتساب", ctaPhone="اتصل بالعيادة",
                stepsHead="احجز في ٣ خطوات", step1Title="ابعتلنا على واتساب",
                step1Desc="اكتب اسمك والخدمة اللي مهتم بيها، وهنرد عليك في أسرع وقت.",
                step2Title="تحديد الميعاد", step2Desc="بنحدد الميعاد المناسب ونشرحلك تفاصيل الجلسة قبل الحجز.",
                step3Title="الجلسة في العيادة", step3Desc="العيادة في {area}، والمواعيد موجودة تحت.",
                finalHead="جاهز تحجز؟")


def auto_facts(cfg):
    facts = []
    if cfg.get("whatsapp"):
        facts.append({"icon": "chat", "title": "حجز على واتساب",
                      "desc": "الحجز والاستفسار على واتساب على طول."})
    if cfg.get("hours"):
        facts.append({"icon": "clock", "title": "مواعيد معلنة",
                      "desc": cfg.get("hours_short") or "المواعيد موجودة تحت."})
    if cfg.get("address"):
        if cfg.get("area") and cfg.get("city"):
            _place = "%s — %s." % (cfg["area"], cfg["city"])
        elif cfg.get("area"):
            _place = "%s." % cfg["area"]
        else:
            _place = cfg["address"]
        facts.append({"icon": "pin", "title": "مكان محدد", "desc": _place})
    if cfg.get("services"):
        facts.append({"icon": "layers", "title": "خدمات في مكان واحد",
                      "desc": "الخدمات اللي بتقدمها العيادة موجودة فوق بالتفصيل."})
    return facts


def auto_faq(cfg):
    faq = []
    if cfg.get("whatsapp"):
        faq.append({"q": "إزاي أحجز؟",
                    "a": "ابعت رسالة واتساب على %s وهنرد عليك ونحدد الميعاد." % cfg.get("phone") or cfg.get("whatsapp")})
    if cfg.get("address"):
        faq.append({"q": "فين مكان العيادة؟", "a": '<span dir="auto">%s</span>' % cfg["address"]})
    if cfg.get("hours_short"):
        faq.append({"q": "مواعيد العمل إيه؟", "a": cfg["hours_short"]})
    return faq


def build_context(cfg, base_url):
    pal_name = cfg.get("palette", "rosewood")
    if isinstance(pal_name, dict):
        pal = dict(PALETTES[cfg.get("palette_base", "rosewood")])
        for k, v in pal_name.items():
            pal[k] = v
    else:
        pal = dict(PALETTES.get(pal_name, PALETTES["rosewood"]))

    v = voice_words(cfg.get("voice"))
    name_ar = cfg["name_ar"]
    ref_name = cfg.get("ref_name") or name_ar
    ref_of = cfg.get("ref_of") or ("لـ" + ref_name)
    area = cfg.get("area", "")
    city = cfg.get("city", "")
    specialty = cfg.get("specialty", "")
    specialty_long = cfg.get("specialty_long") or specialty
    phone = cfg.get("phone", "")
    wa = cfg.get("whatsapp", "")
    wa_text = cfg.get("wa_text") or "السلام عليكم، أنا جاي من الموقع وعايز أحجز."
    wa_href = "https://wa.me/%s?text=%s" % (intl_phone(wa), quote(wa_text)) if wa else ""
    phone_intl = "+" + intl_phone(phone) if phone else ""

    services = []
    for s in cfg.get("services", []) or []:
        _d = (s.get("desc") or "").strip()
        services.append({"title": s.get("title", ""), "desc": _d,
                         "descHtml": ("<p>%s</p>" % _d) if _d else "",
                         "icon": ICONS.get(s.get("icon", DEFAULT_ICON), ICONS[DEFAULT_ICON])})
    facts = []
    for s in (cfg.get("facts") or auto_facts(cfg)):
        facts.append({"title": s.get("title", ""), "desc": s.get("desc", ""),
                      "icon": ICONS.get(s.get("icon", DEFAULT_ICON), ICONS[DEFAULT_ICON])})
    faq = cfg.get("faq") or auto_faq(cfg)

    hours_rows = [{"days": h.get("days", ""), "time": h.get("time", "")} for h in cfg.get("hours", []) or []]
    work_days = cfg.get("work_days") or ""
    area_line = "، ".join([x for x in [area, city] if x])
    badge = cfg.get("badge") or area_line
    hero_h1 = cfg.get("hero_h1") or ("%s<br><span class=\"accent\">في %s</span>" % (specialty_long or name_ar, area) if area else (specialty_long or name_ar))
    lead = cfg.get("lead") or ("%s — %s%s." % (name_ar, specialty_long, (" في " + area) if area else ""))

    title = "%s | %s%s" % (name_ar, specialty_long, (" — " + area) if area else "")
    desc = lead if len(lead) <= 165 else lead[:162].rstrip() + "…"

    ld = {"@context": "https://schema.org", "@type": cfg.get("meta_type", "MedicalClinic"),
          "name": name_ar}
    if phone:
        ld["telephone"] = phone_intl
    if cfg.get("address"):
        addr = {"@type": "PostalAddress", "streetAddress": cfg["address"], "addressCountry": "EG"}
        if area_line:
            addr["addressLocality"] = area_line
        ld["address"] = addr
    if area_line:
        ld["areaServed"] = area_line

    ctx = {
        "title": title, "description": desc, "jsonld": json.dumps(ld, ensure_ascii=False),
        "monogram": cfg.get("monogram", (name_ar[:2] if name_ar else "TD")),
        "nameLatin": cfg.get("name_latin") or name_ar,
        "nameShort": name_ar, "refName": ref_name, "ofClinic": ref_of,
        "specialty": specialty, "specialtyLong": specialty_long,
        "badgeText": badge, "heroH1": hero_h1, "lead": lead,
        "waHref": wa_href, "phone": phone, "phoneIntl": phone_intl,
        "waExtra": " · ".join(cfg.get("whatsapp_extra", []) or []),
        "services": services, "facts": facts, "faq": faq, "hours": hours_rows,
        "servicesHead": cfg.get("services_head") or "الخدمات",
        "servicesSub": cfg.get("services_sub") or ("الخدمات اللي بتقدمها %s." % ref_name),
        "servicesNote": cfg.get("services_note") or "الأسعار والتفاصيل بتتأكد مع العيادة على واتساب.",
        "whyHead": cfg.get("why_head") or ("%s — المعلومات الأساسية" % name_ar),
        "whySub": cfg.get("why_sub") or "أهم حاجات محتاجة تعرفها قبل ما تحجز.",
        "hoursShort": cfg.get("hours_short") or "",
        "hoursLine2": cfg.get("hours_line2") or (("الحجز والاستفسار على واتساب " + phone) if wa else ""),
        "hoursNote": cfg.get("hours_note") or "",
        "workDays": work_days,
        "visitNote": cfg.get("visit_note") or "",
        "visitNav": ("المكان والمواعيد" if (hours_rows or cfg.get("hours_note")) else ("المكان وأيام العمل" if work_days else "المكان")),
        "visitHead": cfg.get("visit_head") or (("العيادة في " + area) if area else "المكان والمواعيد"),
        "visitSub": cfg.get("visit_sub") or (("، ".join([x for x in [area, city] if x])) + (" — " + cfg["hours_short"] if cfg.get("hours_short") else "")),
        "address": ('<span dir="auto">%s</span>' % cfg["address"]) if cfg.get("address") else "", "area": area, "areaLine": area_line,
        "bookPill": (cfg["book_pill"] if cfg.get("book_pill") is not None else ("بالحجز المسبق" if cfg.get("whatsapp") else "")),
        "stepsHead": cfg.get("steps_head") or v["stepsHead"],
        "stepsSub": cfg.get("steps_sub") or "خطوات بسيطة، والحجز كله على واتساب.",
        "step1Title": v["step1Title"], "step1Desc": cfg.get("step1_desc") or (
            v["step1Desc"] if cfg.get("services") else
            ("اكتبي اسمك واسألي عن أي حاجة محتاجة تعرفيها، وهنرد عليك في أسرع وقت." if voice_words(cfg.get("voice"))["cta"].startswith("احجزي")
             else "اكتب اسمك واسأل عن أي حاجة محتاج تعرفها، وهنرد عليك في أسرع وقت.")),
        "step2Title": v["step2Title"], "step2Desc": v["step2Desc"],
        "step3Title": v["step3Title"], "step3Desc": cfg.get("step3_desc") or (
            v["step3Desc"].replace("{area}", area or "العيادة") if cfg.get("hours") else
            ("العيادة في %s — العنوان تحت." % area if area else "العيادة — العنوان تحت.")),
        "stepsSmall": cfg.get("steps_small") or (("الرقم: %s" % phone) if phone else ""),
        "cta": v["cta"], "ctaShort": v["ctaShort"], "ctaLong": v["ctaLong"], "ctaPhone": v["ctaPhone"],
        "finalHead": cfg.get("final_head") or v["finalHead"],
        "finalSub": cfg.get("final_sub") or (("الحجز والاستفسار على واتساب على %s." % phone) if phone else "الحجز والاستفسار على واتساب."),
        "footerLine": cfg.get("footer_line") or ((" · ".join([x for x in [area_line, phone] if x]))),
    }
    # flags
    ctx["hasHoursCard"] = bool(hours_rows or cfg.get("hours_note") or cfg.get("visit_note") or work_days)
    _about = (cfg.get("about") or "").strip()
    ctx["about"] = bool(_about)
    ctx["aboutText"] = _about
    ctx["aboutKicker"] = cfg.get("about_kicker") or "عن العيادة"
    ctx["aboutHead"] = cfg.get("about_head") or ("عن " + (cfg.get("ref_name") or name_ar))
    _map = cfg.get("map_url") or ""
    if not _map and cfg.get("address"):
        _q = "، ".join([x for x in [cfg["address"], area, city] if x])
        _map = "https://www.google.com/maps/search/?api=1&query=" + quote(_q)
    ctx["mapUrl"] = _map
    ctx["mapLabel"] = cfg.get("map_label") or "الموقع على الخريطة"
    ctx["footNote"] = cfg.get("footer_note") or "إعداد الصفحة: TITAN Digital"
    ctx["demoStrip"] = bool(cfg.get("demo_strip"))
    ctx["logoContain"] = cfg.get("logo_fit", "") == "contain"
    ctx["logoHeader"] = "" if ctx["logoContain"] else cfg.get("logo", "")
    ctx["logoUrl"] = cfg.get("logo", "")
    ctx["noLogo"] = not bool(cfg.get("logo"))
    ctx["wa"] = bool(wa_href)
    ctx["phoneNoWa"] = bool(phone_intl) and not wa_href
    ctx["servicesFlag"] = bool(services)
    ctx["visit"] = bool(cfg.get("address") or hours_rows or phone or cfg.get("whatsapp"))
    ctx["booking"] = bool(wa_href or phone_intl)
    ctx["addressFlag"] = bool(cfg.get("address"))
    # palette tokens
    ctx.update({
        "bg": pal["bg"], "ink": pal["ink"], "muted": pal["muted"], "line": pal["line"],
        "dark": pal["dark"], "dark2": pal["dark2"], "cream": pal["cream"],
        "accent": pal["accent"], "accentDeep": pal["accentDeep"], "gold": pal["gold"], "gold2": pal["gold2"],
        "tint": pal["tint"], "tintLine": pal["tintLine"],
        "stripBg": pal["stripBg"], "stripInk": pal["stripInk"], "stripLine": pal["stripLine"],
        "goldInk": pal["goldInk"], "noteColor": pal["note"],
        "stepMuted": pal["stepMuted"], "stepSmall": pal["stepSmall"], "footerNote": pal["footerNote"],
        "miniNoteInk": pal["miniNote"], "subColor": pal["sub"], "navColor": pal["nav"],
        "darkRgba": rgba(pal["dark"], ".96"),
        "a08": rgba(pal["accent"], ".08"), "a10": rgba(pal["accent"], ".10"),
        "a12": rgba(pal["accent"], ".12"), "a28": rgba(pal["accent"], ".28"),
        "g14": rgba(pal["gold"], ".14"), "g16": rgba(pal["gold"], ".16"),
        "g18": rgba(pal["gold"], ".18"), "g25": rgba(pal["gold"], ".25"),
        "g28": rgba(pal["gold"], ".28"), "g35": rgba(pal["gold"], ".35"),
        "g40": rgba(pal["gold"], ".40"), "g55": rgba(pal["gold"], ".55"),
        "darkhex": pal["dark"].lstrip("#"), "goldhex": pal["gold"].lstrip("#"),
        "url": base_url.rstrip("/") + "/" + cfg["slug"] + ".html",
    })
    return ctx


def render(tpl, ctx):
    def each(m):
        key, body = m.group(1).strip(), m.group(2)
        items = ctx.get(key) or []
        out = []
        for it in items:
            b = body
            for k, val in it.items():
                b = b.replace("{{" + k + "}}", str(val))
            out.append(b)
        return "".join(out)

    tpl = re.sub(r"<!--EACH\s+(\w+)-->(.*?)<!--/EACH-->", each, tpl, flags=re.S)

    def cond(m):
        key, body = m.group(1).strip(), m.group(2)
        return body if ctx.get(key) else ""

    # innermost-first so nested IF blocks resolve correctly
    prev = None
    while prev != tpl:
        prev = tpl
        tpl = re.sub(r"<!--IF\s+(\w+)-->((?:(?!<!--IF\s).)*?)<!--/IF-->", cond, tpl, flags=re.S)

    def tok(m):
        k = m.group(1)
        return str(ctx.get(k, ""))

    tpl = re.sub(r"\{\{(\w+)\}\}", tok, tpl)
    return tpl


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--configs", default=os.path.join(HERE, "clinics"))
    ap.add_argument("--template", default=os.path.join(HERE, "template.html"))
    ap.add_argument("--out", default=os.path.join(HERE, "dist"))
    ap.add_argument("--base-url", default="https://abdallanai369-lgtm.github.io/titan-digital-demos/clinics")
    args = ap.parse_args()

    with open(args.template, encoding="utf-8") as f:
        tpl = f.read()
    os.makedirs(args.out, exist_ok=True)

    files = sorted(f for f in os.listdir(args.configs) if f.endswith(".json"))
    if not files:
        sys.exit("no clinic configs in " + args.configs)

    manifest = []
    problems = []
    for fn in files:
        with open(os.path.join(args.configs, fn), encoding="utf-8") as f:
            cfg = json.load(f)
        if (cfg.get("hours") or cfg.get("hours_short") or cfg.get("hours_note")) and cfg.get("hours_source") != "own":
            problems.append("%s: hours present without hours_source='own' -> dropped" % fn)
            for k in ("hours", "hours_short", "hours_note", "hours_line2"):
                cfg.pop(k, None)
        for req in ("slug", "name_ar"):
            if not cfg.get(req):
                problems.append("%s: missing %s" % (fn, req))
        if not (cfg.get("phone") or cfg.get("whatsapp")):
            problems.append("%s: no phone and no whatsapp" % fn)
        ctx = build_context(cfg, args.base_url)
        html = render(tpl, ctx)
        left = re.findall(r"\{\{\w+\}\}", html)
        if left:
            problems.append("%s: unresolved tokens %s" % (fn, sorted(set(left))))
        if "<!--IF" in html or "<!--EACH" in html:
            problems.append("%s: unrendered block markers" % fn)
        if "TITAN Digital" not in html:
            problems.append("%s: missing TITAN attribution line" % fn)
        out_path = os.path.join(args.out, cfg["slug"] + ".html")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(html)
        manifest.append({
            "slug": cfg["slug"],
            "name": cfg["name_ar"],
            "name_latin": cfg.get("name_latin", ""),
            "area": cfg.get("area", ""),
            "specialty": cfg.get("specialty", ""),
            "phone": cfg.get("phone", ""),
            "whatsapp": cfg.get("whatsapp", ""),
            "url": ctx["url"],
            "sections": [k for k in ("about", "services", "facts", "booking", "visit", "map", "faq") if ctx.get(k)],
            "generated_at": datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds"),
        })
        print("%-22s %6.1f KB  %s" % (cfg["slug"] + ".html", len(html.encode()) / 1024, ctx["url"]))

    with open(os.path.join(args.out, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
    print("\n%d pages + manifest.json -> %s" % (len(manifest), args.out))
    if problems:
        print("\nPROBLEMS:")
        for p in problems:
            print("  -", p)
        sys.exit(1)


if __name__ == "__main__":
    main()
