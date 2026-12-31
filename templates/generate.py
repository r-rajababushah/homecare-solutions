#!/usr/bin/env python3
"""Generate all 160 problem pages and sitemap.xml for the site.

Usage:
    python3 templates/generate.py
"""
from __future__ import annotations

import hashlib
import html
import json
from flatten_routes import flatten, public_path
from build_sitemap import write_sitemap
from prepare_navigation import prepare_navigation
from seo_metadata import page_title
from pathlib import Path
from urllib.parse import quote

BASE_DIR = Path(__file__).resolve().parent.parent
TEMPLATES_DIR = BASE_DIR / "templates"
CONFIG_JSON = TEMPLATES_DIR / "site-config.json"
PROBLEMS_JSON = TEMPLATES_DIR / "problems.json"
PROBLEM_TEMPLATE = TEMPLATES_DIR / "problem-template.html"
PROBLEMS_NE_JSON = TEMPLATES_DIR / "problems-ne.json"
PROBLEM_TEMPLATE_NE = TEMPLATES_DIR / "problem-template-ne.html"

SITE_CONFIG = json.loads(CONFIG_JSON.read_text(encoding="utf-8"))
SITE_URL = SITE_CONFIG["url"]
BUSINESS_NAME = SITE_CONFIG["brand"]
NEPALI_BUSINESS_NAME = SITE_CONFIG["nepaliBrand"]
PHONE_DISPLAY = SITE_CONFIG["phoneDisplay"]
WHATSAPP_NUMBER = SITE_CONFIG["whatsappNumber"]
BUSINESS_EMAIL = SITE_CONFIG["email"]
BUSINESS_HOURS = SITE_CONFIG["hours"]
BUSINESS_SAME_AS = [SITE_CONFIG["facebook"], SITE_CONFIG["instagram"]]
FAVICON_VER = hashlib.sha256((BASE_DIR / "favicon.svg").read_bytes()).hexdigest()[:8]
ICO_VER = hashlib.sha256((BASE_DIR / "favicon.ico").read_bytes()).hexdigest()[:8]


def asset_hash(rel_path: str) -> str:
    return hashlib.sha256((BASE_DIR / rel_path).read_bytes()).hexdigest()[:8]

CATEGORIES = {
    "gas-stove": {
        "label": "Gas Stove & Hob",
        "service_name": "Gas Stove & Hob Repair",
        "service_id": 4,
        "service_file": "gas-stove-hob-repair-kathmandu.html",
        "nepali_link": "ne/gas-stove-hob-repair-kathmandu.html",
        "service_mode": "Doorstep Repair & Leak Test",
        "brands": "CG, Elica, Faber, Glen, Prestige, Sunflame, Hindware, Baltra, Bosch & local LPG hobs",
        "estimate_note": "Standard upfront inspection charge covers burner pressure, nozzle, valve, and leak testing. Replacement brass burners, copper tubing, thermocouples, or glass tops are quoted clearly before fitting.",
        "img_name": "gas-stove-hob-repair-kathmandu.jpg",
        "visual_title": "On-Site Gas Stove & Hob Service",
        "visual_sub": "Blue-flame tuning, auto-ignition diagnostics & soap-bubble LPG leak testing across Kathmandu Valley.",
    },
    "cooking-range": {
        "label": "Cooking Range & Oven",
        "service_name": "Cooking Range Repair",
        "service_id": 5,
        "service_file": "cooking-range-repair-kathmandu.html",
        "nepali_link": "ne/index.html",
        "service_mode": "Doorstep Oven & Hob Service",
        "brands": "Beko, Ariston, Elba, LG, Whirlpool, CG, Bajaj, Bosch & dual-fuel cooking ranges",
        "estimate_note": "Standard inspection covers thermostat calibration, top/bottom burners, thermocouple, igniter, hinges, and door gasket. Specialized glass, motors, or thermostats are priced upfront before fitting.",
        "img_name": "cooking-range-repair-kathmandu.jpg",
        "visual_title": "Freestanding & Built-In Range Care",
        "visual_sub": "Safe gas, electric, and hybrid oven repair with calibrated temperature verification.",
    },
    "commercial-chulo": {
        "label": "Commercial Chulo",
        "service_name": "Hotel & Commercial Chulo Repair",
        "service_id": 6,
        "service_file": "hotel-commercial-chulo-repair-kathmandu.html",
        "nepali_link": "ne/hotel-commercial-chulo-repair-kathmandu.html",
        "service_mode": "On-Site Commercial Kitchen Service",
        "brands": "Chinese wok jet ranges, Indian bhatti stoves, Continental ranges, momo steamers, tandoor & GI/copper manifolds",
        "estimate_note": "Commercial kitchen visits cover burner flow, high-pressure regulator stability, brass valves, and GI/copper pipeline leak checks. Priority early-morning or off-peak slots available.",
        "img_name": "commercial-chulo-repair-kathmandu.jpg",
        "visual_title": "Hotel, Cafe & Restaurant Gas Line Service",
        "visual_sub": "High-pressure tuning, manifold leak testing & zero-downtime off-peak maintenance in Kathmandu Valley.",
    },
    "ac": {
        "label": "Air Conditioner (AC)",
        "service_name": "AC Repair & Servicing",
        "service_id": 1,
        "service_file": "ac-repair-kathmandu.html",
        "nepali_link": "ne/index.html",
        "service_mode": "Doorstep AC Diagnosis & Service",
        "brands": "LG, Samsung, Midea, Himstar, CG, Whirlpool, Daikin, Hitachi, Gree, Voltas & Carrier",
        "estimate_note": "Inspection covers cooling delta-T, drainage, capacitor/PCB check, and refrigerant pressure. Any jet-pump service, leak brazing, or gas refill charge is confirmed clearly before work starts.",
        "img_name": "ac-repair-kathmandu.jpg",
        "visual_title": "Split, Window & Inverter AC Specialists",
        "visual_sub": "Jet-pump servicing, water-drip fixes, PCB/capacitor repair & leak-checked gas refilling.",
    },
    "washing-machine": {
        "label": "Washing Machine",
        "service_name": "Washing Machine Repair",
        "service_id": 2,
        "service_file": "washing-machine-repair-kathmandu.html",
        "nepali_link": "ne/index.html",
        "service_mode": "Doorstep Mechanical & PCB Repair",
        "brands": "LG, Samsung, Whirlpool, IFB, CG, Himstar, Midea, Bosch, Videocon & Haier",
        "estimate_note": "Front-load, top-load, and semi-automatic washers are diagnosed on-site. Parts such as drain pumps, inlet valves, belts, door locks, bearings, or PCBs are quoted upfront before replacement.",
        "img_name": "washing-machine-repair-kathmandu.jpg",
        "visual_title": "Front-Load & Top-Load Washer Repair",
        "visual_sub": "Spin, drain, error-code, shock/earthing & drum-bearing fixes with 90-day service warranty.",
    },
    "fridge": {
        "label": "Refrigerator & Fridge",
        "service_name": "Refrigerator & Fridge Repair",
        "service_id": 3,
        "service_file": "refrigerator-fridge-repair-kathmandu.html",
        "nepali_link": "ne/index.html",
        "service_mode": "Doorstep Cooling & Gas Repair",
        "brands": "LG, Samsung, Whirlpool, CG, Himstar, Midea, Haier, Godrej, Hitachi & Bosch",
        "estimate_note": "Single-door, double-door frost-free, side-by-side, and inverter refrigerators are checked for airflow, defrost circuit, relay/overload, gasket, and refrigerant pressure before quoting.",
        "img_name": "fridge-repair-kathmandu.jpg",
        "visual_title": "Single, Double-Door & Inverter Fridge Care",
        "visual_sub": "Fast cooling diagnosis, defrost fixes, relay/PCB repair & leak-tested refrigerant refilling.",
    },
    "gas-geyser": {
        "label": "Gas Geyser",
        "service_name": "Gas Geyser Repair",
        "service_id": 7,
        "service_file": "gas-geyser-repair-kathmandu.html",
        "nepali_link": "ne/gas-stove-hob-repair-kathmandu.html",
        "service_mode": "Doorstep Safety & Heating Repair",
        "brands": "Baltra, CG, Himstar, Bajaj, Racold, Yasuda, Kenstar & standard 6L/10L/12L LPG geysers",
        "estimate_note": "Gas geyser visits always include combustion/flame check, battery/ignition test, water flow sensor check, and gas-pipe leak verification. Copper coil soldering or replacement is quoted upfront.",
        "img_name": "gas-geyser-repair-kathmandu.jpg",
        "visual_title": "Safe Instant Gas Geyser Service",
        "visual_sub": "Ignition, low-pressure flow sensor, copper heat-exchanger & flue safety checks for Kathmandu winters.",
    },
    "gas-heater": {
        "label": "Gas Heater",
        "service_name": "Gas Heater Repair",
        "service_id": 8,
        "service_file": "gas-heater-repair-kathmandu.html",
        "nepali_link": "ne/gas-stove-hob-repair-kathmandu.html",
        "service_mode": "Doorstep Winter Heating Service",
        "brands": "Baltra, CG, Yasuda, Himstar, Delonghi, Rinnai & 3-panel portable LPG room heaters",
        "estimate_note": "Room gas heater servicing covers piezo sparker, pilot jet, thermocouple, ODS oxygen sensor, ceramic plates, tip-over safety switch, and regulator hose leak testing.",
        "img_name": "gas-heater-repair-kathmandu.jpg",
        "visual_title": "Portable LPG Room Heater Repair",
        "visual_sub": "ODS sensor, thermocouple, ceramic tile replacement & gas hose safety checks.",
    },
    "microwave": {
        "label": "Microwave Oven",
        "service_name": "Microwave Oven Repair",
        "service_id": 9,
        "service_file": "microwave-oven-repair-kathmandu.html",
        "nepali_link": "ne/index.html",
        "service_mode": "High-Voltage Safe Repair",
        "brands": "LG, Samsung, Whirlpool, IFB, CG, Midea, Panasonic, Bajaj & Morphy Richards",
        "estimate_note": "High-voltage parts (magnetron, diode, capacitor, transformer) are tested safely after full discharge. Mica sheets, fuses, bulbs, couplers, or door switches are often fixed in one visit.",
        "img_name": "microwave-oven-repair-kathmandu.jpg",
        "visual_title": "Solo, Grill & Convection Microwave Service",
        "visual_sub": "No-heat magnetron fixes, sparking mica-sheet swaps & touchpad/PCB diagnostics.",
    },
    "chimney": {
        "label": "Kitchen Chimney",
        "service_name": "Chimney Cleaning & Repair",
        "service_id": 10,
        "service_file": "chimney-cleaning-repair-kathmandu.html",
        "nepali_link": "ne/gas-stove-hob-repair-kathmandu.html",
        "service_mode": "Deep Degreasing & Motor Repair",
        "brands": "Elica, Faber, Glen, Hindware, CG, Kaff, Sunflame & auto-clean kitchen chimneys",
        "estimate_note": "Service cost depends on size (60cm/90cm), baffle vs. mesh filter, duct length, and whether deep degreasing, capacitor/motor replacement, or gesture/touch-PCB repair is needed.",
        "img_name": "chimney-cleaning-repair-kathmandu.jpg",
        "visual_title": "Kitchen Chimney Degreasing & Motor Service",
        "visual_sub": "Strong smoke suction restoration, oil-drip cleaning, blower motor & touch-panel repair.",
    },
    "garden-heater": {
        "label": "Garden & Patio Heater",
        "service_name": "Garden & Patio Heater Repair",
        "service_id": 11,
        "service_file": "garden-patio-heater-repair-kathmandu.html",
        "nepali_link": "ne/hotel-commercial-chulo-repair-kathmandu.html",
        "service_mode": "On-Site Outdoor Cafe & Home Service",
        "brands": "Mushroom & pyramid quartz-tube outdoor patio gas heaters used in cafes, rooftops & gardens",
        "estimate_note": "Ideal for restaurants, rooftops, and homes across Kathmandu Valley. Covers pilot, burner mesh, anti-tilt switch, control valve, hose/regulator, and quartz glass tube replacement.",
        "img_name": "garden-patio-heater-repair-kathmandu.jpg",
        "visual_title": "Outdoor Rooftop & Cafe Patio Heater Repair",
        "visual_sub": "Keep outdoor seating warm safely with pilot, burner mesh, valve & quartz-tube servicing.",
    },
}

