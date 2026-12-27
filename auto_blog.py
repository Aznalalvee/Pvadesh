import datetime, html, json, os, re, sys, urllib.request
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent
KEY = os.environ["GEMINI_API_KEY"]
SITE = "https://pvadesk.com"
MODEL = os.environ.get("GEMINI_MODEL") or "gemini-2.5-flash"
TAGS = {"h2","h3","p","ul","ol","li","table","thead","tbody","tr","th","td","code","pre","strong","em","aside"}

class Clean(HTMLParser):
    """Keeps only plain structural tags, with no attributes."""
    def __init__(self):
        super().__init__(); self.out=[]; self.skip=0
    def handle_starttag(self, t, a):
        if t in ("script","style"): self.skip+=1
        elif t in TAGS: self.out.append(f"<{t}>")
    def handle_endtag(self, t):
        if t in ("script","style"): self.skip-=1
        elif t in TAGS: self.out.append(f"</{t}>")
    def handle_data(self, d):
        if not self.skip: self.out.append(html.escape(d, quote=False))

def pick(cfg, today):
    used = {(p["product_id"], p["topic"]) for p in cfg["published"]}
    n = len(cfg["rotation"])
    if cfg["last_run_date"] and cfg["last_run_date"] != today:
        cfg["current_day_index"] = (cfg["current_day_index"] + 1) % n
    cfg["last_run_date"] = today
    for step in range(n):
        r = cfg["rotation"][(cfg["current_day_index"] + step) % n]
        for t in r["topics"]:
            if (r["product_id"], t) not in used:
                return r, t
    sys.exit("All topics published. Add new ones to rotation_config.json.")

def generate(platform, topic, today):
    prompt = f"""Today is {today}. Write a technical guide of about 1,000 words on "{platform}: {topic}"
for people managing their OWN account. Use Google Search and rely on official documentation.
Include exact settings paths, API limits and account age or verification requirements only where
a source states them; otherwise say it is not published. Cover security setup.
Start with <aside><h2>Quick summary</h2>...</aside> and include one comparison table.
Never explain how to bypass verification, evade bans, or buy, sell or bulk-create accounts.
Write original wording. Return only an HTML fragment using h2, h3, p, ul, ol, li, table, tr, th, td, code, aside."""
    body = {"contents":[{"parts":[{"text":prompt}]}], "tools":[{"google_search":{}}]}
    req = urllib.request.Request(
        f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
        data=json.dumps(body).encode(),
        headers={"Content-Type":"application/json", "x-goog-api-key":KEY})
    with urllib.request.urlopen(req, timeout=240) as res:
        c = json.load(res)["candidates"][0]
    if c.get("finishReason") != "STOP": sys.exit("Incomplete response; nothing published.")
    text = "".join(p.get("text","") for p in c["content"]["parts"] if not p.get("thought"))
    cleaner = Clean(); cleaner.feed(re.sub(r"^```(?:html)?|```$", "", text.strip()))
    article = "".join(cleaner.out)
    src = {}
    for g in c.get("groundingMetadata",{}).get("groundingChunks",[]):
        w = g.get("web",{})
        if w.get("uri","").startswith("https://"): src[w["uri"]] = w.get("title","Source")
    words = len(re.sub(r"<[^>]+>"," ",article).split())
    if len(src) < 2 or not 800 <= words <= 1500 or "<table>" not in article:
        sys.exit(f"Quality check failed (words={words}, sources={len(src)}); nothing published.")
    return article, src

def main():
    cfg = json.loads((ROOT/"rotation_config.json").read_text(encoding="utf-8"))
    index = (ROOT/"index.html").read_text(encoding="utf-8")
    today = datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    r, topic = pick(cfg, today)
    article, src = generate(r["platform"], topic, today)
    title = f'{r["platform"]}: {topic}'
    slug = re.sub(r"[^a-z0-9]+","-",title.lower()).strip("-")
    e = html.escape
    sources = "".join(f'<li><a href="{e(u)}" rel="nofollow noopener">{e(t)}</a></li>' for u,t in src.items())
    page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)} | Pvadesk.com</title>
<meta name="description" content="Troubleshooting guide: {e(title)}.">
<link rel="canonical" href="{SITE}/blog/{slug}">
<style>:root{{color-scheme:light dark}}body{{font:1.05rem/1.65 system-ui;max-width:44rem;margin:auto;padding:1rem}}
table{{display:block;overflow-x:auto;border-collapse:collapse}}td,th{{border:1px solid;padding:.4rem}}aside{{border:1px solid;padding:0 1rem}}</style></head><body>
<p><a href="../index.html">Pvadesk.com</a></p><h1>{e(title)}</h1>
<p>AI-generated from web sources on {today}. Not yet reviewed by a person. Confirm settings in official documentation.</p>
{article}<h2>Sources</h2><ul>{sources}</ul>
<p>Want help with your own account? <a href="../index.html#s{r["product_id"]}">See our setup service</a>.</p></body></html>"""
    (ROOT/"blog").mkdir(exist_ok=True)
    (ROOT/"blog"/f"{slug}.html").write_text(page, encoding="utf-8")
    cfg["published"].append(dict(product_id=r["product_id"], topic=topic, title=title, slug=slug, date=today))

    if "<!--AUTO-->" not in index:
        index, n = re.subn(r'(<section id="guides".*?<div class="grid[^"]*">)', r"\1<!--AUTO--><!--/AUTO-->", index, count=1, flags=re.S)
        if not n: sys.exit("Guides section not found in index.html")
    cards = "".join(f'<a class="box p-4 font-semibold" href="blog/{p["slug"]}.html">{e(p["title"])}</a>' for p in cfg["published"][-6:][::-1])
    index = re.sub(r"<!--AUTO-->.*?<!--/AUTO-->", lambda m: f"<!--AUTO-->{cards}<!--/AUTO-->", index, flags=re.S)
    (ROOT/"index.html").write_text(index, encoding="utf-8")

    urls = [(f"{SITE}/", today)] + [(f'{SITE}/blog/{p["slug"]}', p["date"]) for p in cfg["published"]]
    (ROOT/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"<url><loc>{e(u)}</loc><lastmod>{d}</lastmod></url>\n" for u,d in urls) + "</urlset>\n", encoding="utf-8")
    (ROOT/"rotation_config.json").write_text(json.dumps(cfg, indent=2), encoding="utf-8")
    print("Published", slug)

if __name__ == "__main__":
    main()
