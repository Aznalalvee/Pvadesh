import os
import re
import json
import shutil

DOMAIN = "https://pvadesk.com"

CATALOG = [
    {"id": 1,  "name": "Gmail Accounts",                        "cat": "Mail",     "price": 1,    "min": 5,  "slug": "buy-gmail-accounts"},
    {"id": 2,  "name": "Google Voice Accounts",                 "cat": "Mail",     "price": 4.5,  "min": 3,  "slug": "buy-google-voice-accounts"},
    {"id": 3,  "name": "Instagram Accounts",                    "cat": "Social",   "price": 3.5,  "min": 3,  "slug": "buy-instagram-accounts"},
    {"id": 4,  "name": "Twitter / X Accounts",                  "cat": "Social",   "price": 3.5,  "min": 3,  "slug": "buy-twitter-x-accounts"},
    {"id": 5,  "name": "Facebook Accounts",                     "cat": "Social",   "price": 3,    "min": 2,  "slug": "buy-facebook-accounts"},
    {"id": 6,  "name": "LinkedIn Accounts",                     "cat": "Social",   "price": 9,    "min": 1,  "slug": "buy-linkedin-accounts"},
    {"id": 7,  "name": "Snapchat Accounts",                     "cat": "Social",   "price": 3.5,  "min": 2,  "slug": "buy-snapchat-accounts"},
    {"id": 8,  "name": "Edu Mail Accounts",                     "cat": "Mail",     "price": 7,    "min": 1,  "slug": "buy-edu-mail-accounts"},
    {"id": 9,  "name": "Yahoo Mail Accounts",                   "cat": "Mail",     "price": 0.65, "min": 10, "slug": "buy-yahoo-accounts"},
    {"id": 10, "name": "Hotmail Accounts",                      "cat": "Mail",     "price": 0.99, "min": 10, "slug": "buy-hotmail-accounts"},
    {"id": 11, "name": "Outlook Accounts",                      "cat": "Mail",     "price": 1.25, "min": 10, "slug": "buy-outlook-accounts"},
    {"id": 12, "name": "GitHub Accounts",                       "cat": "Dev",      "price": 6,    "min": 1,  "slug": "buy-github-accounts"},
    {"id": 13, "name": "Telegram Accounts",                     "cat": "Social",   "price": 3,    "min": 5,  "slug": "buy-telegram-accounts"},
    {"id": 14, "name": "GitHub Student Developer Pack Accounts", "cat": "Dev",      "price": 28,   "min": 1,  "slug": "buy-github-student-developer-pack"},
    {"id": 15, "name": "Reddit Accounts",                       "cat": "Social",   "price": 4,    "min": 1,  "slug": "buy-reddit-accounts"},
    {"id": 16, "name": "Discord Accounts",                      "cat": "Social",   "price": 1.5,  "min": 1,  "slug": "buy-discord-accounts"},
    {"id": 17, "name": "Apple Developer / Enterprise",          "cat": "Dev",      "price": 450,  "min": 1,  "slug": "buy-apple-developer-enterprise-accounts"},
    {"id": 18, "name": "Shopify Accounts",                      "cat": "Business", "price": 75,   "min": 1,  "slug": "buy-shopify-accounts"},
    {"id": 19, "name": "Airbnb Host Accounts",                  "cat": "Business", "price": 55,   "min": 1,  "slug": "buy-airbnb-host-accounts"},
    {"id": 20, "name": "Twilio Accounts",                       "cat": "Dev",      "price": 45,   "min": 1,  "slug": "buy-twilio-accounts"},
    {"id": 21, "name": "Telnyx Accounts",                       "cat": "Dev",      "price": 40,   "min": 1,  "slug": "buy-telnyx-accounts"},
    {"id": 22, "name": "Indeed Accounts",                       "cat": "Business", "price": 40,   "min": 1,  "slug": "buy-indeed-accounts"},
]

# ১. products.json আপডেট
with open("products.json", "w", encoding="utf-8") as f:
    json.dump(CATALOG, f, indent=2)

# ২. product.html আপডেট
with open("product.html", "r", encoding="utf-8") as f:
    base_html = f.read()