AREAS = [(a["name"], a["file"]) for a in SITE_CONFIG["areas"]]

VALLEY_NEIGHBORHOODS = [
    "Kathmandu", "Lalitpur", "Patan", "Bhaktapur", "Kirtipur", "Thankot", "Satungal", "Naikap", "Chandragiri",
    "Swayambhu", "Tahachal", "Sitapaila", "Kalimati", "Kalanki", "Balaju", "Samakhusi", "Gongabu", "Banasthali",
    "Kapan", "Dhapasi", "Tokha", "Basundhara", "Maharajgunj", "Budhanilkantha", "Bouddha", "Chabahil", "Jorpati",
    "Gokarneshwar", "Thamel", "Lazimpat", "Baluwatar", "Naxal", "Putalisadak", "New Road", "Baneshwor", "Koteshwor",
    "Tinkune", "Balkumari", "Lagankhel", "Pulchowk", "Mangal Bazar", "Jawalakhel", "Jhamsikhel", "Sanepa", "Gwarko",
    "Imadol", "Siddhipur", "Tikathali", "Mahalaxmi", "Satdobato", "Hattiban", "Khumaltar", "Bhaisepati", "Sainbu",
    "Harisiddhi", "Madhyapur Thimi", "Lokanthali", "Kaushaltar", "Gatthaghar", "Radhe Radhe", "Bode",
    "Suryabinayak", "Sallaghari", "Jagati", "Kamalbinayak", "Dadhikot", "Sipadol", "Gothatar", "Pepsicola",
    "Mulpani", "Kadaghari",
]

SEVERITY_META = {
    "critical": ("Critical Safety", "badge-critical"),
    "high": ("High Priority", "badge-high"),
    "medium": ("Standard Repair", "badge-medium"),
    "low": ("Routine Service", "badge-low"),
}


def esc(text: str) -> str:
    return html.escape(str(text), quote=True)


