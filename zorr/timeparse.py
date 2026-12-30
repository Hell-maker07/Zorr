import re

WORDS = {w: i for i, w in enumerate(
    "one two three four five six seven eight nine ten eleven twelve".split(), 1)}
MINUTES = {"five": 5, "ten": 10, "quarter": 15, "twenty": 20,
           "twenty five": 25, "half": 30}
NUM = r"(\d{1,2}|" + "|".join(WORDS) + r")"
REL = re.compile(r"\b(half|quarter|twenty[ -]five|twenty|ten|five)"
                 r"\s+(past|to)\s+" + NUM + r"\b")
CLOCK = re.compile(r"\b(\d{1,2})(?::(\d\d))?\s*(a\.?m\b|p\.?m\b)?")

def to_24(hour, text, marker):
    """Return the 24-hour value, or None if AM/PM is unclear."""
    if marker:
        return hour % 12 + (12 if marker.startswith("p") else 0)
    if "morning" in text:
        return hour % 12
    if "afternoon" in text or "evening" in text:
        return hour % 12 + 12
    if "night" in text:                 # also matches "tonight"
        if hour == 12:
            return 0
        return hour if hour <= 4 else hour + 12
    return None

def parse_time(text):
    """Return (hour, minute), or None so the agent can ask."""
    text = text.lower()
    marker = re.search(r"\d\s*(a\.?m\b|p\.?m\b)", text)
    marker = marker.group(1) if marker else None
    rel = REL.search(text)
    if rel:
        offset = MINUTES[rel[1].replace("-", " ")]
        named = WORDS.get(rel[3]) or int(rel[3])
        if not 1 <= named <= 12:
            return None
        hour = to_24(named, text, marker)
        if hour is None:
            return None
        total = hour * 60 + (offset if rel[2] == "past" else -offset)
        return divmod(total % 1440, 60)
    clock = CLOCK.search(text)
    if not clock:
        return None
    named, minute = int(clock[1]), int(clock[2] or 0)
    if named > 23 or minute > 59:
        return None
    if named > 12 or named == 0:
        return (named, minute)
    hour = to_24(named, text, marker)
    return None if hour is None else (hour, minute)
