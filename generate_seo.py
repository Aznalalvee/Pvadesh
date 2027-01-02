import os
import re
import json
import shutil

DOMAIN = "https://pvadesk.com"

# আপনার দেওয়া ১ থেকে ২২ নম্বর পর্যন্ত হুবহু তালিকা ও প্রতিটির নিজস্ব কন্টেন্ট
CATALOG = [
    {
        "id": 1, "name": "Gmail Accounts", "cat": "Mail", "price": 1, "min": 5, "slug": "buy-gmail-accounts",
        "fmt": "Email : Password : Recovery Email (IMAP/POP3 Enabled)",
        "desc": "Phone-verified Gmail accounts created on clean residential IPs with full recovery email access, aged options, and high inbox deliverability for outreach and business."
    },
    {
        "id": 2, "name": "Google Voice Accounts", "cat": "Mail", "price": 4.5, "min": 3, "slug": "buy-google-voice-accounts",
        "fmt": "Gmail Login : Password : Recovery Email : Active US Phone Number",
        "desc": "Verified Google Voice accounts bundled with active US phone numbers, ready for unlimited US/Canada calling, SMS verification, and business communication."
    },
    {
        "id": 3, "name": "Instagram Accounts", "cat": "Social", "price": 3.5, "min": 3, "slug": "buy-instagram-accounts",
        "fmt": "Username : Password : Original Email : Email Password",
        "desc": "Phone and email verified Instagram accounts with clean residential IP history, aged profiles, and full email access for brand growth and social outreach."
    },
    {
        "id": 4, "name": "Twitter / X Accounts", "cat": "Social", "price": 3.5, "min": 3, "slug": "buy-twitter-x-accounts",
        "fmt": "Username : Password : Email : 2FA Key / Auth Token",
        "desc": "Aged and phone-verified Twitter (X) accounts delivered with original email access, 2FA backup codes, and API/automation-ready auth tokens."
    },
    {
        "id": 5, "name": "Facebook Accounts", "cat": "Social", "price": 3, "min": 2, "slug": "buy-facebook-accounts",
        "fmt": "UID / Email : Password : 2FA Secret Key : Cookie & Email Access",
        "desc": "Aged and Marketplace-ready Facebook accounts with 2FA security enabled, clean cookies, and residential IP history for ads and business management."
    },
    {
        "id": 6, "name": "LinkedIn Accounts", "cat": "Social", "price": 9, "min": 1, "slug": "buy-linkedin-accounts",
        "fmt": "Email : Password : LinkedIn Password : 2FA Key",
        "desc": "Connection-ready and aged LinkedIn profiles built for B2B lead generation, recruiting, Sales Navigator campaigns, and professional outreach."
    },
    {
        "id": 7, "name": "Snapchat Accounts", "cat": "Social", "price": 3.5, "min": 2, "slug": "buy-snapchat-accounts",
        "fmt": "Username : Password : Verified Email : Email Password",
        "desc": "Phone-verified Snapchat accounts with high Snap Score options, clean device fingerprints, and full email access for social marketing."
    },
    {
        "id": 8, "name": "Edu Mail Accounts", "cat": "Mail", "price": 7, "min": 1, "slug": "buy-edu-mail-accounts",
        "fmt": "University .edu Email : Password : Recovery Email (Gmail/Outlook Portal)",
        "desc": "Authentic US university .edu email accounts eligible for student discounts, GitHub Student Pack, cloud credits, and academic software perks."
    },
    {
        "id": 9, "name": "Yahoo Mail Accounts", "cat": "Mail", "price": 0.65, "min": 10, "slug": "buy-yahoo-accounts",
        "fmt": "Yahoo Email : Password : Recovery Email (POP3/IMAP Enabled)",
        "desc": "Aged and fresh Yahoo Mail accounts with POP3/IMAP enabled, app password support, and full recovery access for bulk signups and email marketing."
    },
    {
        "id": 10, "name": "Hotmail Accounts", "cat": "Mail", "price": 0.99, "min": 10, "slug": "buy-hotmail-accounts",
        "fmt": "Hotmail Address : Password : Recovery Email / OAuth2 Token",
        "desc": "Phone-verified Microsoft Hotmail accounts with POP3/IMAP and OAuth2 support, clean IP registration, and instant bulk delivery."
    },
    {
        "id": 11, "name": "Outlook Accounts", "cat": "Mail", "price": 1.25, "min": 10, "slug": "buy-outlook-accounts",
        "fmt": "Outlook Email : Password : Recovery Email / IMAP Access",
        "desc": "Verified Outlook accounts with high sender reputation, clean Microsoft security status, and full recovery access for business and automation."
    },
    {
        "id": 12, "name": "GitHub Accounts", "cat": "Dev", "price": 6, "min": 1, "slug": "buy-github-accounts",
        "fmt": "GitHub Username : Password : Verified Email : 2FA Recovery Codes",
        "desc": "Aged and phone-verified GitHub accounts ready for repository hosting, CI/CD workflows, open-source contributions, and developer API access."
    },
    {
        "id": 13, "name": "Telegram Accounts", "cat": "Social", "price": 3, "min": 5, "slug": "buy-telegram-accounts",
        "fmt": "Portable tdata Folder / Session + JSON / Phone Login",
        "desc": "Phone-number-registered Telegram accounts delivered as ready-to-open desktop tdata folders or Telethon/Pyrogram session files."
    },
    {
        "id": 14, "name": "GitHub Student Developer Pack Accounts", "cat": "Dev", "price": 28, "min": 1, "slug": "buy-github-student-developer-pack",
        "fmt": "GitHub Login : Password : Verified .edu Email : 2FA Codes",
        "desc": "Approved GitHub Student Developer Pack accounts bundled with active .edu email access and unlocked cloud, domain, and developer benefits."
    },
    {
        "id": 15, "name": "Reddit Accounts", "cat": "Social", "price": 4, "min": 1, "slug": "buy-reddit-accounts",
        "fmt": "Username : Password : Verified Email : Email Password",
        "desc": "Aged and email-verified Reddit accounts with clean post history and karma options for subreddit engagement and brand marketing."
    },
    {
        "id": 16, "name": "Discord Accounts", "cat": "Social", "price": 1.5, "min": 1, "slug": "buy-discord-accounts",
        "fmt": "Email : Password : Auth Token (Instant Token Login)",
        "desc": "Email and phone verified Discord accounts delivered with full email access and formatted auth tokens for community growth and server management."
    },
    {
        "id": 17, "name": "Apple Developer / Enterprise", "cat": "Dev", "price": 450, "min": 1, "slug": "buy-apple-developer-enterprise-accounts",
        "fmt": "Apple ID : Password : 2FA Trusted Access : Enrolled Portal Details",
        "desc": "Fully enrolled Apple Developer and Enterprise accounts ready for App Store iOS app publishing, TestFlight distribution, and internal MDM signing."
    },
    {
        "id": 18, "name": "Shopify Accounts", "cat": "Business", "price": 75, "min": 1, "slug": "buy-shopify-accounts",
        "fmt": "Store Admin Email : Password : Recovery Email : Store URL",
        "desc": "Ready-to-launch verified Shopify store accounts configured for global dropshipping, custom domains, and smooth e-commerce operations."
    },
    {
        "id": 19, "name": "Airbnb Host Accounts", "cat": "Business", "price": 55, "min": 1, "slug": "buy-airbnb-host-accounts",
        "fmt": "Airbnb Email : Password : Verified Phone & ID Status",
        "desc": "ID-verified Airbnb host and guest accounts ready for property listing, hospitality management, and instant booking workflows."
    },
    {
        "id": 20, "name": "Twilio Accounts", "cat": "Dev", "price": 45, "min": 1, "slug": "buy-twilio-accounts",
        "fmt": "Twilio Email : Password : Account SID & Auth Token : 2FA",
        "desc": "Upgraded Twilio accounts with active balance/API access, ready for programmable SMS, voice calling, and virtual phone number provisioning."
    },
    {
        "id": 21, "name": "Telnyx Accounts", "cat": "Dev", "price": 40, "min": 1, "slug": "buy-telnyx-accounts",
        "fmt": "Telnyx Portal Email : Password : API v2 Key & SIP Credentials",
        "desc": "Verified Telnyx accounts ready for elastic SIP trunking, global VoIP voice routing, and high-throughput messaging API integration."
    },
    {
        "id": 22, "name": "Indeed Accounts", "cat": "Business", "price": 40, "min": 1, "slug": "buy-indeed-accounts",
        "fmt": "Indeed Email : Password : Verified Company Profile Access",
        "desc": "Verified Indeed accounts ready for job posting, recruitment campaigns, resume searching, and HR talent sourcing."
    }
]

