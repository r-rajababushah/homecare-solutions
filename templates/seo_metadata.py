"""Title formatting shared by the problem-page generator and page updates."""
from __future__ import annotations

import re


def page_title(title: str, *, nepali: bool = False) -> str:
    """Keep the page topic first, followed by the local search and phone terms."""
    topic = title.strip()
    if nepali:
        topic = re.sub(r"^काठमाडौं(?:मा| उपत्यकामा)\s+", "", topic)
        topic = re.sub(r"\s+काठमाडौं$", "", topic)
        topic = re.sub(r"\s+समस्याको मर्मत$", " मर्मत", topic)
    else:
        topic = re.sub(r"\s+(?:in\s+)?Kathmandu(?: Valley)?$", "", topic, flags=re.I)
        topic = re.sub(r"\bRepair Repair\b", "Repair", topic, flags=re.I)
        if len(topic) > 40:
            topic = topic.replace("Cooking Range, Hob & Appliance Repair", "Gas & Appliance Repair")
            topic = topic.replace("Appliance & Gas Chulo Repair", "Gas & Appliance Repair")
        if len(topic) > 40:
            topic = re.sub(r"\s+\([^()]*\)", "", topic)
    return f"{topic} | Kathmandu | 9705599988"
