"""Rebuilds everything that comes from docs/data.json: the page about self-improving AI, the preview tags,
the CSV files, and the second site in dev-site/.

    python tools/build_all.py [video address]
"""
import html, os, re, shutil, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS, DEV = os.path.join(ROOT, "docs"), os.path.join(ROOT, "dev-site")
PAGES, DEVURL = "https://winner10to1.github.io/ai-money-map/", "https://the-ai-money-map.pages.dev/"
run = lambda *a: subprocess.run([sys.executable, os.path.join(ROOT, "tools", a[0]), *a[1:]], check=True)


def share(path, url, image, canonical=None):
    """Adds the tags that give a shared link its title, text and picture."""
    t = open(path, encoding="utf-8").read()
    t = re.sub(r"<!--share-->(.*<!--/share-->)?\n?", "", t, flags=re.S)
    t = re.sub(r'<meta name="claude:search"[^>]*>\n', "", t)
    title = html.unescape(re.search(r"<title>(.*?)</title>", t).group(1))
    text = html.unescape(re.search(r'<meta name="description" content="(.*?)">', t).group(1))
    e = lambda s: html.escape(s, quote=True)
    tags = "<!--share-->" + "".join(f'<meta property="og:{k}" content="{e(v)}">' for k, v in [("type", "website"), ("title", title), ("description", text), ("url", url), ("image", image), ("image:width", "1200"), ("image:height", "630")]) + f'<meta name="twitter:card" content="summary_large_image"><link rel="canonical" href="{e(canonical or url)}"><!--/share-->\n'
    mark = '<meta name="viewport" content="width=device-width,initial-scale=1">\n'
    assert t.count(mark) == 1, path
    open(path, "w", encoding="utf-8", newline="\n").write(t.replace(mark, mark + tags))


run("build_rsi.py", DOCS)
share(os.path.join(DOCS, "index.html"), PAGES, PAGES + "share.jpg")
share(os.path.join(DOCS, "rsi", "index.html"), PAGES + "rsi/", PAGES + "rsi/share.jpg")
run("export_csv.py")
run("build_dev_site.py", DOCS, DEV, *sys.argv[1:2])
share(os.path.join(DEV, "index.html"), DEVURL, DEVURL + "img/share.jpg")
for d in ("map", "rsi"):
    shutil.rmtree(os.path.join(DEV, d), ignore_errors=True)
shutil.copytree(DOCS, os.path.join(DEV, "map"), ignore=shutil.ignore_patterns(".nojekyll", "*.mp4"))
share(os.path.join(DEV, "map", "index.html"), DEVURL + "map/", DEVURL + "map/share.jpg", PAGES)
shutil.copytree(os.path.join(DOCS, "rsi"), os.path.join(DEV, "rsi"))
p = os.path.join(DEV, "rsi", "index.html")
t = open(p, encoding="utf-8").read().replace('href="../', 'href="../map/')
open(p, "w", encoding="utf-8", newline="\n").write(t)
share(p, DEVURL + "rsi/", DEVURL + "rsi/share.jpg", PAGES + "rsi/")
print("Built docs/, data/ and dev-site/. Now run tools/check_data.py")
