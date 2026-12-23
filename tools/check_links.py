"""Opens every cited page once and looks for the figures we quote from it.

    python tools/check_links.py [folder for saved pages] [how many links, to try it out]

Needs curl, and pdftotext for PDFs. Text is only searched, never run. Sites that turn scripts away are
listed as refused and are not retried: open those by hand. sec.gov is skipped for the same reason.
A figure that is not found is a reason to look, not proof of a mistake: some notes are our own sums or
currency conversions, and say so.
"""
import collections, hashlib, html, json, os, re, subprocess, sys, tempfile, threading, time, urllib.parse
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] else os.path.join(tempfile.gettempdir(), "ai-money-map-pages")
os.makedirs(OUT, exist_ok=True)
sys.stdout.reconfigure(encoding="utf-8")
SKIP = ("sec.gov", "sec-api.io", "content.spacex.com")

d = json.load(open(os.path.join(ROOT, "docs", "data.json"), encoding="utf-8"))
use = collections.defaultdict(list)
for n in d["nodes"]:
    for f in n["facts"]:
        use[f["s"]].append((n["name"], f["t"]))
for e in d["edges"]:
    use[e["s"]].append((f"{e['from']} > {e['to']}", e["label"] + " " + (e.get("amount_note") or "")))
for h in d["history"]:
    for u in h["s"]:
        use[u].append(("history " + h["when"], h["amt"] + " " + h["t"]))
rsi = open(os.path.join(ROOT, "docs", "rsi", "index.html"), encoding="utf-8").read()
for m in re.finditer(r'<li>((?:(?!<li>).)*?)<small><a href="(http[^"]+)"', rsi, re.S):
    use[html.unescape(m.group(2))].append(("rsi page", re.sub("<[^>]+>", "", m.group(1))))

if len(sys.argv) > 2:
    use = dict(list(use.items())[:int(sys.argv[2])])

locks = collections.defaultdict(threading.Lock)


def text_of(raw, path):
    if raw[:5] == b"%PDF-":
        return subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True).stdout.decode("utf-8", "replace")
    m = re.search(rb'charset=["\']?([\w-]+)', raw[:3000])
    try:
        t = raw.decode(m.group(1).decode() if m else "utf-8", "replace")
    except LookupError:
        t = raw.decode("utf-8", "replace")
    return html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"(?is)<style\b.*?</style>", " ", t)))


def grab(u):
    host = urllib.parse.urlparse(u).netloc.lower().removeprefix("www.")
    if any(host == s or host.endswith("." + s) for s in SKIP):
        return u, "skipped", None
    path = os.path.join(OUT, hashlib.sha1(u.encode()).hexdigest()[:16])
    if not os.path.exists(path + ".meta"):
        with locks[host]:  # one request at a time per site
            r = subprocess.run(["curl", "-sS", "-L", "--compressed", "--max-time", "12", "--max-filesize", "25000000",
                                "-A", "research-reader/1.0", "-o", path, "-w", "%{http_code}", u], capture_output=True, text=True)
            open(path + ".meta", "w", encoding="utf-8").write(r.stdout or "0")
            time.sleep(0.6)
    code = open(path + ".meta", encoding="utf-8").read()
    if code != "200" or not os.path.exists(path):
        return u, {"403": "refused", "404": "MISSING", "410": "MISSING"}.get(code, "failed"), None
    return u, "opened", re.sub(r"\s+", " ", text_of(open(path, "rb").read(), path))


digits = lambda v: v.replace(",", "").replace(".", "").lstrip("0").rstrip("0")
NUM = re.compile(r"\d[\d,]*(?:\.\d+)?")


def figures(s):
    return [m for m in NUM.findall(s) if not re.fullmatch(r"(19|20)\d\d", m) and len(digits(m)) > 1]


def on_page(f, page):
    """258.79B also matches 2,587.9 or 258,790,123: units are ignored, significant digits are not."""
    n = len(f)
    return f in page or any(len(p) > n and (p[:n] == f or str(int(int(p[:n + 1]) / 10 + 0.5)) == f) for p in page)


with ThreadPoolExecutor(24) as ex:
    pages = {u: (state, t) for u, state, t in ex.map(grab, list(use))}
print(len(use), "links:", dict(collections.Counter(s for s, _ in pages.values())))
for u, (s, _) in pages.items():
    if s in ("MISSING", "failed"):
        print(" ", s, u)
checked = missing = 0
for u, claims in use.items():
    t = pages[u][1]
    if not t or len(t) < 1500:
        continue
    page = {digits(x) for x in NUM.findall(t)}
    for who, claim in claims:
        fs = figures(claim)
        gone = [f for f in fs if not on_page(digits(f), page)]
        checked += bool(fs)
        if gone:
            missing += 1
            print(f"  look at: {who}: {', '.join(gone)} not on the page | {claim[:150]} | {u}")
print(checked, "claims with figures were checked;", missing, "have a figure to look at")
