import os

products = [
    {"id": 1, "slug": "buy-gmail-accounts", "name": "Gmail Accounts", "cat": "Mail", "price": "1", "fmt": "Email : Password : Recovery Email (IMAP/POP3 Enabled)", "desc": "Phone-verified Gmail accounts with full recovery access, aged options, and clean residential IP creation for outreach and business."},
    {"id": 2, "slug": "buy-google-voice-accounts", "name": "Google Voice Accounts", "cat": "Mail", "price": "4.5", "fmt": "Gmail Login : Password : Recovery : US Phone Number", "desc": "Verified Google Voice accounts with active US numbers, ready for calls, SMS verification, and business communication."},
    {"id": 3, "slug": "buy-yahoo-accounts", "name": "Yahoo Accounts", "cat": "Mail", "price": "0.8", "fmt": "Email : Password : Recovery Email (POP3/IMAP Ready)", "desc": "Aged and fresh Yahoo mail accounts ideal for bulk email verification, signups, and inbox management."},
    {"id": 4, "slug": "buy-outlook-hotmail-accounts", "name": "Outlook / Hotmail Accounts", "cat": "Mail", "price": "0.7", "fmt": "Email : Password : Recovery / OAuth Token", "desc": "Microsoft-verified Outlook and Hotmail accounts with instant delivery and high inbox deliverability."},
    {"id": 5, "slug": "buy-facebook-accounts", "name": "Facebook Accounts", "cat": "Social", "price": "5", "fmt": "UID/Email : Password : 2FA Key : Cookie/Email Access", "desc": "Aged and Marketplace-ready Facebook accounts with 2FA enabled and clean residential IP history."},
    {"id": 6, "slug": "buy-instagram-accounts", "name": "Instagram Accounts", "cat": "Social", "price": "3.5", "fmt": "Username : Password : Email : Email Password", "desc": "Phone and email verified Instagram accounts, aged and ready for brand growth, automation, and outreach."},
    {"id": 7, "slug": "buy-twitter-x-accounts", "name": "Twitter (X) Accounts", "cat": "Social", "price": "3", "fmt": "Username : Password : Email : 2FA / Auth Token", "desc": "Aged and phone-verified Twitter (X) accounts with full email access and auth token included."},
    {"id": 8, "slug": "buy-linkedin-accounts", "name": "LinkedIn Accounts", "cat": "Social", "price": "15", "fmt": "Email : Password : LinkedIn Password : 2FA", "desc": "Connection-ready and aged LinkedIn profiles for B2B outreach, recruiting, and lead generation."},
    {"id": 9, "slug": "buy-tiktok-accounts", "name": "TikTok Accounts", "cat": "Social", "price": "4", "fmt": "Username : Password : Email : Email Password", "desc": "USA and global TikTok accounts verified and ready for content publishing and ad campaigns."},
    {"id": 10, "slug": "buy-snapchat-accounts", "name": "Snapchat Accounts", "cat": "Social", "price": "3.5", "fmt": "Username : Password : Email : Email Password", "desc": "Phone-verified Snapchat accounts with high score options and full email access."},
    {"id": 11, "slug": "buy-youtube-accounts", "name": "YouTube Accounts", "cat": "Social", "price": "6", "fmt": "Gmail : Password : Recovery Email (Channel Ready)", "desc": "Phone-verified and aged YouTube channels ready for video uploads, comments, and brand marketing."},
    {"id": 12, "slug": "buy-pinterest-accounts", "name": "Pinterest Accounts", "cat": "Social", "price": "3", "fmt": "Email : Password : Recovery Access", "desc": "Aged Pinterest business and personal accounts ready for traffic generation and pin scheduling."},
    {"id": 13, "slug": "buy-telegram-accounts", "name": "Telegram Accounts", "cat": "Social", "price": "3", "fmt": "tdata Folder / Session + JSON / Phone Login", "desc": "Phone-number-registered Telegram accounts delivered as portable tdata folder or session string."},
    {"id": 14, "slug": "buy-github-student-developer-pack", "name": "GitHub Student Developer Pack Accounts", "cat": "Dev", "price": "28", "fmt": "GitHub Login : Password : .edu Email Access : 2FA", "desc": "Verified GitHub accounts bundled with a US .edu email address and active Student Developer Pack benefits."},
    {"id": 15, "slug": "buy-reddit-accounts", "name": "Reddit Accounts", "cat": "Social", "price": "4", "fmt": "Username : Password : Email : Email Password", "desc": "Aged and verified Reddit accounts ready for community engagement, karma building, and brand marketing."},
    {"id": 16, "slug": "buy-discord-accounts", "name": "Discord Accounts", "cat": "Social", "price": "1.5", "fmt": "Email : Password : Auth Token", "desc": "Email and phone verified Discord accounts with instant token login for server management and community growth."},
    {"id": 17, "slug": "buy-apple-developer-enterprise-accounts", "name": "Apple Developer / Enterprise Accounts", "cat": "Dev", "price": "450", "fmt": "Apple ID : Password : 2FA Access : Full Enrollment Docs", "desc": "Fully verified Apple Developer and Enterprise accounts for iOS app publishing and MDM distribution."},
    {"id": 18, "slug": "buy-shopify-accounts", "name": "Shopify Accounts", "cat": "Business", "price": "75", "fmt": "Store Admin Email : Password : Recovery Access", "desc": "Ready-to-launch verified Shopify store accounts for seamless e-commerce and global dropshipping."},
    {"id": 19, "slug": "buy-airbnb-host-accounts", "name": "Airbnb Host Accounts", "cat": "Business", "price": "55", "fmt": "Email : Password : ID-Verified Profile Access", "desc": "ID-verified Airbnb host and guest accounts for smooth property listing and instant bookings."},
    {"id": 20, "slug": "buy-twilio-accounts", "name": "Twilio Accounts", "cat": "Dev", "price": "45", "fmt": "Email : Password : API SID & Auth Token : 2FA", "desc": "Upgraded Twilio accounts with full SMS, voice API, and virtual phone number capabilities."},
    {"id": 21, "slug": "buy-telnyx-accounts", "name": "Telnyx Accounts", "cat": "Dev", "price": "40", "fmt": "Email : Password : API Key & Portal Access", "desc": "Verified Telnyx accounts ready for SIP trunking, VoIP calling, and messaging API integration."},
    {"id": 22, "slug": "buy-indeed-employer-accounts", "name": "Indeed Employer Accounts", "cat": "Business", "price": "40", "fmt": "Employer Email : Password : Company Profile Access", "desc": "Verified Indeed employer accounts for instant job posting and targeted candidate sourcing."}
]

