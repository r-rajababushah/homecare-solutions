#!/usr/bin/env python3
"""Generate all 160 problem pages and sitemap.xml for HomeCare Solutions.

Usage:
    python3 templates/generate.py
"""
from __future__ import annotations

import hashlib
import html
import json
from datetime import date
from pathlib import Path
from urllib.parse import quote

BASE_DIR = Path(__file__).resolve().parent.parent
TEMPLATES_DIR = BASE_DIR / "templates"
CONFIG_JSON = TEMPLATES_DIR / "site-config.json"
PROBLEMS_JSON = TEMPLATES_DIR / "problems.json"
PROBLEM_TEMPLATE = TEMPLATES_DIR / "problem-template.html"

SITE_CONFIG = json.loads(CONFIG_JSON.read_text(encoding="utf-8"))
SITE_URL = SITE_CONFIG["url"]
BUSINESS_NAME = SITE_CONFIG["brand"]
PHONE_DISPLAY = SITE_CONFIG["phoneDisplay"]
WHATSAPP_NUMBER = SITE_CONFIG["whatsappNumber"]
BUSINESS_EMAIL = SITE_CONFIG["email"]
BUSINESS_HOURS = SITE_CONFIG["hours"]
BUSINESS_SAME_AS = [SITE_CONFIG["facebook"], SITE_CONFIG["instagram"]]
TODAY = date.today().isoformat()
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
        "nepali_link": "ne/gas-chulo-marmat-kathmandu.html",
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
        "nepali_link": "ne/commercial-hotel-chulo-marmat.html",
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
        "nepali_link": "ne/gas-chulo-marmat-kathmandu.html",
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
        "nepali_link": "ne/gas-chulo-marmat-kathmandu.html",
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
        "nepali_link": "ne/gas-chulo-marmat-kathmandu.html",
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
        "nepali_link": "ne/commercial-hotel-chulo-marmat.html",
        "service_mode": "On-Site Outdoor Cafe & Home Service",
        "brands": "Mushroom & pyramid quartz-tube outdoor patio gas heaters used in cafes, rooftops & gardens",
        "estimate_note": "Ideal for restaurants, rooftops, and homes across Kathmandu Valley. Covers pilot, burner mesh, anti-tilt switch, control valve, hose/regulator, and quartz glass tube replacement.",
        "img_name": "garden-patio-heater-repair-kathmandu.jpg",
        "visual_title": "Outdoor Rooftop & Cafe Patio Heater Repair",
        "visual_sub": "Keep outdoor seating warm safely with pilot, burner mesh, valve & quartz-tube servicing.",
    },
}

AREAS = [(a["name"], a["file"]) for a in SITE_CONFIG["areas"]]

GEO_MIDPOINT = {"@type": "GeoCoordinates", "latitude": 27.7011, "longitude": 85.3440}
SERVICE_AREA_CIRCLE = {
    "@type": "GeoCircle",
    "geoMidpoint": GEO_MIDPOINT,
    "geoRadius": 15000,
}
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


