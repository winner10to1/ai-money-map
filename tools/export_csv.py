"""Writes the CSV files in data/ from docs/data.json: cards, facts, strings, headcounts and history.

    python tools/export_csv.py
"""
import csv, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = json.load(open(os.path.join(ROOT, "docs", "data.json"), encoding="utf-8"))
name = {n["id"]: n["name"] for n in d["nodes"]}
STATE = {None: "paid, held or in force", "due": "promised, not all paid", "plan": "planned, may change", "cap": "a maximum, may never be paid", "held": "value of shares, not cash", "off": "called off"}


def write(file, head, rows):
    with open(os.path.join(ROOT, "data", file), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(head)
        w.writerows(rows)
    print(file, "written")


write("cards.csv", ["id", "name", "type", "region", "role", "headline", "as_of"],
      [[n["id"], n["name"], n["type"], n["region"], n["role"], n["headline"], n.get("asof")] for n in d["nodes"]])
write("facts.csv", ["card_id", "card", "fact", "status", "source"],
      [[n["id"], n["name"], f["t"], f["status"], f["s"]] for n in d["nodes"] for f in n["facts"]])
write("strings.csv", ["from_id", "from", "to_id", "to", "kind", "label", "usd_billion", "note", "date", "status", "money", "source"],
      [[e["from"], name[e["from"]], e["to"], name[e["to"]], e["kind"], e["label"], e.get("amount_usd_b"), e.get("amount_note"), e["date"], e["status"], STATE[e.get("m")], e["s"]] for e in d["edges"]])
HEDGE = {"~": "about", "+": "more than", "<": "fewer than"}
write("headcounts.csv", ["card_id", "card", "people", "hedge", "what_is_counted", "date", "status", "note", "part_of", "source"],
      [[n["id"], n["name"], p.get("n"), HEDGE.get(p.get("q")), p.get("w"), p.get("d"), p.get("st"), p.get("k") or p.get("no"), p.get("in"), p.get("s")] for n in d["nodes"] for p in [n.get("ppl")] if p])
write("history.csv", ["era", "when", "title", "amount", "text", "status", "sources"],
      [[h["era"], h["when"], h["title"], h["amt"], h["t"], h["status"], " ".join(h["s"])] for h in d["history"]])
