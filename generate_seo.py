import os

products = [
    {"id": 1, "slug": "buy-gmail-accounts", "name": "Gmail Accounts", "cat": "Mail", "price": "1", "desc": "Phone-verified Gmail accounts with full recovery access, aged options, and clean IP creation for business and marketing."},
    {"id": 2, "slug": "buy-google-voice-accounts", "name": "Google Voice Accounts", "cat": "Mail", "price": "4.5", "desc": "Verified Google Voice accounts with US numbers, ready for calls, SMS verification, and business communication."},
    {"id": 3, "slug": "buy-yahoo-accounts", "name": "Yahoo Accounts", "cat": "Mail", "price": "0.8", "desc": "Aged and fresh Yahoo mail accounts with POP3/IMAP enabled and recovery email included."},
    {"id": 4, "slug": "buy-outlook-hotmail-accounts", "name": "Outlook / Hotmail Accounts", "cat": "Mail", "price": "0.7", "desc": "Phone-verified Outlook and Hotmail accounts with instant delivery and high deliverability."},
    {"id": 5, "slug": "buy-facebook-accounts", "name": "Facebook Accounts", "cat": "Social", "price": "5", "desc": "Aged and Marketplace-ready Facebook accounts with 2FA enabled and clean residential IP history."},
    {"id": 6, "slug": "buy-instagram-accounts", "name": "Instagram Accounts", "cat": "Social", "price": "3.5", "desc": "Phone and email verified Instagram accounts, aged and ready for brand growth and outreach."},
    {"id": 7, "slug": "buy-twitter-x-accounts", "name": "Twitter (X) Accounts", "cat": "Social", "price": "3", "desc": "Aged and phone-verified Twitter (X) accounts with email access and 2FA token included."},
    {"id": 8, "slug": "buy-linkedin-accounts", "name": "LinkedIn Accounts", "cat": "Social", "price": "15", "desc": "Connection-ready and aged LinkedIn profiles for B2B outreach, recruiting, and lead generation."},
    {"id": 9, "slug": "buy-tiktok-accounts", "name": "TikTok Accounts", "cat": "Social", "price": "4", "desc": "USA and global TikTok accounts verified and ready for content publishing and ad campaigns."},
    {"id": 10, "slug": "buy-snapchat-accounts", "name": "Snapchat Accounts", "cat": "Social", "price": "3.5", "desc": "Phone-verified Snapchat accounts with high score options and full email access."},
    {"id": 11, "slug": "buy-youtube-accounts", "name": "YouTube Accounts", "cat": "Social", "price": "6", "desc": "Phone-verified and aged YouTube channels ready for video uploads and brand marketing."},
    {"id": 12, "slug": "buy-pinterest-accounts", "name": "Pinterest Accounts", "cat": "Social", "price": "3", "desc": "Aged Pinterest business and personal accounts ready for traffic generation and pin scheduling."},
    {"id": 13, "slug": "buy-telegram-accounts", "name": "Telegram Accounts", "cat": "Social", "price": "3", "desc": "Phone-number-registered Telegram accounts delivered as tdata folder or session files for instant login."},
    {"id": 14, "slug": "buy-github-student-developer-pack", "name": "GitHub Student Developer Pack Accounts", "cat": "Dev", "price": "28", "desc": "Verified GitHub accounts bundled with a .edu email address and active Student Developer Pack benefits."},
    {"id": 15, "slug": "buy-reddit-accounts", "name": "Reddit Accounts", "cat": "Social", "price": "4", "desc": "Aged and verified Reddit accounts ready for community engagement, karma building, and brand marketing."},
    {"id": 16, "slug": "buy-discord-accounts", "name": "Discord Accounts", "cat": "Social", "price": "1.5", "desc": "Email and phone verified Discord accounts with token access for server management and community growth."},
    {"id": 17, "slug": "buy-apple-developer-enterprise-accounts", "name": "Apple Developer / Enterprise Accounts", "cat": "Dev", "price": "450", "desc": "Fully verified Apple Developer and Enterprise accounts for iOS app publishing and MDM distribution."},
    {"id": 18, "slug": "buy-shopify-accounts", "name": "Shopify Accounts", "cat": "Business", "price": "75", "desc": "Ready-to-launch verified Shopify store accounts for seamless e-commerce and global dropshipping."},
    {"id": 19, "slug": "buy-airbnb-host-accounts", "name": "Airbnb Host Accounts", "cat": "Business", "price": "55", "desc": "ID-verified Airbnb host and guest accounts for smooth property listing and instant bookings."},
    {"id": 20, "slug": "buy-twilio-accounts", "name": "Twilio Accounts", "cat": "Dev", "price": "45", "desc": "Upgraded Twilio accounts with full SMS, voice API, and virtual phone number capabilities."},
    {"id": 21, "slug": "buy-telnyx-accounts", "name": "Telnyx Accounts", "cat": "Dev", "price": "40", "desc": "Verified Telnyx accounts ready for SIP trunking, VoIP calling, and messaging API integration."},
    {"id": 22, "slug": "buy-indeed-employer-accounts", "name": "Indeed Employer Accounts", "cat": "Business", "price": "40", "desc": "Verified Indeed employer accounts for instant job posting and targeted candidate sourcing."}
]

DOMAIN = "https://pvadesk.com"

with open("product.html", "r", encoding="utf-8") as f:
    base_html = f.read()

def build_html(p):
    title_tag = f'<title>Buy Verified {p["name"]} in Bulk — From ${p["price"]} | Pvadesk.com</title>'
    meta_desc = f'<meta name="description" content="Buy verified {p["name"]} starting at ${p["price"]}. {p["desc"]} Instant delivery & 7-day replacement guarantee at Pvadesk.com.">'
    canonical = f'<link rel="canonical" href="{DOMAIN}/products/{p["slug"]}/">'
    inject_id = f'<script>if(!location.search)history.replaceState(null,"","?id={p["id"]}");</script>'
    
    page = base_html
    if "<title>" in page and "</title>" in page:
        start = page.find("<title>")
        end = page.find("</title>") + 8
        page = page[:start] + title_tag + "\n  " + meta_desc + "\n  " + canonical + page[end:]
    
    page = page.replace("<head>", "<head>\n  " + inject_id, 1)
    return page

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

sitemap_lines.append('</urlset>')

with open("sitemap.xml", "w", encoding="utf-8") as f:
    f.write("\n".join(sitemap_lines) + "\n")

with open("robots.txt", "w", encoding="utf-8") as f:
    f.write(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")

print("SUCCESS: All 22 pages now use product.html design!")
