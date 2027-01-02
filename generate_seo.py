import os
import re
import shutil

DOMAIN = "https://pvadesk.com"

with open("product.html", "r", encoding="utf-8") as f:
    base_html = f.read()

pattern = re.compile(
    r'"(\d+)":\s*\{\s*id:\s*\1,.*?name:\s*"([^"]+)",.*?h1:\s*"([^"]+)",.*?lead:\s*"([^"]+)".*?price:\s*([\d.]+)',
    re.DOTALL
)

def make_clean_slug(name):
    n = name.lower()
    mapping = [
        ("gmail", "buy-gmail-accounts"),
        ("google voice", "buy-google-voice-accounts"),
        ("instagram", "buy-instagram-accounts"),
        ("twitter", "buy-twitter-x-accounts"),
        ("facebook", "buy-facebook-accounts"),
        ("linkedin", "buy-linkedin-accounts"),
        ("snapchat", "buy-snapchat-accounts"),
        ("edu mail", "buy-edu-mail-accounts"),
        ("yahoo", "buy-yahoo-accounts"),
        ("hotmail", "buy-hotmail-accounts"),
        ("outlook", "buy-outlook-accounts"),
        ("student developer", "buy-github-student-developer-pack"),
        ("github", "buy-github-accounts"),
        ("telegram", "buy-telegram-accounts"),
        ("reddit", "buy-reddit-accounts"),
        ("discord", "buy-discord-accounts"),
        ("apple", "buy-apple-developer-enterprise-accounts"),
        ("shopify", "buy-shopify-accounts"),
        ("airbnb", "buy-airbnb-host-accounts"),
        ("twilio", "buy-twilio-accounts"),
        ("telnyx", "buy-telnyx-accounts"),
        ("indeed", "buy-indeed-employer-accounts"),
    ]
    for key, slug in mapping:
        if key in n:
            return slug
    s = re.sub(r'[^a-z0-9]+', '-', n).strip('-')
    return s if s.startswith("buy-") else "buy-" + s

products = []
for match in pattern.finditer(base_html):
    pid, name, h1, lead, price = match.groups()
    products.append({
        "id": pid,
        "slug": make_clean_slug(name),
        "name": name,
        "h1": h1,
        "desc": lead,
        "price": price
    })

def build_html(p):
    title_tag = f'<title>{p["h1"]} — From ${p["price"]} | Pvadesk.com</title>'
    meta_desc = f'<meta name="description" content="{p["desc"]} Starting at ${p["price"]} with 15–30 min delivery & 7-day replacement guarantee at Pvadesk.com.">'
    canonical = f'<link rel="canonical" href="{DOMAIN}/products/{p["slug"]}/">'

    page = base_html
    if "<title>" in page and "</title>" in page:
        start = page.find("<title>")
        end = page.find("</title>") + 8
        page = page[:start] + title_tag + "\n  " + meta_desc + "\n  " + canonical + page[end:]

    page = page.replace("<head>", '<head>\n  <base href="/">', 1)
    page = page.replace('const id = params.get("id") || "1";', f'const id = "{p["id"]}";')
    return page

shutil.rmtree("products", ignore_errors=True)

sitemap_lines = [
    '<?xml version="1.0" encoding="UTF-8"?>',
    '<urlset xmlns="http://sitemaps.org' + '/schemas/sitemap/0.9">',
    f'  <url><loc>{DOMAIN}/</loc><priority>1.0</priority></url>'
]

for p in products:
    folder = os.path.join("products", p["slug"])
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "index.html"), "w", encoding="utf-8") as f:
        f.write(build_html(p))
    sitemap_lines.append(f'  <url><loc>{DOMAIN}/products/{p["slug"]}/</loc><priority>0.8</priority></url>')

if os.path.exists("index.html"):
    with open("index.html", "r", encoding="utf-8") as f:
        idx_html = f.read()

    def fix_card_link(m):
        card_html = m.group(0)
        id_match = re.search(r'data-add="(\d+)"', card_html)
        if id_match:
            cid = id_match.group(1)
            for p in products:
                if p["id"] == cid:
                    card_html = re.sub(r'href="[^"]*"', f'href="/products/{p["slug"]}/"', card_html)
                    break
        return card_html

    idx_html = re.sub(
        r'<div class="product-card[\s\S]*?View →</a>\s*</div>\s*</div>\s*</div>',
        fix_card_link,
        idx_html
    )
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(idx_html)

sitemap_lines.append('</urlset>')

with open("sitemap.xml", "w", encoding="utf-8") as f:
    f.write("\n".join(sitemap_lines) + "\n")

with open("robots.txt", "w", encoding="utf-8") as f:
    f.write(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")

print(f"SUCCESS: Matched all {len(products)} exact products!")