IMG_DIMS = {
    "ac-repair-kathmandu.jpg": (1024, 559),
    "chimney-cleaning-repair-kathmandu.jpg": (1024, 559),
    "commercial-chulo-repair-kathmandu.jpg": (1024, 646),
    "cooking-range-repair-kathmandu.jpg": (1024, 646),
    "cooktop-repair-kathmandu.jpg": (1024, 720),
    "fridge-repair-kathmandu.jpg": (1024, 559),
    "garden-patio-heater-repair-kathmandu.jpg": (1024, 559),
    "gas-geyser-repair-kathmandu.jpg": (1024, 559),
    "gas-heater-repair-kathmandu.jpg": (1024, 559),
    "gas-hob-repair-kathmandu.jpg": (1024, 559),
    "gas-stove-hob-repair-kathmandu.jpg": (1024, 559),
    "inbuilt-chulha-repair-kathmandu.jpg": (1024, 722),
    "microwave-oven-repair-kathmandu.jpg": (1024, 559),
    "washing-machine-repair-kathmandu.jpg": (1024, 825),
}


def build_visual_card(cat: dict, root: str) -> str:
    img_path = BASE_DIR / "assets" / "images" / cat["img_name"]
    if img_path.is_file():
        w, h = IMG_DIMS.get(cat["img_name"], (1024, 559))
        return (
            '<div class="photo-card">'
            f'<img src="{root}assets/images/{esc(cat["img_name"])}" '
            f'alt="{esc(cat["visual_title"])}" width="{w}" height="{h}" decoding="async" loading="eager">'
            "</div>"
        )
    return (
        '<div class="photo-card"><div class="photo-placeholder">'
        '<div class="photo-placeholder-icon" aria-hidden="true">'
        '<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
        '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/>'
        "</svg></div>"
        f'<div><strong>{esc(cat["visual_title"])}</strong><span>{esc(cat["visual_sub"])}</span></div>'
        "</div></div>"
    )


def build_diagnostic_table(table: dict | None) -> str:
    if not table:
        return ""
    title = esc(table.get("title", "Quick Diagnostic Reference"))
    headers = "".join(f"<th>{esc(h)}</th>" for h in table.get("headers", []))
    rows = "".join(
        "<tr>" + "".join(f"<td>{esc(c)}</td>" for c in row) + "</tr>"
        for row in table.get("rows", [])
    )
    return (
        '<section class="content-box">\n'
        f"  <h2>{title}</h2>\n"
        '  <div class="table-wrap"><table class="data-table">'
        f"<thead><tr>{headers}</tr></thead><tbody>{rows}</tbody>"
        "</table></div>\n"
        "</section>"
    )


def build_safety_banner(item: dict) -> str:
    alert = item.get("safety_alert")
    severity = item.get("severity", "medium")
    if not alert and severity != "critical":
        return ""
    css_class = "alert-critical" if severity == "critical" else "alert-warning"
    heading = alert["title"] if alert else "Safety First — Urgent Fault"
    body = alert["body"] if alert else "Stop using this appliance and turn off the gas regulator or MCB until inspected."
    return (
        f'<div class="alert {css_class}" role="alert">'
        '<span class="alert-icon" aria-hidden="true">⚠</span>'
        f"<div><strong>{esc(heading)}</strong><p>{esc(body)}</p></div></div>"
    )


def build_faqs_html(faqs: list) -> str:
    parts = []
    for entry in faqs:
        q = entry[0]
        a = entry[1]
        is_ne = any("\u0900" <= ch <= "\u097f" for ch in q)
        label = '<span class="faq-ne-label">नेपाली</span>' if is_ne else ""
        parts.append(
            '              <div class="faq-item">\n'
            f'                <button class="faq-question" type="button" aria-expanded="false"><span>{label}{esc(q)}</span><span class="faq-chevron" aria-hidden="true">+</span></button>\n'
            f'                <div class="faq-answer"><p>{esc(a)}</p></div>\n'
            "              </div>"
        )
    return "\n".join(parts)


def first_sentence(text: str) -> str:
    clean = " ".join(str(text or "").strip().split())
    parts = clean.split(". ")
    out = parts[0].strip()
    if out and not out.endswith((".", "?", "!")):
        out += "."
    return out


def build_voice_qa(item: dict, cat: dict) -> str:
    short = item["short_title"].strip()
    primary_roman = item.get("roman_hint", short).split(",")[0].strip()
    cat_short = cat["label"].split(" (")[0].split(" & ")[0]
    cat_key_word = cat_short.split()[0].lower()
    ne_topic = (
        primary_roman
        if cat_key_word in primary_roman.lower() or (cat_key_word == "gas" and "chulo" in primary_roman.lower())
        else f"{cat_short} {primary_roman[:1].lower()}{primary_roman[1:]}"
    )
    primary_cause = item["causes"][0].strip().rstrip(".")
    diag_sentence = first_sentence(item["overview"])
    safety_line = (
        item["safety_alert"]["body"].strip()
        if item.get("safety_alert")
        else item["diy_do"][0].strip()
    )
    if safety_line and not safety_line.endswith((".", "!", "?")):
        safety_line += "."

    article = "an" if cat["label"][:1].lower() in "aeiou" else "a"
    en_q = f"What causes {short} in {article} {cat['label']}?"
    en_ans = f"{diag_sentence} Most often it points to {primary_cause[:1].lower()}{primary_cause[1:]}."
    ne_q = f"{ne_topic} huda k garne?"
    ne_ans = (
        f"{ne_topic} samasya dherai jasto {primary_cause[:1].lower()}{primary_cause[1:]} le garda huncha. "
        f"Surakshit check: {safety_line} घरमै मर्मत र जाँचको लागि कल वा WhatsApp: {PHONE_DISPLAY}."
    )
    return (
        '          <section class="content-box">\n'
        f'            <h2>{esc(en_q)}</h2>\n'
        f'            <p style="color:var(--ink);font-weight:500;">{esc(en_ans)}</p>\n'
        f'            <div class="alert alert-info" style="margin-bottom:14px;">'
        '<span class="alert-icon" aria-hidden="true">✓</span>'
        f'<div><strong>Quick safety check before calling</strong><p>{esc(safety_line)}</p></div></div>\n'
        f'            <h2 style="margin-top:8px;">{esc(ne_q)}</h2>\n'
        f'            <p style="margin-bottom:0;">{esc(ne_ans)}</p>\n'
        '          </section>'
    )


def enrich_faqs(item: dict) -> list:
    short = item["short_title"].strip()
    primary_roman = item.get("roman_hint", short).split(",")[0].strip()
    primary_cause = item["causes"][0].strip().rstrip(".")
    out = []
    for q, a in item["faqs"]:
        if any("\u0900" <= ch <= "\u097f" for ch in q + a):
            note = f" (मुख्य कारण: {primary_cause[:1].lower()}{primary_cause[1:]} — {primary_roman} huda k garne check.)"
            if primary_cause.lower() not in a.lower():
                a = f"{a}{note}"
        out.append([q, a])
    return out


