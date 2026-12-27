import os

products = [
    {"id": 1, "slug": "buy-gmail-accounts", "name": "Gmail Accounts", "cat": "Mail", "price": "1", "min": "5", "desc": "Phone-verified Gmail accounts with full recovery access, aged options, and clean IP creation for business and marketing."},
    {"id": 2, "slug": "buy-google-voice-accounts", "name": "Google Voice Accounts", "cat": "Mail", "price": "4.5", "min": "3", "desc": "Verified Google Voice accounts with US numbers, ready for calls, SMS verification, and business communication."},
    {"id": 3, "slug": "buy-yahoo-accounts", "name": "Yahoo Accounts", "cat": "Mail", "price": "0.8", "min": "10", "desc": "Aged and fresh Yahoo mail accounts with POP3/IMAP enabled and recovery email included."},
    {"id": 4, "slug": "buy-outlook-hotmail-accounts", "name": "Outlook / Hotmail Accounts", "cat": "Mail", "price": "0.7", "min": "10", "desc": "Phone-verified Outlook and Hotmail accounts with instant delivery and high deliverability."},
    {"id": 5, "slug": "buy-facebook-accounts", "name": "Facebook Accounts", "cat": "Social", "price": "5", "min": "2", "desc": "Aged and Marketplace-ready Facebook accounts with 2FA enabled and clean residential IP history."},
    {"id": 6, "slug": "buy-instagram-accounts", "name": "Instagram Accounts", "cat": "Social", "price": "3.5", "min": "3", "desc": "Phone and email verified Instagram accounts, aged and ready for brand growth and outreach."},
    {"id": 7, "slug": "buy-twitter-x-accounts", "name": "Twitter (X) Accounts", "cat": "Social", "price": "3", "min": "3", "desc": "Aged and phone-verified Twitter (X) accounts with email access and 2FA token included."},
    {"id": 8, "slug": "buy-linkedin-accounts", "name": "LinkedIn Accounts", "cat": "Social", "price": "15", "min": "1", "desc": "Connection-ready and aged LinkedIn profiles for B2B outreach, recruiting, and lead generation."},
    {"id": 9, "slug": "buy-tiktok-accounts", "name": "TikTok Accounts", "cat": "Social", "price": "4", "min": "2", "desc": "USA and global TikTok accounts verified and ready for content publishing and ad campaigns."},
    {"id": 10, "slug": "buy-snapchat-accounts", "name": "Snapchat Accounts", "cat": "Social", "price": "3.5", "min": "2", "desc": "Phone-verified Snapchat accounts with high score options and full email access."},
    {"id": 11, "slug": "buy-youtube-accounts", "name": "YouTube Accounts", "cat": "Social", "price": "6", "min": "2", "desc": "Phone-verified and aged YouTube channels ready for video uploads and brand marketing."},
    {"id": 12, "slug": "buy-pinterest-accounts", "name": "Pinterest Accounts", "cat": "Social", "price": "3", "min": "3", "desc": "Aged Pinterest business and personal accounts ready for traffic generation and pin scheduling."},
    {"id": 13, "slug": "buy-telegram-accounts", "name": "Telegram Accounts", "cat": "Social", "price": "3", "min": "5", "desc": "Phone-number-registered Telegram accounts delivered as tdata folder or session files for instant login."},
    {"id": 14, "slug": "buy-github-student-developer-pack", "name": "GitHub Student Developer Pack Accounts", "cat": "Dev", "price": "28", "min": "1", "desc": "Verified GitHub accounts bundled with a .edu email address and active Student Developer Pack benefits."},
    {"id": 15, "slug": "buy-reddit-accounts", "name": "Reddit Accounts", "cat": "Social", "price": "4", "min": "1", "desc": "Aged and verified Reddit accounts ready for community engagement, karma building, and brand marketing."},
    {"id": 16, "slug": "buy-discord-accounts", "name": "Discord Accounts", "cat": "Social", "price": "1.5", "min": "1", "desc": "Email and phone verified Discord accounts with token access for server management and community growth."},
    {"id": 17, "slug": "buy-apple-developer-enterprise-accounts", "name": "Apple Developer / Enterprise Accounts", "cat": "Dev", "price": "450", "min": "1", "desc": "Fully verified Apple Developer and Enterprise accounts for iOS app publishing and MDM distribution."},
    {"id": 18, "slug": "buy-shopify-accounts", "name": "Shopify Accounts", "cat": "Business", "price": "75", "min": "1", "desc": "Ready-to-launch verified Shopify store accounts for seamless e-commerce and global dropshipping."},
    {"id": 19, "slug": "buy-airbnb-host-accounts", "name": "Airbnb Host Accounts", "cat": "Business", "price": "55", "min": "1", "desc": "ID-verified Airbnb host and guest accounts for smooth property listing and instant bookings."},
    {"id": 20, "slug": "buy-twilio-accounts", "name": "Twilio Accounts", "cat": "Dev", "price": "45", "min": "1", "desc": "Upgraded Twilio accounts with full SMS, voice API, and virtual phone number capabilities."},
    {"id": 21, "slug": "buy-telnyx-accounts", "name": "Telnyx Accounts", "cat": "Dev", "price": "40", "min": "1", "desc": "Verified Telnyx accounts ready for SIP trunking, VoIP calling, and messaging API integration."},
    {"id": 22, "slug": "buy-indeed-employer-accounts", "name": "Indeed Employer Accounts", "cat": "Business", "price": "40", "min": "1", "desc": "Verified Indeed employer accounts for instant job posting and targeted candidate sourcing."}
]