DOMAIN = "https://pvadesk.com"

with open("product.html", "r", encoding="utf-8") as f:
    base_html = f.read()

def build_rich_content(p):
    return f"""
<section class="max-w-5xl mx-auto px-4 pb-16 space-y-8 text-gray-200">
  <div class="bg-[#111827] border border-gray-800 rounded-2xl p-6 sm:p-8">
    <h2 class="text-xl sm:text-2xl font-black text-white mb-4">Product Specifications & Delivery Format</h2>
    <p class="text-sm text-gray-400 mb-6 leading-relaxed">Every batch of <strong class="text-white">{p["name"]}</strong> is manually login-tested before dispatch. We deliver clean, ready-to-use accounts built on unique residential IPs so your marketing, QA testing, and automation workflows run smoothly without interruptions.</p>
    <div class="grid sm:grid-cols-2 gap-4 text-sm">
      <div class="bg-[#0b0f19] border border-gray-800 rounded-xl p-4">
        <div class="text-xs text-gray-400 uppercase font-bold">Delivery Format</div>
        <div class="text-white font-semibold mt-1">{p["fmt"]}</div>
      </div>
      <div class="bg-[#0b0f19] border border-gray-800 rounded-xl p-4">
        <div class="text-xs text-gray-400 uppercase font-bold">Dispatch Time (ETA)</div>
        <div class="text-white font-semibold mt-1">30–60 Minutes after payment confirmation</div>
      </div>
      <div class="bg-[#0b0f19] border border-gray-800 rounded-xl p-4">
        <div class="text-xs text-gray-400 uppercase font-bold">Replacement Warranty</div>
        <div class="text-emerald-400 font-semibold mt-1">7-Day Free Replacement on First-Login Failure</div>
      </div>
      <div class="bg-[#0b0f19] border border-gray-800 rounded-xl p-4">
        <div class="text-xs text-gray-400 uppercase font-bold">Accepted Payments</div>
        <div class="text-white font-semibold mt-1">USDT (TRC20 / BEP20), BTC & Direct Invoice</div>
      </div>
    </div>
  </div>

  <div class="bg-[#111827] border border-gray-800 rounded-2xl p-6 sm:p-8">
    <h2 class="text-xl sm:text-2xl font-black text-white mb-4">How to Order {p["name"]} in 3 Simple Steps</h2>
    <div class="grid sm:grid-cols-3 gap-4 text-sm">
      <div class="bg-[#0b0f19] border border-gray-800 rounded-xl p-4">
        <span class="text-blue-400 font-black text-xs">STEP 01</span>
        <h3 class="font-bold text-white mt-1">Select Quantity</h3>
        <p class="text-gray-400 text-xs mt-1">Choose your tier above or message us on Telegram (<a href="https://t.me" class="text-blue-400 underline">@OptiMatrix_US</a>) for custom geo/aged bulk quotes.</p>
      </div>
      <div class="bg-[#0b0f19] border border-gray-800 rounded-xl p-4">
        <span class="text-blue-400 font-black text-xs">STEP 02</span>
        <h3 class="font-bold text-white mt-1">Fast Crypto Checkout</h3>
        <p class="text-gray-400 text-xs mt-1">Complete payment via USDT (TRC20/BEP20) or BTC. Your stock is locked immediately upon transaction confirmation.</p>
      </div>
      <div class="bg-[#0b0f19] border border-gray-800 rounded-xl p-4">
        <span class="text-blue-400 font-black text-xs">STEP 03</span>
        <h3 class="font-bold text-white mt-1">Receive & Verify</h3>
        <p class="text-gray-400 text-xs mt-1">Get formatted credentials directly via Telegram or email within 30–60 minutes with full 7-day replacement protection.</p>
      </div>
    </div>
  </div>

  <div class="bg-[#111827] border border-gray-800 rounded-2xl p-6 sm:p-8">
    <h2 class="text-xl sm:text-2xl font-black text-white mb-4">Frequently Asked Questions — {p["name"]}</h2>
    <div class="space-y-4 text-sm">
      <div class="border-b border-gray-800 pb-3">
        <h3 class="font-bold text-white">Are these {p["name"]} tested before delivery?</h3>
        <p class="text-gray-400 text-xs mt-1">Yes. Every single account is checked for active login and clean status before we send your file. If any account fails on first login, we replace it free within 7 days.</p>
      </div>
      <div class="border-b border-gray-800 pb-3">
        <h3 class="font-bold text-white">Can I request specific country IPs or aged accounts?</h3>
        <p class="text-gray-400 text-xs mt-1">Yes! Contact <a href="https://t.me" class="text-blue-400 underline">@OptiMatrix_US</a> on Telegram with your exact country (USA, UK, EU, Mixed) or age requirements for custom bulk pricing.</p>
      </div>
      <div>
        <h3 class="font-bold text-white">What is your stated use policy?</h3>
        <p class="text-gray-400 text-xs mt-1">Accounts are sold strictly for legitimate marketing, automation, QA testing, and business account management. Orders intended for fraud, spam, or illegal activity are declined.</p>
      </div>
    </div>
  </div>
</section>
"""

def build_html(p):
    title_tag = f'<title>Buy Verified {p["name"]} in Bulk — From ${p["price"]} | Pvadesk.com</title>'
    meta_desc = f'<meta name="description" content="Buy verified {p["name"]} starting at ${p["price"]}. {p["desc"]} 30–60 min delivery & 7-day replacement guarantee at Pvadesk.com.">'
    canonical = f'<link rel="canonical" href="{DOMAIN}/products/{p["slug"]}/">'
    inject_head = f'<base href="/"><script>if(!location.search)history.replaceState(null,"","?id={p["id"]}");</script>'

    page = base_html
    if "<title>" in page and "</title>" in page:
        start = page.find("<title>")
        end = page.find("</title>") + 8
        page = page[:start] + title_tag + "\n  " + meta_desc + "\n  " + canonical + page[end:]

    page = page.replace("<head>", "<head>\n  " + inject_head, 1)
    rich_block = build_rich_content(p)
    if "</body>" in page:
        page = page.replace("</body>", rich_block + "\n</body>", 1)
    else:
        page += rich_block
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

print("SUCCESS: All 22 product pages upgraded!")