def build_json_ld(item: dict, cat: dict, canonical: str, og_image_url: str | None) -> str:
    faqs_entities = [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
        for q, a in enrich_faqs(item)
    ]
    graph = [
        {
            "@type": "LocalBusiness",
            "@id": f"{SITE_URL}/#business",
            "name": BUSINESS_NAME,
            "alternateName": SITE_CONFIG["alternateNames"],
            "telephone": SITE_CONFIG["schemaTelephone"],
            "email": BUSINESS_EMAIL,
            "url": SITE_URL,
            "address": {
                "@type": "PostalAddress",
                "addressLocality": "Lalitpur",
                "addressRegion": "Bagmati",
                "addressCountry": "NP",
            },
            "sameAs": BUSINESS_SAME_AS,
            "areaServed": VALLEY_NEIGHBORHOODS,
            "serviceType": SITE_CONFIG["serviceTypes"],
            "openingHours": BUSINESS_HOURS,
        },
        {
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE_URL}/"},
                {"@type": "ListItem", "position": 2, "name": cat["service_name"], "item": f"{SITE_URL}/services/{cat['service_file']}"},
                {"@type": "ListItem", "position": 3, "name": item["short_title"], "item": canonical},
            ],
        },
        {
            "@type": "TechArticle",
            "headline": item["h1"],
            "description": item["meta_description"],
            "mainEntityOfPage": canonical,
            "publisher": {"@id": f"{SITE_URL}/#business"},
            **({"image": og_image_url} if og_image_url else {}),
        },
        {
            "@type": "FAQPage",
            "mainEntity": faqs_entities,
        },
    ]
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=2)


def generate_problems() -> int:
    data = json.loads(PROBLEMS_JSON.read_text(encoding="utf-8"))
    template = PROBLEM_TEMPLATE.read_text(encoding="utf-8")

    by_cat: dict[str, list[dict]] = {}
    seen = set()
    for entry in data:
        key = (entry["category"], entry["slug"])
        if key in seen:
            raise ValueError(f"Duplicate problem entry: {key}")
        seen.add(key)
        by_cat.setdefault(entry["category"], []).append(entry)

    written = 0
    css_ver = asset_hash("assets/css/style.css")
    cfg_ver = asset_hash("assets/js/config.js")
    js_ver = asset_hash("assets/js/main.js")
    for cat_key, items in by_cat.items():
        if cat_key not in CATEGORIES:
            raise ValueError(f"Unknown category: {cat_key}")
        cat = CATEGORIES[cat_key]
        out_dir = BASE_DIR / "problems" / cat_key
        out_dir.mkdir(parents=True, exist_ok=True)
        img_exists = (BASE_DIR / "assets" / "images" / cat["img_name"]).is_file()
        og_img_url = f"{SITE_URL}/assets/images/{cat['img_name']}" if img_exists else None

        for idx, item in enumerate(items):
            slug = item["slug"]
            rel_path = f"problems/{cat_key}/{slug}.html"
            canonical = f"{SITE_URL}/{rel_path}"
            ne_canonical = f"{SITE_URL}/ne/{rel_path}"
            sev_key = item.get("severity", "medium")
            sev_label, sev_badge = SEVERITY_META[sev_key]
            root = "../../"
            has_ne_mirror = PROBLEMS_NE_JSON.is_file()
            ne_link = f"{root}ne/{rel_path}" if has_ne_mirror else f"{root}{cat['nepali_link']}"
            hreflang_tags = (
                f'<link rel="alternate" hreflang="en" href="{esc(canonical)}">\n'
                f'  <link rel="alternate" hreflang="ne" href="{esc(ne_canonical)}">\n'
                f'  <link rel="alternate" hreflang="x-default" href="{esc(canonical)}">'
                if has_ne_mirror
                else ""
            )

            wa_text = f"Hi {SITE_CONFIG['alternateNames'][0]}, I need help with {item['short_title']} ({cat['label']}) in Kathmandu Valley."
            wa_url = f"https://wa.me/{WHATSAPP_NUMBER}?text={quote(wa_text)}"

            related_pool = [items[(idx + offset) % len(items)] for offset in range(1, min(len(items), 5))]
            related_html = "\n".join(
                f'              <a class="problem-card sev-{esc(r.get("severity", "medium"))}" href="{esc(r["slug"])}.html">'
                f'<strong>{esc(r["short_title"])}</strong>'
                f'<span>{esc(r.get("roman_hint", cat["label"]))}</span></a>'
                for r in related_pool
            )
            areas_html = "\n".join(
                f'              <a class="pill" href="{root}areas/{esc(a_file)}">{esc(a_name)}</a>'
                for a_name, a_file in AREAS
            )

            _img_dims = {
                "ac-repair-kathmandu.jpg": (1024, 559),
                "chimney-cleaning-repair-kathmandu.jpg": (1024, 559),
                "commercial-chulo-repair-kathmandu.jpg": (1024, 646),
                "cooking-range-repair-kathmandu.jpg": (1024, 646),
                "cooktop-repair-kathmandu.jpg": (1024, 720),
                "fridge-repair-kathmandu.jpg": (1024, 559),
                "garden-patio-heater-repair-kathmandu.jpg": (1024, 559),
                "gas-geyser-repair-kathmandu.jpg": (1024, 559),
                "gas-heater-repair-kathmandu.jpg": (1024, 559),
                "gas-hob-repair-kathmandu.jpg": (1024, 559),
                "gas-stove-hob-repair-kathmandu.jpg": (1024, 559),
                "inbuilt-chulha-repair-kathmandu.jpg": (1024, 722),
                "microwave-oven-repair-kathmandu.jpg": (1024, 559),
                "washing-machine-repair-kathmandu.jpg": (1024, 825),
            }
            _dim = _img_dims.get(cat["img_name"]) if og_img_url else None
            _og_img_extra = (
                f'\n  <meta property="og:image:width" content="{_dim[0]}">'
                f'\n  <meta property="og:image:height" content="{_dim[1]}">'
                f'\n  <meta property="og:image:type" content="image/jpeg">'
            ) if _dim else ""
            replacements = {
                "{{TITLE}}": esc(page_title(item["title"])),
                "{{BRAND_NAME}}": esc(BUSINESS_NAME),
                "{{SITE_NAME}}": esc(BUSINESS_NAME),
                "{{H1}}": esc(item["h1"]),
                "{{SHORT_TITLE}}": esc(item["short_title"]),
                "{{SUBTITLE}}": esc(item["subtitle"]),
                "{{META_DESCRIPTION}}": esc(item["meta_description"]),
                "{{META_KEYWORDS}}": esc(", ".join(item["keywords"])),
                "{{CANONICAL_URL}}": esc(canonical),
                "{{HREFLANG_TAGS}}": hreflang_tags,
                "{{OG_LOCALE}}": "en_US",
                "{{OG_LOCALE_ALT}}": "ne_NP",
                "{{OG_IMAGE_TAG}}": (
                    f'<meta property="og:image" content="{esc(og_img_url)}">\n'
                    f'  <meta property="og:image:alt" content="{esc(cat["visual_title"])}">{_og_img_extra}'
                    if og_img_url
                    else ""
                ),
                "{{TWITTER_IMAGE_TAG}}": (
                    f'<meta name="twitter:image" content="{esc(og_img_url)}">'
                    if og_img_url
                    else ""
                ),
                "{{JSON_LD}}": build_json_ld(item, cat, canonical, og_img_url),
                "{{ROOT}}": root,
                "{{FAVICON_VER}}": FAVICON_VER,
                "{{ICO_VER}}": ICO_VER,
                "{{CSS_VER}}": css_ver,
                "{{CFG_VER}}": cfg_ver,
                "{{JS_VER}}": js_ver,
                "{{NEPALI_LINK}}": ne_link,
                "{{SERVICE_FILE}}": esc(cat["service_file"]),
                "{{SERVICE_NAME}}": esc(cat["service_name"]),
                "{{SERVICE_ID}}": str(cat["service_id"]),
                "{{CATEGORY_LABEL}}": esc(cat["label"]),
                "{{SEVERITY_LABEL}}": esc(sev_label),
                "{{SEVERITY_BADGE_CLASS}}": esc(sev_badge),
                "{{SERVICE_MODE}}": esc(item.get("service_mode", cat["service_mode"])),
                "{{WHATSAPP_URL}}": esc(wa_url),
                "{{SAFETY_BANNER}}": build_safety_banner(item),
                "{{VISUAL_CARD}}": build_visual_card(cat, root),
                "{{VOICE_QA_HTML}}": build_voice_qa(item, cat),
                "{{OVERVIEW}}": esc(item["overview"]),
                "{{SYMPTOMS_HTML}}": "\n".join(f"              <li>{esc(s)}</li>" for s in item["symptoms"]),
                "{{CAUSES_HTML}}": "\n".join(f"              <li>{esc(c)}</li>" for c in item["causes"]),
                "{{DIAGNOSTIC_TABLE_HTML}}": build_diagnostic_table(item.get("diagnostic_table")),
                "{{DIY_DO_HTML}}": "\n".join(f"                  <li>{esc(d)}</li>" for d in item["diy_do"]),
                "{{DIY_DONT_HTML}}": "\n".join(f"                  <li>{esc(d)}</li>" for d in item["diy_dont"]),
                "{{REPAIR_STEPS_HTML}}": "\n".join(f"              <li>{esc(s)}</li>" for s in item["repair_steps"]),
                "{{PARTS_HTML}}": "\n".join(f'              <span class="pill">{esc(p)}</span>' for p in item["parts"]),
                "{{BRANDS_LINE}}": esc(item.get("brands", cat["brands"])),
                "{{ESTIMATE_NOTE}}": esc(item.get("estimate_note", cat["estimate_note"])),
                "{{PREVENTION_HTML}}": "\n".join(f"              <li>{esc(p)}</li>" for p in item["prevention"]),
                "{{FAQS_HTML}}": build_faqs_html(enrich_faqs(item)),
                "{{RELATED_HTML}}": related_html,
                "{{AREAS_HTML}}": areas_html,
            }

            output = template
            for placeholder, value in replacements.items():
                output = output.replace(placeholder, value)

            if "{{" in output:
                raise ValueError(f"Unreplaced template token in {rel_path}")

            (out_dir / f"{slug}.html").write_text(output, encoding="utf-8")
            written += 1

    print(f"Generated {written} problem pages across {len(by_cat)} categories.")
    return written