DOMAIN = "https://pvadesk.com"

def build_html(p):
    s_prod = f'{{"@context":"https://schema.org","@type":"Product","name":"Verified {p["name"]}","description":"{p["desc"]}","brand":{{"@type":"Brand","name":"Pvadesk"}},"offers":{{"@type":"Offer","priceCurrency":"USD","price":"{p["price"]}","availability":"https://schema.org","url":"{DOMAIN}/products/{p["slug"]}/"}}}}'
    s_faq = f'{{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{{"@type":"Question","name":"How fast will I receive my {p["name"]} after payment?","acceptedAnswer":{{"@type":"Answer","text":"Orders for {p["name"]} are delivered automatically or within minutes after crypto confirmation."}}}},{{"@type":"Question","name":"Do you offer a replacement guarantee on {p["name"]}?","acceptedAnswer":{{"@type":"Answer","text":"Yes, every {p["name"]} order includes a replacement guarantee for any login or verification issue upon first check."}}}}]}}'
    return (
        '<!DOCTYPE html><html lang="en" class="dark"><head><meta charset="UTF-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1.0">'
        f'<title>Buy Verified {p["name"]} in Bulk — Instant Delivery | Pvadesk</title>'
        f'<meta name="description" content="Buy verified {p["name"]} starting at ${p["price"]}. {p["desc"]} Same-day delivery & replacement guarantee at Pvadesk.">'
        f'<link rel="canonical" href="{DOMAIN}/products/{p["slug"]}/">'
        '<script src="https://tailwindcss.com"></script>'
        f'<script type="application/ld+json">{s_prod}</script>'
        f'<script type="application/ld+json">{s_faq}</script>'
        '</head><body class="bg-[#0b0f19] text-gray-200 font-sans antialiased">'
        '<header class="border-b border-gray-800 bg-[#0b0f19]/90 sticky top-0 z-50">'
        '<div class="max-w-5xl mx-auto px-4 py-4 flex items-center justify-between">'
        '<a href="/" class="text-xl font-black text-white tracking-tight">PVADESK<span class="text-blue-500">.</span></a>'
        '<a href="/#catalog" class="text-xs font-bold px-3.5 py-2 rounded-lg bg-gray-800 hover:bg-gray-700 text-white">← All Accounts</a>'
        '</div></header><main class="max-w-4xl mx-auto px-4 py-12">'
        f'<nav class="text-xs text-gray-400 mb-6"><a href="/" class="hover:text-white">Home</a> / <a href="/#catalog" class="hover:text-white">{p["cat"]}</a> / <span class="text-gray-200">{p["name"]}</span></nav>'
        '<div class="bg-[#111827] border border-gray-800 rounded-2xl p-6 sm:p-8 mb-8">'
        f'<span class="inline-block px-3 py-1 rounded-full text-[11px] font-bold uppercase tracking-wider bg-blue-600/20 text-blue-400 mb-3">{p["cat"]}</span>'
        f'<h1 class="text-2xl sm:text-4xl font-black text-white mb-4">Buy Verified {p["name"]}</h1>'
        f'<p class="text-gray-400 text-sm sm:text-base leading-relaxed mb-6">{p["desc"]}</p>'
        '<div class="flex flex-wrap items-center justify-between gap-4 pt-6 border-t border-gray-800">'
        f'<div><span class="text-xs text-gray-400 block">Price per account (Min: {p["min"]})</span><span class="text-3xl font-black text-white">${p["price"]}</span></div>'
        f'<a href="/product.html?id={p["id"]}" class="px-6 py-3 rounded-xl bg-blue-600 hover:bg-blue-500 text-white font-bold text-sm transition">Order {p["name"]} Now →</a>'
        '</div></div><section class="bg-[#111827] border border-gray-800 rounded-2xl p-6 sm:p-8 mb-8">'
        f'<h2 class="text-xl font-bold text-white mb-4">Why Buy {p["name"]} from Pvadesk?</h2>'
        '<ul class="space-y-3 text-sm text-gray-300">'
        '<li>✓ <strong>Clean Residential IP Creation:</strong> Every account is registered on unique residential IPs for maximum stability.</li>'
        '<li>✓ <strong>Full Recovery Access:</strong> Includes primary login credentials, recovery email, and 2FA details where applicable.</li>'
        '<li>✓ <strong>Fast Crypto Checkout:</strong> Pay securely with USDT (TRC20/BEP20), BTC, or LTC with instant order processing.</li>'
        '<li>✓ <strong>Replacement Guarantee:</strong> Guaranteed working accounts verified prior to delivery.</li>'
        '</ul></section><section class="bg-[#111827] border border-gray-800 rounded-2xl p-6 sm:p-8">'
        '<h2 class="text-xl font-bold text-white mb-4">Frequently Asked Questions</h2><div class="space-y-4 text-sm">'
        f'<div><h3 class="font-bold text-white">How fast will I receive my {p["name"]} after payment?</h3><p class="text-gray-400 mt-1">Orders for {p["name"]} are delivered immediately after blockchain confirmation.</p></div>'
        f'<div><h3 class="font-bold text-white">Can I buy {p["name"]} in bulk?</h3><p class="text-gray-400 mt-1">Yes, bulk orders are supported with volume discounts for agencies and resellers.</p></div>'
                '</div></section></main><footer class="border-t border-gray-800 py-8 text-center text-xs text-gray-500">© 2026 Pvadesk.com — Bulk Verified Accounts & Digital Assets.</footer></body></html>'
    )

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

print("SUCCESS: All 22 SEO pages, sitemap.xml, and robots.txt generated for pvadesk.com!")

