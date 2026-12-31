"""Title formatting shared by the problem-page generator and page updates."""
from __future__ import annotations

import re


def page_title(title: str, *, nepali: bool = False) -> str:
    """Keep the page topic first, avoiding duplicate city or phone suffixes."""
    topic = title.strip()
    if nepali:
        topic = re.sub(r"^काठमाडौं(?:मा| उपत्यकामा)\s+", "", topic)
        topic = re.sub(r"\s+काठमाडौं$", "", topic)
        topic = re.sub(r"\s+समस्याको मर्मत$", " मर्मत", topic)
        topic = re.sub(r"\s*\|\s*9705599988\s*$", "", topic)
        if any(k in topic for k in ("काठमाडौं", "भक्तपुर", "ललितपुर", "इमाडोल", "सातदोबाटो", "थिमी", "लगनखेल", "गठ्ठाघर", "सूर्यविनायक")):
            return f"{topic} | 9705599988"
        return f"{topic} | काठमाडौं | 9705599988"
    topic = re.sub(r"\s+(?:in\s+)?Kathmandu(?: Valley)?$", "", topic, flags=re.I)
    topic = re.sub(r"\bRepair Repair\b", "Repair", topic, flags=re.I)
    topic = re.sub(r"\s*\|\s*9705599988\s*$", "", topic)
    if len(topic) > 40:
        topic = topic.replace("Cooking Range, Hob & Appliance Repair", "Gas & Appliance Repair")
        topic = topic.replace("Appliance & Gas Chulo Repair", "Gas & Appliance Repair")
    if len(topic) > 40:
        topic = re.sub(r"\s+\([^()]*\)", "", topic)
    if re.search(r"\b(bhaktapur|lalitpur|patan|imadol|satdobato|thimi|bhaisepati|hattiban|lagankhel|suryabinayak|gatthaghar)\b", topic, re.I):
        return f"{topic} | 9705599988"
    return f"{topic} | Kathmandu | 9705599988"