CATEGORIES_NE = {
    "gas-stove": {
        "label": "ग्यास चुलो र हब",
        "service_name": "ग्यास चुलो र हब मर्मत",
        "service_file": "gas-stove-hob-repair-kathmandu.html",
        "service_mode": "घरमै मर्मत र लिक परीक्षण",
        "brands": "CG, Elica, Faber, Glen, Prestige, Sunflame, Hindware, Baltra, Bosch र स्थानीय LPG हबहरू",
        "estimate_note": "स्पष्ट इन्स्पेक्सन चार्जमा बर्नर प्रेसर, नोजल, भल्भ र लिक जाँच समावेश हुन्छ। ब्रास बर्नर, कपर पाइप, थर्मोकपल वा ग्लास टप फेर्नुपर्दा पहिले नै खर्च जानकारी दिइन्छ।",
        "img_name": "gas-stove-hob-repair-kathmandu.jpg",
        "visual_title": "घरमै ग्यास चुलो र हब मर्मत सेवा",
    },
    "cooking-range": {
        "label": "कुकिङ रेन्ज र ओभन",
        "service_name": "कुकिङ रेन्ज मर्मत",
        "service_file": "cooking-range-repair-kathmandu.html",
        "service_mode": "घरमै ओभन र हब सेवा",
        "brands": "Beko, Ariston, Elba, LG, Whirlpool, CG, Bajaj, Bosch र विदेशी कुकिङ रेन्जहरू",
        "estimate_note": "इन्स्पेक्सनमा थर्मोस्ट्याट, माथिल्लो/तल्लो बर्नर, थर्मोकपल, इग्निटर, हिन्ज र रबर गास्केट जाँच समावेश हुन्छ। पार्ट्सको मूल्य काम गर्नुअघि नै बताइन्छ।",
        "img_name": "cooking-range-repair-kathmandu.jpg",
        "visual_title": "फ्रिस्ट्यान्डिङ र इन-बिल्ट कुकिङ रेन्ज मर्मत",
    },
    "commercial-chulo": {
        "label": "कमर्शियल चुलो",
        "service_name": "होटल र कमर्शियल चुलो मर्मत",
        "service_file": "hotel-commercial-chulo-repair-kathmandu.html",
        "service_mode": "होटल र रेस्टुरेन्ट साइटमै सेवा",
        "brands": "चाइनिज वोक जेट रेन्ज, इन्डियन भट्टी चुलो, कन्टिनेन्टल रेन्ज, मम स्टिमर र GI/कपर म्यानिफोल्ड",
        "estimate_note": "कमर्शियल भिजिटमा बर्नर फ्लो, हाई-प्रेसर रेगुलेटर, ब्रास भल्भ र पाइपलाइन लिक जाँच समावेश हुन्छ। बिहान वा अफ-पिक समयमा प्राथमिकताका साथ सेवा उपलब्ध छ।",
        "img_name": "commercial-chulo-repair-kathmandu.jpg",
        "visual_title": "होटल, क्याफे र रेस्टुरेन्ट ग्यास लाइन सेवा",
    },
    "ac": {
        "label": "एयर कन्डिसनर (AC)",
        "service_name": "AC मर्मत र सर्भिसिङ",
        "service_file": "ac-repair-kathmandu.html",
        "service_mode": "घरमै AC जाँच र सर्भिस",
        "brands": "LG, Samsung, Midea, Himstar, CG, Whirlpool, Daikin, Hitachi, Gree, Voltas र Carrier",
        "estimate_note": "इन्स्पेक्सनमा कुलिङ जाँच, ड्रेनेज, क्यापासिटर/PCB परीक्षण र ग्यास प्रेसर समावेश हुन्छ। जेट-पम्प सर्भिस वा ग्यास रिफिलको खर्च पहिले नै स्पष्ट गरिन्छ।",
        "img_name": "ac-repair-kathmandu.jpg",
        "visual_title": "स्प्लिट र इन्भर्टर AC मर्मत विशेषज्ञ",
    },
    "washing-machine": {
        "label": "वासिङ मेसिन",
        "service_name": "वासिङ मेसिन मर्मत",
        "service_file": "washing-machine-repair-kathmandu.html",
        "service_mode": "घरमै मेकानिकल र PCB मर्मत",
        "brands": "LG, Samsung, Whirlpool, IFB, CG, Himstar, Midea, Bosch, Videocon र Haier",
        "estimate_note": "फ्रन्ट-लोड, टप-लोड र सेमी-अटोमेटिक वासिङ मेसिन घरमै जाँचिन्छ। ड्रेन पम्प, भल्भ, बेल्ट, डोर लक, बेरिङ वा PCB को खर्च पहिले नै स्पष्ट जानकारी दिइन्छ।",
        "img_name": "washing-machine-repair-kathmandu.jpg",
        "visual_title": "फ्रन्ट-लोड र टप-लोड वासिङ मेसिन मर्मत",
    },
    "fridge": {
        "label": "फ्रिज र रेफ्रिजिरेटर",
        "service_name": "फ्रिज मर्मत",
        "service_file": "refrigerator-fridge-repair-kathmandu.html",
        "service_mode": "घरमै कुलिङ र ग्यास मर्मत",
        "brands": "LG, Samsung, Whirlpool, CG, Himstar, Midea, Haier, Godrej, Hitachi र Bosch",
        "estimate_note": "सिङ्गल-डोर, डबल-डोर फ्रस्ट-फ्री, साइड-बाइ-साइड र इन्भर्टर फ्रिजको एयरफ्लो, डिफ्रोस्ट, रिले/ओभरलोड र ग्यास प्रेसर जाँच गरेर मात्र खर्च बताइन्छ।",
        "img_name": "fridge-repair-kathmandu.jpg",
        "visual_title": "सिङ्गल, डबल-डोर र इन्भर्टर फ्रिज सेवा",
    },
    "gas-geyser": {
        "label": "ग्यास गिजर",
        "service_name": "ग्यास गिजर मर्मत",
        "service_file": "gas-geyser-repair-kathmandu.html",
        "service_mode": "घरमै सुरक्षा र हिटिङ मर्मत",
        "brands": "Baltra, CG, Himstar, Bajaj, Racold, Yasuda, Kenstar र 6L/10L/12L LPG गिजरहरू",
        "estimate_note": "ग्यास गिजर भिजिटमा फ्लेम जाँच, ब्याट्री/इग्निसन, वाटर फ्लो सेन्सर र ग्यास पाइप लिक जाँच समावेश हुन्छ। कपर कोइल मर्मतको मूल्य पहिले नै बताइन्छ।",
        "img_name": "gas-geyser-repair-kathmandu.jpg",
        "visual_title": "सुरक्षित इन्स्ट्यान्ट ग्यास गिजर सेवा",
    },
    "gas-heater": {
        "label": "ग्यास हिटर",
        "service_name": "ग्यास हिटर मर्मत",
        "service_file": "gas-heater-repair-kathmandu.html",
        "service_mode": "घरमै जाडो हिटर सेवा",
        "brands": "Baltra, CG, Yasuda, Himstar, Delonghi, Rinnai र ३-प्यानल LPG रूम हिटरहरू",
        "estimate_note": "रूम ग्यास हिटर सेवामा पाइजियो स्पार्क, पाइलट जेट, थर्मोकपल, ODS सेन्सर, सिरामिक प्लेट र होज लिक जाँच समावेश हुन्छ।",
        "img_name": "gas-heater-repair-kathmandu.jpg",
        "visual_title": "पोर्टेबल LPG रूम हिटर मर्मत",
    },
    "microwave": {
        "label": "माइक्रोवेभ ओभन",
        "service_name": "माइक्रोवेभ ओभन मर्मत",
        "service_file": "microwave-oven-repair-kathmandu.html",
        "service_mode": "हाई-भोल्टेज सुरक्षित मर्मत",
        "brands": "LG, Samsung, Whirlpool, IFB, CG, Midea, Panasonic, Bajaj र Morphy Richards",
        "estimate_note": "म्याग्नेट्रोन, डायोड, क्यापासिटर र ट्रान्सफर्मर सुरक्षित डिस्चार्जपछि मात्र जाँचिन्छ। माइका सिट, फ्युज वा डोर स्विच प्रायः एकै भिजिटमा बन्छ।",
        "img_name": "microwave-oven-repair-kathmandu.jpg",
        "visual_title": "सोलो, ग्रिल र कन्भेक्सन माइक्रोवेभ सेवा",
    },
    "chimney": {
        "label": "किचन चिम्नी",
        "service_name": "चिम्नी सफाइ र मर्मत",
        "service_file": "chimney-cleaning-repair-kathmandu.html",
        "service_mode": "डिप डिग्रिजिङ र मोटर मर्मत",
        "brands": "Elica, Faber, Glen, Hindware, CG, Kaff, Sunflame र अटो-क्लिन चिम्नीहरू",
        "estimate_note": "शुल्क चिम्नीको साइज (60cm/90cm), फिल्टर प्रकार, डक्ट लम्बाइ र मोटर वा PCB मर्मतको आवश्यकताअनुसार पहिले नै स्पष्ट गरिन्छ।",
        "img_name": "chimney-cleaning-repair-kathmandu.jpg",
        "visual_title": "किचन चिम्नी डिग्रिजिङ र मोटर सेवा",
    },
    "garden-heater": {
        "label": "गार्डेन र प्याटियो हिटर",
        "service_name": "गार्डेन र प्याटियो हिटर मर्मत",
        "service_file": "garden-patio-heater-repair-kathmandu.html",
        "service_mode": "आउटडोर क्याफे र घर सेवा",
        "brands": "क्याफे, रुफटप र बगैंचामा प्रयोग हुने मशरूम र पिरामिड क्वार्ट्ज-ट्युब आउटडोर हिटरहरू",
        "estimate_note": "पाइलट, बर्नर मेस, एन्टी-टिल्ट स्विच, कन्ट्रोल भल्भ, होज/रेगुलेटर र क्वार्ट्ज ग्लास ट्युब मर्मत तथा जडानको स्पष्ट मूल्य पहिले नै बताइन्छ।",
        "img_name": "garden-patio-heater-repair-kathmandu.jpg",
        "visual_title": "आउटडोर रुफटप र क्याफे प्याटियो हिटर मर्मत",
    },
}