base_html = base_html.replace("Indeed Employer Accounts", "Indeed Accounts")
with open("product.html", "w", encoding="utf-8") as f:
    f.write(base_html)

# ৩. সব ২২টি SEO পেজ তৈরি
shutil.rmtree("products", ignore_errors=True)

sitemap_lines = [
    '<?xml version="1.0" encoding="UTF-8"?>',
    '<urlset xmlns="http://www.sitemaps.org' + '/schemas/sitemap/0.9">',
    f'  <url><loc>{DOMAIN}/</loc><priority>1.0</priority></url>'
]

for p in CATALOG:
    pid = str(p["id"])
    title_tag = f'<title>Buy Verified {p["name"]} in Bulk — From ${p["price"]} | Pvadesk.com</title>'
    meta_desc = f'<meta name="description" content="Buy verified {p["name"]} starting at ${p["price"]}. Clean residential IP creation, 15–30 min delivery & 7-day replacement guarantee at Pvadesk.com.">'
    canonical = f'<link rel="canonical" href="{DOMAIN}/products/{p["slug"]}/">'

    page = base_html
    if "<title>" in page and "</title>" in page:
        start = page.find("<title>")
        end = page.find("</title>") + 8
        page = page[:start] + title_tag + "\n  " + meta_desc + "\n  " + canonical + page[end:]

    page = page.replace("<head>", '<head>\n  <base href="/">', 1)
    page = page.replace('const id = params.get("id") || "1";', f'const id = "{pid}";')

    folder = os.path.join("products", p["slug"])
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "index.html"), "w", encoding="utf-8") as f:
        f.write(page)

    sitemap_lines.append(f'  <url><loc>{DOMAIN}/products/{p["slug"]}/</loc><priority>0.8</priority></url>')

# ৪. index.html-এর উপরের কার্ডগুলো + নিচের const PRODUCTS লিস্ট + Quick View লিংক সব ১০০% আপডেট
if os.path.exists("index.html"):
    with open("index.html", "r", encoding="utf-8") as f:
        idx_html = f.read()

    idx_html = idx_html.replace("Indeed Employer Accounts", "Indeed Accounts")

    # উপরের HTML কার্ডগুলোর ভেতরের নাম দেখে সঠিক View লিংক বসানো (সীমা বাড়িয়ে ১২০০ ক্যারেক্টার করা হয়েছে)
    for p in CATALOG:
        escaped_name = re.escape(p["name"])
        correct_href = f'href="/products/{p["slug"]}/"'
        idx_html = re.sub(
            rf'(<h3[^>]*>[\s\S]{{0,50}}?{escaped_name}[\s\S]{{0,50}}?</h3>[\s\S]{{0,1200}}?)href="[^"]*"',
            rf'\1{correct_href}',
            idx_html
        )

    # নিচের <script> অংশে থাকা const PRODUCTS = [...] লিস্টটিও ২২টি প্রোডাক্ট দিয়ে আপডেট করা
    js_items = []
    for p in CATALOG:
        js_items.append(
            f'  {{ id: {p["id"]}, name: "{p["name"]}", category: "{p["cat"]}", price: {p["price"]}, min_qty: {p["min"]}, slug: "{p["slug"]}" }}'
        )
    new_products_js = "const PRODUCTS = [\n" + ",\n".join(js_items) + "\n];"
    idx_html = re.sub(r'const PRODUCTS = \[[\s\S]*?\];', new_products_js, idx_html, count=1)

    # Quick View মডালের View বাটনের লিংকও ক্লিন URL করা
    idx_html = idx_html.replace(
        '$("#qvView").href = "/product.html?id=" + encodeURIComponent(p.id);',
        '$("#qvView").href = "/products/" + (p.slug || "buy-gmail-accounts") + "/";'
    )

    with open("index.html", "w", encoding="utf-8") as f:
        f.write(idx_html)

sitemap_lines.append('</urlset>')

with open("sitemap.xml", "w", encoding="utf-8") as f:
    f.write("\n".join(sitemap_lines) + "\n")

with open("robots.txt", "w", encoding="utf-8") as f:
    f.write(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")

print("SUCCESS: 100% synced HTML cards, JS PRODUCTS array, Quick View modal, and all 22 pages!")
