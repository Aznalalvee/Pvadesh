import datetime, html, json, os, re, sys, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
KEY = os.environ["GEMINI_API_KEY"]
SITE = "https://pvadesk.com"
MODEL = "gemini-2.5-flash"

def pick(cfg, today):
    used = {(p["product_id"], p["topic"]) for p in cfg.get("published", [])}
    n = len(cfg["rotation"])
    if cfg.get("last_run_date") and cfg["last_run_date"] != today:
        cfg["current_day_index"] = (cfg.get("current_day_index", 0) + 1) % n
    cfg["last_run_date"] = today
    for step in range(n):
        r = cfg["rotation"][(cfg.get("current_day_index", 0) + step) % n]
        for t in r["topics"]:
            if (r["product_id"], t) not in used:
                return r, t
    sys.exit("All topics published.")

def generate(platform, topic, today):
    prompt = f"""Today is {today}. Write a comprehensive, factual technical guide of about 900 words on "{platform}: {topic}" for people managing their own account and digital workspace. Include exact settings paths, security setup tips, verification rules, and troubleshooting steps. Start with <aside><h2>Quick Summary</h2>...</aside> and include one clean HTML comparison table. Never explain how to bypass verification, evade bans, or buy/sell accounts. Return ONLY clean HTML fragment using h2, h3, p, ul, ol, li, table, thead, tbody, tr, th, td, code, strong, aside (no markdown backticks, no html/body tags)."""
    body = {"contents": [{"parts": [{"text": prompt}]}]}
    req = urllib.request.Request(
        f"https://googleapis.com{MODEL}:generateContent",
        data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json", "x-goog-api-key": KEY},
    )
    with urllib.request.urlopen(req, timeout=240) as res:
        c = json.loads(res.read().decode("utf-8"))["candidates"][0]
    text = "".join(p.get("text", "") for p in c["content"]["parts"])
    text = re.sub(r"^```(?:html)?|```$", "", text.strip()).strip()
    return text

def main():
    cfg_path = ROOT / "rotation_config.json"
    cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
    index_path = ROOT / "index.html"
    index = index_path.read_text(encoding="utf-8")
    today = datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    r, topic = pick(cfg, today)
    article = generate(r["platform"], topic, today)
    title = f"{r['platform']}: {topic}"
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    e = html.escape
    page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)} | Pvadesk.com</title>
<meta name="description" content="Technical troubleshooting guide: {e(title)}.">
<link rel="canonical" href="{SITE}/blog/{slug}">
<style>:root{{color-scheme:light dark}}body{{font:1.05rem/1.65 system-ui;max-width:44rem;margin:auto;padding:1.5rem}}
table{{display:block;overflow-x:auto;border-collapse:collapse;margin:1rem 0}}td,th{{border:1px solid #888;padding:.5rem}}aside{{border:1px solid #888;padding:1rem;border-radius:8px;margin-bottom:1.5rem}}</style>
</head><body><p><a href="/">&larr; Back to Pvadesk.com</a></p><h1>{e(title)}</h1>{article}
<hr><p>Need setup or workspace assistance? Visit <a href="/">Pvadesk.com</a>.</p></body></html>"""

    blog_dir = ROOT / "blog"
    blog_dir.mkdir(exist_ok=True)
    (blog_dir / f"{slug}.html").write_text(page, encoding="utf-8")

    cfg.setdefault("published", []).append({"product_id": r["product_id"], "topic": topic, "slug": slug, "date": today})
    cfg_path.write_text(json.dumps(cfg, indent=2), encoding="utf-8")

    sm_path = ROOT / "sitemap.xml"
    if sm_path.exists():
        sm = sm_path.read_text(encoding="utf-8")
        entry = f"  <url><loc>{SITE}/blog/{slug}</loc><lastmod>{today}</lastmod></url>\n</urlset>"
        if f"/blog/{slug}" not in sm:
            sm_path.write_text(sm.replace("</urlset>", entry), encoding="utf-8")

    print(f"Published: /blog/{slug}.html")

if __name__ == "__main__":
    main()