SEVERITY_META_NE = {
    "critical": ("अति जरुरी सुरक्षा", "badge-critical"),
    "high": ("उच्च प्राथमिकता", "badge-high"),
    "medium": ("सामान्य मर्मत", "badge-medium"),
    "low": ("नियमित सर्भिस", "badge-low"),
}

AREA_NAMES_NE = {
    "Kathmandu": "काठमाडौं",
    "Thankot": "थानकोट",
    "Balaju": "बालाजु",
    "Bhaktapur": "भक्तपुर",
    "Lalitpur / Patan": "ललितपुर / पाटन",
    "Baneshwor": "बानेश्वर",
    "Kalanki": "कलंकी",
    "Koteshwor": "कोटेश्वर",
    "Maharajgunj": "महाराजगञ्ज",
    "Thamel": "ठमेल",
    "Kirtipur": "कीर्तिपुर",
    "Budhanilkantha": "बूढानीलकण्ठ",
    "Bouddha": "बौद्ध",
    "Imadol": "इमाडोल",
    "Satdobato": "सातदोबाटो",
    "Madhyapur Thimi": "मध्यपुर थिमी",
}


def normalize_faqs(faqs: list) -> list[tuple[str, str]]:
    out = []
    for entry in faqs:
        if isinstance(entry, dict):
            q = entry.get("q") or entry.get("question") or ""
            a = entry.get("a") or entry.get("answer") or ""
        else:
            q, a = entry[0], entry[1]
        out.append((str(q), str(a)))
    return out


