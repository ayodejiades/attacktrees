"""Turn model text into a list of attack-vector items."""
import json
import re

_NUM = re.compile(r"^\s*(?:[-*•]\s*)?\(?(\d{1,3})[.)]\s+(.*\S)\s*$")
_LEAF = re.compile(r"LEAF\s*:\s*(.*\S)", re.IGNORECASE)
_MD = re.compile(r"[*_`#]+")


def clean(text):
    text = _MD.sub("", text).strip()
    return re.sub(r"\s+", " ", text)


def numbered(text, cap=None):
    """Lines of the form '12. text'. Returns [(number, text)]."""
    out = []
    for line in text.splitlines():
        m = _NUM.match(line)
        if m:
            item = clean(m.group(2))
            if len(item) >= 4:
                out.append((int(m.group(1)), item))
    return out[:cap] if cap else out


def leaves(text, cap=None):
    out = []
    for line in text.splitlines():
        m = _LEAF.search(line)
        if m:
            item = clean(m.group(1))
            if len(item) >= 4:
                out.append(item)
    return out[:cap] if cap else out


def stride_scenarios(text):
    """Scenario strings from STRIDE-GPT's JSON; regex fallback when the JSON is malformed."""
    start, end = text.find("{"), text.rfind("}")
    if start != -1 and end > start:
        try:
            obj = json.loads(text[start:end + 1])
            rows = obj.get("threat_model", [])
            got = [clean(str(r.get("Scenario", ""))) for r in rows if isinstance(r, dict)]
            got = [g for g in got if len(g) >= 4]
            if got:
                return got, "json"
        except (ValueError, AttributeError):
            pass
    got = [clean(m) for m in re.findall(r'"Scenario"\s*:\s*"((?:[^"\\]|\\.)*)"', text)]
    return [g for g in got if len(g) >= 4], "regex"


def dedupe(items):
    seen, out = set(), []
    for it in items:
        key = re.sub(r"[^a-z0-9 ]", "", it.lower()).strip()
        if key and key not in seen:
            seen.add(key)
            out.append(it)
    return out
