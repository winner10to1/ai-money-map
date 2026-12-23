"""Checks docs/data.json and the two pages: structure, missing sources, trails, wording.

    python tools/check_data.py
"""
import collections, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
read = lambda *p: open(os.path.join(ROOT, "docs", *p), encoding="utf-8").read()
d, page, rsi = json.loads(read("data.json")), read("index.html"), read("rsi", "index.html")
cards, strings = d["nodes"], d["edges"]
ids, bad = {n["id"] for n in cards}, collections.defaultdict(list)

KINDS = "equity purchase debt grant pay control ownership politics policy partner role".split()
STATUS = "confirmed reported announced disputed".split()
REGIONS = "US China Taiwan Korea Japan Europe Gulf Asia Other".split()

if len(ids) != len(cards):
    bad["structure"].append("two cards share an id")
seen = set()
for e in strings:
    name = f"{e['from']} > {e['to']}"
    if e["from"] not in ids or e["to"] not in ids or e["from"] == e["to"]:
        bad["structure"].append(name)
    if e["kind"] not in KINDS or e["status"] not in STATUS or e.get("m") not in (None, "due", "plan", "cap", "held", "off"):
        bad["structure"].append(name + " has an unknown kind, status or state")
    if not str(e.get("s", "")).startswith("http"):
        bad["no source"].append(name)
    if e.get("amount_usd_b") is not None and not 0 < e["amount_usd_b"] < 2000:
        bad["amount"].append(name)
    if not re.match(r"^\d{4}(-\d\d(-\d\d)?)?$", str(e.get("date", ""))):
        bad["date"].append(name)
    key = (e["from"], e["to"], e["kind"], e["label"])
    if key in seen:
        bad["duplicate string"].append(name)
    seen.add(key)

joined = collections.Counter([e["from"] for e in strings] + [e["to"] for e in strings])
for n in cards:
    if not n.get("facts"):
        bad["card without facts"].append(n["id"])
    if not joined[n["id"]]:
        bad["card without strings"].append(n["id"])
    if n["region"] not in REGIONS:
        bad["structure"].append(n["id"] + " has an unknown region")
    for f in n["facts"]:
        if not str(f.get("s", "")).startswith("http") or f["status"] not in STATUS:
            bad["no source"].append(n["id"])

pairs = {frozenset((e["from"], e["to"])) for e in strings}
for t in d["trails"]:
    stops = [s["id"] for s in t["steps"]]
    for a, b in zip(stops, stops[1:]):
        if frozenset((a, b)) not in pairs:
            bad["trail step without a string"].append(f"{t['name']}: {a} > {b}")
for h in d["history"]:
    for i in h["ids"]:
        if i not in ids:
            bad["history entry links to a missing card"].append(f"{h['when']}: {i}")

plain = lambda h: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r"(?s)<(script|style).*?</\1>", " ", h)))
texts = [("card " + n["id"], x) for n in cards for x in [n["name"], n["role"], n["headline"]] + [f["t"] for f in n["facts"]] if x]
texts += [(f"string {e['from']} > {e['to']}", x) for e in strings for x in (e["label"], e.get("amount_note")) if x]
texts += [("trail " + t["name"], s["t"]) for t in d["trails"] for s in t["steps"]]
texts += [("history " + h["when"], h["title"] + " " + h["t"]) for h in d["history"]]
texts += [("notes", plain(d["notes"])), ("page", plain(page)), ("rsi", plain(rsi))]
WORDS = {
    "gendered pronoun": r"\b(he|she|his|her|hers|him|himself|herself|Mr|Mrs|Ms)\b",
    "html inside text": r"</?[a-z][^>]*>",
    "placeholder": r"(?i)\b(TODO|TBD|lorem|undefined)\b|\[object",
    "odd punctuation": r" ,|\(\)|\.\.(?!\.)|  ",
}
for where, x in texts:
    for k, rx in WORDS.items():
        for m in re.finditer(rx, x):
            bad[k].append(f"{where}: …{x[max(0, m.start() - 40):m.end() + 40]}…")

facts = [f for n in cards for f in n["facts"]]
print(len(cards), "cards,", len(strings), "strings,", len(facts), "facts,", len(d["trails"]), "trails,", len(d["history"]), "history entries,", len({e["s"] for e in strings} | {f["s"] for f in facts}), "different sources")
for k, v in bad.items():
    print("\n" + k, len(v))
    print("\n".join("  " + x[:220] for x in v[:20]))
if not bad:
    print("Nothing wrong found.")
sys.exit(bool(bad))