def build_voice_qa_ne(item: dict, cat: dict) -> str:
    short = item["short_title"].strip()
    primary_cause = item["causes"][0].strip().rstrip("।.")
    diag_sentence = item["overview"].split("।")[0].split(". ")[0].strip()
    if diag_sentence and not diag_sentence.endswith(("।", ".", "?", "!")):
        diag_sentence += "।"
    safety_line = (
        item["safety_alert"]["body"].strip()
        if item.get("safety_alert") and isinstance(item["safety_alert"], dict)
        else item["diy_do"][0].strip()
    )
    if safety_line and not safety_line.endswith(("।", ".", "!", "?")):
        safety_line += "।"
    q = f"{cat['label']} मा {short} हुँदा के गर्ने?"
    ans = f"{diag_sentence} प्रायः यो {primary_cause} का कारणले हुन्छ। सुरक्षित घरमै मर्मत र जाँचका लागि कल वा WhatsApp: {PHONE_DISPLAY}।"
    return (
        '          <section class="content-box">\n'
        f'            <h2>{esc(q)}</h2>\n'
        f'            <p style="color:var(--ink);font-weight:500;">{esc(ans)}</p>\n'
        '            <div class="alert alert-info" style="margin-bottom:0;">'
        '<span class="alert-icon" aria-hidden="true">✓</span>'
        f'<div><strong>बोलाउनुअघि सुरक्षित जाँच</strong><p>{esc(safety_line)}</p></div></div>\n'
        '          </section>'
    )


def build_safety_banner_ne(item: dict) -> str:
    alert = item.get("safety_alert")
    severity = item.get("severity", "medium")
    if not alert and severity != "critical":
        return ""
    css_class = "alert-critical" if severity == "critical" else "alert-warning"
    heading = alert["title"] if isinstance(alert, dict) else "सुरक्षा पहिले — अति जरुरी समस्या"
    body = alert["body"] if isinstance(alert, dict) else "तुरुन्त उपकरण प्रयोग बन्द गर्नुहोस् र जाँच नभएसम्म ग्यास रेगुलेटर वा MCB बन्द राख्नुहोस्।"
    return (
        f'<div class="alert {css_class}" role="alert">'
        '<span class="alert-icon" aria-hidden="true">⚠</span>'
        f"<div><strong>{esc(heading)}</strong><p>{esc(body)}</p></div></div>"
    )


def build_json_ld_ne(item: dict, cat: dict, canonical: str, og_image_url: str | None) -> str:
    faqs_entities = [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
        for q, a in normalize_faqs(item["faqs"])
    ]
    graph = [
        {
            "@type": "LocalBusiness",
            "@id": f"{SITE_URL}/#business",
            "name": BUSINESS_NAME,
            "alternateName": SITE_CONFIG["alternateNames"],
            "telephone": SITE_CONFIG["schemaTelephone"],
            "email": BUSINESS_EMAIL,
            "url": SITE_URL,
            "address": {
                "@type": "PostalAddress",
                "addressLocality": "Lalitpur",
                "addressRegion": "Bagmati",
                "addressCountry": "NP",
            },
            "sameAs": BUSINESS_SAME_AS,
            "areaServed": VALLEY_NEIGHBORHOODS,
            "serviceType": SITE_CONFIG["serviceTypes"],
            "openingHours": BUSINESS_HOURS,
        },
        {
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "होम", "item": f"{SITE_URL}/ne/index.html"},
                {"@type": "ListItem", "position": 2, "name": cat["service_name"], "item": f"{SITE_URL}/ne/services/{cat['service_file']}"},
                {"@type": "ListItem", "position": 3, "name": item["short_title"], "item": canonical},
            ],
        },
        {
            "@type": "TechArticle",
            "inLanguage": "ne",
            "headline": item["h1"],
            "description": item["meta_description"],
            "mainEntityOfPage": canonical,
            "publisher": {"@id": f"{SITE_URL}/#business"},
            **({"image": og_image_url} if og_image_url else {}),
        },
        {
            "@type": "FAQPage",
            "inLanguage": "ne",
            "mainEntity": faqs_entities,
        },
    ]
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=2)