def build_visual_card(cat: dict, root: str) -> str:
    img_path = BASE_DIR / "assets" / "images" / cat["img_name"]
    if img_path.is_file():
        return (
            '<div class="photo-card">'
            f'<img src="{root}assets/images/{esc(cat["img_name"])}" '
            f'alt="{esc(cat["visual_title"])}" width="1200" height="675" loading="eager">'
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
            "@type": "HomeAndConstructionBusiness",
            "@id": f"{SITE_URL}/#business",
            "name": BUSINESS_NAME,
            "telephone": PHONE_DISPLAY,
            "email": BUSINESS_EMAIL,
            "url": f"{SITE_URL}/",
            "address": {
                "@type": "PostalAddress",
                "addressLocality": "Lalitpur",
                "addressRegion": "Bagmati",
                "addressCountry": "NP",
            },
            "sameAs": BUSINESS_SAME_AS,
            "geo": GEO_MIDPOINT,
            "serviceArea": SERVICE_AREA_CIRCLE,
            "areaServed": VALLEY_NEIGHBORHOODS,
            "serviceType": [
                "Cooking Range Repair and Service",
                "Hob Chulo Repair",
                "Cooktop Repair",
                "Cook Top Repair",
                "In-Built Chulha Repair and Fitting",
                "Inbuilt Chula Repair",
                "International Chula Repair",
                "Bideshi Chula Repair",
                "Gas Hob and Cooktop Repair",
                "Gas Pipeline Fitting",
                "Commercial Chulo Repair",
                "AC Repair",
                "Refrigerator Repair",
                "Washing Machine Repair",
                "Gas Geyser Repair",
                "Gas Heater Repair",
                "Microwave Oven Repair",
                "Kitchen Chimney Cleaning and Repair",
                "Garden and Patio Heater Repair",
            ],
            "openingHours": "Mo-Su 07:00-20:00",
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
            "dateModified": TODAY,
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
            sev_key = item.get("severity", "medium")
            sev_label, sev_badge = SEVERITY_META[sev_key]
            root = "../../"

            wa_text = f"Hi HomeCare Solutions, I need help with {item['short_title']} ({cat['label']}) in Kathmandu Valley."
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

            replacements = {
                "{{TITLE}}": esc(item["title"]),
                "{{H1}}": esc(item["h1"]),
                "{{SHORT_TITLE}}": esc(item["short_title"]),
                "{{SUBTITLE}}": esc(item["subtitle"]),
                "{{META_DESCRIPTION}}": esc(item["meta_description"]),
                "{{META_KEYWORDS}}": esc(", ".join(item["keywords"])),
                "{{CANONICAL_URL}}": esc(canonical),
                "{{OG_IMAGE_TAG}}": (
                    f'<meta property="og:image" content="{esc(og_img_url)}">\n'
                    f'  <meta property="og:image:alt" content="{esc(cat["visual_title"])}">'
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
                "{{NEPALI_LINK}}": f"{root}{cat['nepali_link']}",
                "{{SERVICE_FILE}}": esc(cat["service_file"]),
                "{{SERVICE_NAME}}": esc(cat["service_name"]),
                "{{SERVICE_ID}}": str(cat["service_id"]),
                "{{BOOK_URL}}": f"{root}book.html?service_id={cat['service_id']}&service={quote(cat['service_name'])}&issue={quote(item['short_title'])}",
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


def generate_config_js() -> None:
    runtime_cfg = {
        "brand": SITE_CONFIG["brand"],
        "url": SITE_CONFIG["url"],
        "apiUrl": SITE_CONFIG["apiUrl"],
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
        "services": SITE_CONFIG["services"],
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


def generate_sitemap() -> int:
    html_files = sorted(
        p.relative_to(BASE_DIR).as_posix()
        for p in BASE_DIR.rglob("*.html")
        if "templates" not in p.parts and p.name != "404.html"
    )
    entries = []
    for rel in html_files:
        if rel == "index.html":
            loc, priority, changefreq = f"{SITE_URL}/", "1.0", "weekly"
        elif rel == "book.html" or rel.startswith("services/"):
            loc, priority, changefreq = f"{SITE_URL}/{rel}", "0.9", "monthly"
        elif rel.startswith("areas/") or rel.startswith("ne/"):
            loc, priority, changefreq = f"{SITE_URL}/{rel}", "0.8", "monthly"
        else:
            loc, priority, changefreq = f"{SITE_URL}/{rel}", "0.7", "monthly"
        entries.append(
            "  <url>\n"
            f"    <loc>{esc(loc)}</loc>\n"
            f"    <lastmod>{TODAY}</lastmod>\n"
            f"    <changefreq>{changefreq}</changefreq>\n"
            f"    <priority>{priority}</priority>\n"
            "  </url>"
        )
    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(entries)
        + "\n</urlset>\n"
    )
    (BASE_DIR / "sitemap.xml").write_text(xml, encoding="utf-8")
    print(f"Generated sitemap.xml with {len(html_files)} URLs.")
    return len(html_files)


if __name__ == "__main__":
    generate_config_js()
    generate_problems()
    generate_robots_txt()
    generate_sitemap()