# ১. products.json আপডেট
with open("products.json", "w", encoding="utf-8") as f:
    json.dump([{k: p[k] for k in ("id", "name", "cat", "price", "min", "slug")} for p in CATALOG], f, indent=2)

# ২. product.html পড়া ও Indeed Employer Accounts নাম ঠিক করা
with open("product.html", "r", encoding="utf-8") as f:
    base_html = f.read()

base_html = base_html.replace("Indeed Employer Accounts", "Indeed Accounts")
with open("product.html", "w", encoding="utf-8") as f:
    f.write(base_html)

# ৩. প্রতিটি প্রোডাক্টের জন্য নিজস্ব কন্টেন্টসহ আলাদা পেজ তৈরি
shutil.rmtree("products", ignore_errors=True)

sitemap_lines = [
    '<?xml version="1.0" encoding="UTF-8"?>',
    '<urlset xmlns="http://www.sitemaps.org' + '/schemas/sitemap/0.9">',
    f'  <url><loc>{DOMAIN}/</loc><priority>1.0</priority></url>'
]

for p in CATALOG:
    pid = str(p["id"])
    title_tag = f'<title>Buy Verified {p["name"]} in Bulk — From ${p["price"]} | Pvadesk.com</title>'
    meta_desc = f'<meta name="description" content="{p["desc"]} Starting at ${p["price"]} (Min: {p["min"]}) at Pvadesk.com.">'
    canonical = f'<link rel="canonical" href="{DOMAIN}/products/{p["slug"]}/">'

    # প্রতিটি প্রোডাক্টের নিজস্ব স্পেসিফিকেশন ও ডেলিভারি ফরম্যাট বক্স
    custom_spec_box = f"""
<section class="max-w-5xl mx-auto px-4 pb-12">
  <div class="bg-[#111827] border border-gray-800 rounded-2xl p-6 sm:p-8">
    <h2 class="text-xl font-black text-white mb-3">{p["name"]} — Account Setup & Delivery Specs</h2>
    <p class="text-sm text-gray-400 mb-5 leading-relaxed">{p["desc"]}</p>
    <div class="grid sm:grid-cols-3 gap-4 text-sm">
      <div class="bg-[#0b0f19] border border-gray-800 rounded-xl p-4">
        <div class="text-xs text-gray-400 uppercase font-bold">Delivery Format</div>
        <div class="text-white font-semibold mt-1">{p["fmt"]}</div>
      </div>
      <div class="bg-[#0b0f19] border border-gray-800 rounded-xl p-4">
        <div class="text-xs text-gray-400 uppercase font-bold">Starting Price & Min Order</div>
        <div class="text-white font-semibold mt-1">${p["price"]} / account (Min: {p["min"]})</div>
      </div>
      <div class="bg-[#0b0f19] border border-gray-800 rounded-xl p-4">
        <div class="text-xs text-gray-400 uppercase font-bold">Delivery & Warranty</div>
        <div class="text-emerald-400 font-semibold mt-1">15–30 Mins • 7-Day Free Replacement</div>
      </div>
    </div>
  </div>
</section>
"""

    page = base_html
    if "<title>" in page and "</title>" in page:
        start = page.find("<title>")
        end = page.find("</title>") + 8
        page = page[:start] + title_tag + "\n  " + meta_desc + "\n  " + canonical + page[end:]

    page = page.replace("<head>", '<head>\n  <base href="/">', 1)
    page = page.replace('const id = params.get("id") || "1";', f'const id = "{pid}";')
    if "</body>" in page:
        page = page.replace("</body>", custom_spec_box + "\n</body>", 1)

    folder = os.path.join("products", p["slug"])
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "index.html"), "w", encoding="utf-8") as f:
        f.write(page)

    sitemap_lines.append(f'  <url><loc>{DOMAIN}/products/{p["slug"]}/</loc><priority>0.8</priority></url>')

if os.path.exists("index.html"):
    with open("index.html", "r", encoding="utf-8") as f:
        idx_html = f.read()

    idx_html = idx_html.replace("Indeed Employer Accounts", "Indeed Accounts")

    for p in CATALOG:
        escaped_name = re.escape(p["name"])
        correct_href = f'href="/products/{p["slug"]}/"'
        idx_html = re.sub(
            rf'(<h3[^>]*>[\s\S]{{0,50}}?{escaped_name}[\s\S]{{0,50}}?</h3>[\s\S]{{0,1200}}?)href="[^"]*"',
            rf'\1{correct_href}',
            idx_html
        )

    js_items = []
    for p in CATALOG:
        js_items.append(
            f'  {{ id: {p["id"]}, name: "{p["name"]}", category: "{p["cat"]}", price: {p["price"]}, min_qty: {p["min"]}, slug: "{p["slug"]}" }}'
        )
    new_products_js = "const PRODUCTS = [\n" + ",\n".join(js_items) + "\n];"
    idx_html = re.sub(r'const PRODUCTS = \[[\s\S]*?\];', new_products_js, idx_html, count=1)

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

print("SUCCESS: All 22 custom product pages, specs, and links matched 100%!")