def generate_problems_ne() -> int:
    if not PROBLEMS_NE_JSON.is_file() or not PROBLEM_TEMPLATE_NE.is_file():
        print("Skipping Nepali problem pages (templates/problems-ne.json not ready yet).")
        return 0
    data = json.loads(PROBLEMS_NE_JSON.read_text(encoding="utf-8"))
    template = PROBLEM_TEMPLATE_NE.read_text(encoding="utf-8")

    by_cat: dict[str, list[dict]] = {}
    seen = set()
    for entry in data:
        key = (entry["category"], entry["slug"])
        if key in seen:
            raise ValueError(f"Duplicate Nepali problem entry: {key}")
        seen.add(key)
        by_cat.setdefault(entry["category"], []).append(entry)

    written = 0
    css_ver = asset_hash("assets/css/style.css")
    cfg_ver = asset_hash("assets/js/config.js")
    js_ver = asset_hash("assets/js/main.js")
    asset_root = "../../../"
    ne_root = "../../"

    for cat_key, items in by_cat.items():
        cat = CATEGORIES_NE[cat_key]
        out_dir = BASE_DIR / "ne" / "problems" / cat_key
        out_dir.mkdir(parents=True, exist_ok=True)
        img_exists = (BASE_DIR / "assets" / "images" / cat["img_name"]).is_file()
        og_img_url = f"{SITE_URL}/assets/images/{cat['img_name']}" if img_exists else None

        for idx, item in enumerate(items):
            slug = item["slug"]
            en_rel = f"problems/{cat_key}/{slug}.html"
            en_canonical = f"{SITE_URL}/{en_rel}"
            canonical = f"{SITE_URL}/ne/{en_rel}"
            en_link = f"{asset_root}{en_rel}"
            sev_key = item.get("severity", "medium")
            sev_label, sev_badge = SEVERITY_META_NE[sev_key]
            wa_text = f"नमस्ते {SITE_CONFIG['alternateNames'][0]}, मलाई काठमाडौं उपत्यकामा {item['short_title']} ({cat['label']}) को लागि मद्दत चाहियो।"
            wa_url = f"https://wa.me/{WHATSAPP_NUMBER}?text={quote(wa_text)}"

            related_pool = [items[(idx + offset) % len(items)] for offset in range(1, min(len(items), 5))]
            related_html = "\n".join(
                f'              <a class="problem-card sev-{esc(r.get("severity", "medium"))}" href="{esc(r["slug"])}.html">'
                f'<strong>{esc(r["short_title"])}</strong>'
                f'<span>{esc(r.get("roman_hint", cat["label"]))}</span></a>'
                for r in related_pool
            )
            areas_html = "\n".join(
                f'              <a class="pill" href="{ne_root}areas/{esc(a_file)}">{esc(AREA_NAMES_NE.get(a_name, a_name))}</a>'
                for a_name, a_file in AREAS
            )
            hreflang_tags = (
                f'<link rel="alternate" hreflang="en" href="{esc(en_canonical)}">\n'
                f'  <link rel="alternate" hreflang="ne" href="{esc(canonical)}">\n'
                f'  <link rel="alternate" hreflang="x-default" href="{esc(en_canonical)}">'
            )
            faq_pairs = normalize_faqs(item["faqs"])
            faqs_html = "\n".join(
                '              <div class="faq-item">\n'
                f'                <button class="faq-question" type="button" aria-expanded="false"><span>{esc(q)}</span><span class="faq-chevron" aria-hidden="true">+</span></button>\n'
                f'                <div class="faq-answer"><p>{esc(a)}</p></div>\n'
                "              </div>"
                for q, a in faq_pairs
            )

            _img_dims = {
                "ac-repair-kathmandu.jpg": (1024, 559),
                "chimney-cleaning-repair-kathmandu.jpg": (1024, 559),
                "commercial-chulo-repair-kathmandu.jpg": (1024, 646),
                "cooking-range-repair-kathmandu.jpg": (1024, 646),
                "cooktop-repair-kathmandu.jpg": (1024, 720),
                "fridge-repair-kathmandu.jpg": (1024, 559),
                "garden-patio-heater-repair-kathmandu.jpg": (1024, 559),
                "gas-geyser-repair-kathmandu.jpg": (1024, 559),
                "gas-heater-repair-kathmandu.jpg": (1024, 559),
                "gas-hob-repair-kathmandu.jpg": (1024, 559),
                "gas-stove-hob-repair-kathmandu.jpg": (1024, 559),
                "inbuilt-chulha-repair-kathmandu.jpg": (1024, 722),
                "microwave-oven-repair-kathmandu.jpg": (1024, 559),
                "washing-machine-repair-kathmandu.jpg": (1024, 825),
            }
            _dim = _img_dims.get(cat["img_name"]) if og_img_url else None
            _og_img_extra = (
                f'\n  <meta property="og:image:width" content="{_dim[0]}">'
                f'\n  <meta property="og:image:height" content="{_dim[1]}">'
                f'\n  <meta property="og:image:type" content="image/jpeg">'
            ) if _dim else ""
            replacements = {
                "{{TITLE}}": esc(page_title(item["title"], nepali=True)),
                "{{BRAND_NAME}}": esc(NEPALI_BUSINESS_NAME),
                "{{SITE_NAME}}": esc(BUSINESS_NAME),
                "{{H1}}": esc(item["h1"]),
                "{{SHORT_TITLE}}": esc(item["short_title"]),
                "{{SUBTITLE}}": esc(item["subtitle"]),
                "{{META_DESCRIPTION}}": esc(item["meta_description"]),
                "{{META_KEYWORDS}}": esc(", ".join(item["keywords"])),
                "{{CANONICAL_URL}}": esc(canonical),
                "{{HREFLANG_TAGS}}": hreflang_tags,
                "{{OG_LOCALE}}": "ne_NP",
                "{{OG_LOCALE_ALT}}": "en_US",
                "{{OG_IMAGE_TAG}}": (
                    f'<meta property="og:image" content="{esc(og_img_url)}">\n'
                    f'  <meta property="og:image:alt" content="{esc(cat["visual_title"])}">{_og_img_extra}'
                    if og_img_url
                    else ""
                ),
                "{{TWITTER_IMAGE_TAG}}": (
                    f'<meta name="twitter:image" content="{esc(og_img_url)}">'
                    if og_img_url
                    else ""
                ),
                "{{JSON_LD}}": build_json_ld_ne(item, cat, canonical, og_img_url),
                "{{ASSET_ROOT}}": asset_root,
                "{{NE_ROOT}}": ne_root,
                "{{ENGLISH_LINK}}": en_link,
                "{{FAVICON_VER}}": FAVICON_VER,
                "{{ICO_VER}}": ICO_VER,
                "{{CSS_VER}}": css_ver,
                "{{CFG_VER}}": cfg_ver,
                "{{JS_VER}}": js_ver,
                "{{SERVICE_FILE}}": esc(cat["service_file"]),
                "{{SERVICE_NAME}}": esc(cat["service_name"]),
                "{{CATEGORY_LABEL}}": esc(cat["label"]),
                "{{SEVERITY_LABEL}}": esc(sev_label),
                "{{SEVERITY_BADGE_CLASS}}": esc(sev_badge),
                "{{SERVICE_MODE}}": esc(item.get("service_mode", cat["service_mode"])),
                "{{WHATSAPP_URL}}": esc(wa_url),
                "{{SAFETY_BANNER}}": build_safety_banner_ne(item),
                "{{VISUAL_CARD}}": build_visual_card(cat, asset_root),
                "{{VOICE_QA_HTML}}": build_voice_qa_ne(item, cat),
                "{{OVERVIEW}}": esc(item["overview"]),
                "{{SYMPTOMS_HTML}}": "\n".join(f"              <li>{esc(s)}</li>" for s in item["symptoms"]),
                "{{CAUSES_HTML}}": "\n".join(f"              <li>{esc(c)}</li>" for c in item["causes"]),
                "{{DIAGNOSTIC_TABLE_HTML}}": build_diagnostic_table(item.get("diagnostic_table")),
                "{{DIY_DO_HTML}}": "\n".join(f"                  <li>{esc(d)}</li>" for d in item["diy_do"]),
                "{{DIY_DONT_HTML}}": "\n".join(f"                  <li>{esc(d)}</li>" for d in item["diy_dont"]),
                "{{REPAIR_STEPS_HTML}}": "\n".join(f"              <li>{esc(s)}</li>" for s in item["repair_steps"]),
                "{{PARTS_HTML}}": "\n".join(f'              <span class="pill">{esc(p)}</span>' for p in item["parts"]),
                "{{BRANDS_LINE}}": esc(item.get("brands", cat["brands"])),
                "{{ESTIMATE_NOTE}}": esc(item.get("estimate_note", cat["estimate_note"])),
                "{{PREVENTION_HTML}}": "\n".join(f"              <li>{esc(p)}</li>" for p in item["prevention"]),
                "{{FAQS_HTML}}": faqs_html,
                "{{RELATED_HTML}}": related_html,
                "{{AREAS_HTML}}": areas_html,
            }

            output = template
            for placeholder, value in replacements.items():
                output = output.replace(placeholder, value)

            if "{{" in output:
                raise ValueError(f"Unreplaced template token in ne/{en_rel}")

            (out_dir / f"{slug}.html").write_text(output, encoding="utf-8")
            written += 1

    print(f"Generated {written} Nepali problem pages across {len(by_cat)} categories.")
    return written


def generate_config_js() -> None:
    runtime_cfg = {
        "brand": SITE_CONFIG["brand"],
        "url": SITE_CONFIG["url"],
        "phoneDisplay": SITE_CONFIG["phoneDisplay"],
        "phoneShort": SITE_CONFIG["phoneShort"],
        "phoneHref": SITE_CONFIG["phoneHref"],
        "whatsappNumber": SITE_CONFIG["whatsappNumber"],
        "email": SITE_CONFIG["email"],
        "location": SITE_CONFIG["location"],
        "city": SITE_CONFIG["city"],
        "languages": SITE_CONFIG["languages"],
        "supportOfficer": SITE_CONFIG["supportOfficer"],
        "facebook": SITE_CONFIG["facebook"],
        "instagram": SITE_CONFIG["instagram"],
        "services": [
            {**service, "page": public_path(Path(service["page"]).name) + ".html"}
            for service in SITE_CONFIG["services"]
        ],
    }
    js_path = BASE_DIR / "assets" / "js" / "config.js"
    js_path.write_text(
        "/* Auto-generated from templates/site-config.json by templates/generate.py */\n"
        "window.HOMECARE_CONFIG = "
        + json.dumps(runtime_cfg, ensure_ascii=False, indent=2)
        + ";\n",
        encoding="utf-8",
    )
    print("Generated assets/js/config.js from templates/site-config.json.")


def generate_robots_txt() -> None:
    content = (
        "User-agent: *\n"
        "Allow: /\n"
        "Disallow: /templates/\n\n"
        f"Sitemap: {SITE_URL}/sitemap.xml\n"
    )
    (BASE_DIR / "robots.txt").write_text(content, encoding="utf-8")
    print("Generated robots.txt.")



if __name__ == "__main__":
    generate_config_js()
    generate_problems()
    generate_problems_ne()
    generate_robots_txt()
    flatten()
    prepare_navigation()
    write_sitemap()
