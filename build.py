"""Static site generator for anjlocksmith.com.

    python3 build.py

out/site     production: root URLs, indexable, sitemap, forwarding pages for old WordPress URLs
out/staging  same pages, hidden from search engines, no analytics (for review on a temporary host)
out/preview  relative links, for the hosted Claude preview
"""
import hashlib, html, json, math, os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from content import PAGES, SITUATIONS  # noqa: E402

# ── Business facts: change them here, every page follows ──────────────────────
BASE = "https://anjlocksmith.com"
NAME = "ANJ Locksmith"
PHONE, TEL = "718-255-9998", "+17182559998"
EMAIL = "anjlocksmith@gmail.com"
STREET, ZIP = "209 Avenue F", "11218"
LAT, LNG = 40.6335503, -73.9761082
GOOGLE = "https://www.google.com/maps?cid=12250404142024483589"
GOOGLE_REVIEW = "https://search.google.com/local/writereview?placeid=ChIJCbTnnU9FwokRBeNXaKktAqo"
RATING, REVIEWS = 4.9, 42          # update as reviews come in
SINCE = 2010
ARRIVAL = "15 to 30 minutes"       # from ANJ's own FAQ
GTM_ID = ""                        # optional Tag Manager container
PIXEL_ID = "1179392891684571"      # Meta (Facebook) pixel / dataset "anjlocksmith.com"
GA_ID = "G-KVBJBJ2HFL"            # GA4 property "ANJ Locksmith - anjlocksmith.com" (israelhockey2021 account)
GSC_TAG = ""                       # Google Search Console verification code
# Callback form posts JSON to the anj-lead edge function (Supabase project "24 Hour Website").
# It emails every lead via Resend (from leads@simplyailive.com) to BOTH anjlocksmith@gmail.com and
# israelhockey2021@gmail.com. The recipient list lives in the function (TO), not here.
FORM_ENDPOINT = "https://qmuexcdukoqwyvdvplbt.supabase.co/functions/v1/anj-lead"
# Opening hours, 24h clock, Monday=0. Used by the schema and the live "open now" badge.
HOURS = {0: [("00:00", "24:00")], 1: [("00:00", "24:00")], 2: [("00:00", "24:00")], 3: [("00:00", "24:00")],
         4: [("00:00", "17:00")], 5: [("20:00", "24:00")], 6: [("00:00", "24:00")]}
HOURS_TEXT = "Sunday to Thursday: 24 hours. Friday: until 5 pm. Saturday: from 8 pm."
PROFILES = [("Google", GOOGLE), ("Yelp", ""), ("Facebook", ""), ("Instagram", "")]  # fill as they go live

SITE_BASE = os.environ.get("SITE_BASE", "/")
SHARE_V = hashlib.md5(open(os.path.join(HERE, "assets", "share.jpg"), "rb").read()).hexdigest()[:8]
ASSET_V = hashlib.md5(b"".join(open(os.path.join(HERE, "assets", f), "rb").read() for f in ("site.css", "site.js"))).hexdigest()[:8]

BUILT = {p["path"] for p in PAGES}
TITLES = {p["path"]: p.get("nav", p["h1"]) for p in PAGES}
SERVICES = [p for p in PAGES if p.get("kind") == "service"]
AREAS = [p for p in PAGES if p.get("kind") == "area"]
GUIDES = [p for p in PAGES if p.get("kind") == "guide"]
PAGES_BY = {p["path"]: p for p in PAGES}

ICONS = {
    "home": '<path d="M3 10.5 12 3l9 7.5"/><path d="M5 9v12h14V9"/><circle cx="12" cy="13.5" r="1.6"/><path d="M12 15v3"/>',
    "car": '<path d="M5 16V11l2-5h10l2 5v5"/><path d="M3 16h18v3H3z"/><circle cx="7.5" cy="19" r="1.5"/><circle cx="16.5" cy="19" r="1.5"/><path d="M5 11h14"/>',
    "key": '<circle cx="7.5" cy="12" r="4"/><path d="M11.5 12H21v3M17 12v3"/>',
    "cylinder": '<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="4.5"/><path d="M12 9.5v5"/>',
    "shield": '<path d="M12 3 4.5 6v5.5c0 4.6 3.2 8 7.5 9.5 4.3-1.5 7.5-4.9 7.5-9.5V6z"/><circle cx="12" cy="11" r="1.6"/><path d="M12 12.5V15"/>',
    "keypad": '<rect x="6" y="2.5" width="12" height="19" rx="2"/><path d="M9 7h.01M12 7h.01M15 7h.01M9 10.5h.01M12 10.5h.01M15 10.5h.01M9 14h.01M12 14h.01M15 14h.01"/><path d="M10 18h4"/>',
    "safe": '<rect x="3" y="3.5" width="18" height="16" rx="1.5"/><circle cx="12" cy="11.5" r="3.5"/><path d="M12 8v1.2M15.5 11.5h-1.2M12 15v-1.2M8.5 11.5h1.2M5 19.5v1.5M19 19.5v1.5"/>',
    "mailbox": '<rect x="3" y="3" width="18" height="18" rx="1"/><path d="M3 9h18M3 15h18M12 3v18"/><circle cx="9.5" cy="6" r=".6"/><circle cx="18.5" cy="6" r=".6"/>',
    "store": '<path d="M3 9V5h18v4"/><path d="M4 9v11h16V9"/><path d="M4 12h16M4 15h16M4 18h16"/>',
    "bolt": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "broken": '<path d="M5 11h14v10H5z"/><path d="M8 11V8a4 4 0 0 1 7.5-2"/><path d="M12 14v3"/><path d="m17.5 3 1 2.5M20.5 6l-2 .5"/>',
    "phone": '<path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2"/>',
    "star": '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/>',
    "pin": '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    "check": '<path d="m4 12.5 5 5L20 6.5"/>',
}


def icon(name, cls="ico"):
    return (f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>')


def miles(lat, lng):
    r = 3958.8
    p1, p2 = math.radians(LAT), math.radians(lat)
    dp, dl = p2 - p1, math.radians(lng - LNG)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(a))


class Ctx:
    def __init__(self, page, mode):
        self.page, self.mode = page, mode
        self.depth = page["path"].count("/")

    def url(self, path):
        if self.mode == "preview":
            return "../" * self.depth + path + "index.html"
        return SITE_BASE + path

    def asset(self, name):
        return ("../" * self.depth if self.mode == "preview" else SITE_BASE) + "assets/" + name

    def link(self, path, text, cls=""):
        c = f' class="{cls}"' if cls else ""
        if path in BUILT:
            cur = ' aria-current="page"' if path == self.page["path"] else ""
            return f'<a href="{self.url(path)}"{c}{cur}>{text}</a>'
        return f"<span>{text}</span>"

    def expand(self, s):
        s = re.sub(r"\[\[([^|\]]*)\|([^\]]+)\]\]", lambda m: self.link(m.group(1), m.group(2)), s)
        s = re.sub(r"\[([A-Z][A-Z0-9 $',:/.&-]{2,})\]", r'<mark class="todo">[\1]</mark>', s)
        s = re.sub(r"\{\{u:([^}]*)\}\}", lambda m: self.url(m.group(1)), s)
        s = re.sub(r"\{\{a:([^}]*)\}\}", lambda m: self.asset(m.group(1)), s)
        s = re.sub(r"\{\{i:(\w+)\}\}", lambda m: icon(m.group(1)), s)
        return (s.replace("{{tel}}", f'<a href="tel:{TEL}" data-call>{PHONE}</a>')
                 .replace("{{phone}}", PHONE).replace("{{arrival}}", ARRIVAL)
                 .replace("{{rating}}", str(RATING)).replace("{{reviews}}", str(REVIEWS))
                 .replace("{{years}}", str(2026 - SINCE)).replace("{{since}}", str(SINCE))
                 .replace("{{review_link}}", GOOGLE_REVIEW).replace("{{google}}", GOOGLE)
                 .replace("{{hours}}", HOURS_TEXT).replace("{{email}}", f'<a href="mailto:{EMAIL}">{EMAIL}</a>'))


def jsonld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>"


DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
BUSINESS = {
    "@context": "https://schema.org", "@type": "Locksmith", "@id": BASE + "/#business",
    "name": NAME, "url": BASE + "/", "telephone": "+1-" + PHONE, "email": EMAIL,
    "image": BASE + "/assets/share.jpg", "logo": BASE + "/assets/icon-512.png", "priceRange": "$$",
    "foundingDate": str(SINCE),
    "address": {"@type": "PostalAddress", "streetAddress": STREET, "addressLocality": "Brooklyn",
                "addressRegion": "NY", "postalCode": ZIP, "addressCountry": "US"},
    "geo": {"@type": "GeoCoordinates", "latitude": LAT, "longitude": LNG},
    "hasMap": GOOGLE,
    "openingHoursSpecification": [
        {"@type": "OpeningHoursSpecification", "dayOfWeek": DAYS[d], "opens": o, "closes": "23:59" if c == "24:00" else c}
        for d, spans in HOURS.items() for o, c in spans],
    "areaServed": {"@type": "City", "name": "Brooklyn", "sameAs": "https://en.wikipedia.org/wiki/Brooklyn"},
    "aggregateRating": {"@type": "AggregateRating", "ratingValue": RATING, "reviewCount": REVIEWS},
    "sameAs": [u for _, u in PROFILES if u],
}


def crumbs(ctx):
    parts = [p for p in ctx.page["path"].split("/") if p]
    trail, acc = [("", "Home")], ""
    for part in parts:
        acc += part + "/"
        if acc in TITLES:
            trail.append((acc, TITLES[acc]))
    parent = ctx.page.get("parent")
    if parent and parent in TITLES and len(trail) == 2:
        trail.insert(1, (parent, TITLES[parent]))
    return trail


def head(ctx):
    p = ctx.page
    out = [f"<title>{html.escape(p['title'])}</title>",
           f'<meta name="description" content="{html.escape(p["desc"], quote=True)}">']
    if ctx.mode == "preview":
        out.append('<meta name="robots" content="noindex">')
        out.append('<meta name="claude:search" content="Preview of the new ANJ Locksmith website, a Brooklyn locksmith. Navy and brass design with a tap-to-call header, a What happened? picker, service pages, Brooklyn neighborhood pages, reviews, FAQ and a callback form. A local business website for lead generation.">')
    else:
        # Link previews (texts, WhatsApp, Facebook) can use a friendlier title/description than search results.
        t = html.escape(p.get("og_title", p["title"]), quote=True)
        d = html.escape(p.get("og_desc", p["desc"]), quote=True)
        out += [f'<link rel="canonical" href="{BASE}/{p["path"]}">',
                '<meta property="og:type" content="website">', f'<meta property="og:site_name" content="{NAME}">',
                f'<meta property="og:url" content="{BASE}/{p["path"]}">', f'<meta property="og:title" content="{t}">',
                f'<meta property="og:description" content="{d}">', '<meta property="og:locale" content="en_US">',
                f'<meta property="og:image" content="{BASE}/assets/share.jpg?v={SHARE_V}">',
                f'<meta property="og:image:secure_url" content="{BASE}/assets/share.jpg?v={SHARE_V}">',
                '<meta property="og:image:type" content="image/jpeg">',
                '<meta property="og:image:width" content="1200">', '<meta property="og:image:height" content="630">',
                '<meta property="og:image:alt" content="ANJ Locksmith, Brooklyn locksmith. 4.9 on Google, since 2010. Call 718-255-9998.">',
                '<meta name="twitter:card" content="summary_large_image">', f'<meta name="twitter:title" content="{t}">',
                f'<meta name="twitter:description" content="{d}">', f'<meta name="twitter:image" content="{BASE}/assets/share.jpg?v={SHARE_V}">']
        if p.get("noindex"):
            out.append('<meta name="robots" content="noindex">')
        if GSC_TAG and p["path"] == "":
            out.append(f'<meta name="google-site-verification" content="{GSC_TAG}">')
    for f in ("barlow-condensed-latin-700-normal", "barlow-latin-400-normal"):
        out.append(f'<link rel="preload" href="{ctx.asset("fonts/" + f + ".woff2")}" as="font" type="font/woff2" crossorigin>')
    out += [f'<link rel="stylesheet" href="{ctx.asset("site.css")}?v={ASSET_V}">',
            f'<link rel="icon" href="{ctx.asset("favicon-32.png")}" sizes="32x32" type="image/png">',
            f'<link rel="apple-touch-icon" href="{ctx.asset("apple-touch-icon.png")}">',
            '<meta name="theme-color" content="#1B214A">']
    if ctx.mode == "site" and GTM_ID:
        out.append("<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':new Date().getTime(),event:'gtm.js'});"
                   "var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;"
                   f"j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);}})(window,document,'script','dataLayer','{GTM_ID}');</script>")
    if ctx.mode == "site" and GA_ID:
        out.append(f'<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>'
                   "<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}"
                   f"gtag('js',new Date());gtag('config','{GA_ID}');</script>")
    if ctx.mode == "site" and PIXEL_ID:
        out.append("<script>!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};"
                   "if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;"
                   "s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');"
                   f"fbq('init','{PIXEL_ID}');fbq('track','PageView');</script>"
                   f'<noscript><img height="1" width="1" style="display:none" src="https://www.facebook.com/tr?id={PIXEL_ID}&ev=PageView&noscript=1" alt=""></noscript>')
    if p["path"] in ("", "contact/", "about/", "reviews/"):
        out.append(jsonld(BUSINESS))
    if p["path"]:
        out.append(jsonld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": re.sub("<[^>]+>", "", name), "item": f"{BASE}/{path}"}
            for i, (path, name) in enumerate(crumbs(ctx))]}))
    if p.get("kind") == "service":
        out.append(jsonld({"@context": "https://schema.org", "@type": "Service", "name": p["nav"], "serviceType": p["nav"],
                           "provider": {"@id": BASE + "/#business"}, "url": f"{BASE}/{p['path']}",
                           "areaServed": {"@type": "City", "name": "Brooklyn"}, "description": p["desc"]}))
    if p.get("kind") == "area":
        out.append(jsonld({"@context": "https://schema.org", "@type": "Service", "name": f"Locksmith in {p['area']}, Brooklyn",
                           "serviceType": "Locksmith", "provider": {"@id": BASE + "/#business"}, "url": f"{BASE}/{p['path']}",
                           "areaServed": {"@type": "Place", "name": f"{p['area']}, Brooklyn, NY"}}))
    if p.get("faqs"):
        out.append(jsonld({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>|\\[\\[[^|]*\\||\\]\\]", "", a)}}
            for q, a in p["faqs"]]}))
    return "\n".join(out)


def nav_html(ctx):
    svc = "".join(f"<li>{ctx.link(s['path'], icon(s['icon']) + '<span>' + s['nav'] + '</span>')}</li>" for s in SERVICES)
    areas = "".join(f"<li>{ctx.link(a['path'], a['area'])}</li>" for a in AREAS)
    here = lambda paths: " here" if ctx.page["path"] in paths else ""
    return (f'<div class="nav-group{here([s["path"] for s in SERVICES] + ["services/"])}"><button type="button" class="nav-top" aria-expanded="false" aria-controls="sub-svc">Services<span class="caret" aria-hidden="true"></span></button>'
            f'<div class="nav-sub nav-sub-svc" id="sub-svc"><ul>{svc}</ul><p>{ctx.link("services/", "All locksmith services")}</p></div></div>'
            f'<div class="nav-group{here([a["path"] for a in AREAS] + ["areas/"])}"><button type="button" class="nav-top" aria-expanded="false" aria-controls="sub-area">Brooklyn areas<span class="caret" aria-hidden="true"></span></button>'
            f'<div class="nav-sub nav-sub-area" id="sub-area"><ul>{areas}</ul><p>{ctx.link("areas/", "All Brooklyn neighborhoods")}</p></div></div>'
            + ctx.link("pricing/", "Pricing", "nav-link") + ctx.link("reviews/", "Reviews", "nav-link")
            + ctx.link("about/", "About", "nav-link") + ctx.link("contact/", "Contact", "nav-link"))


def status_badge():
    return '<span class="status" data-status><i aria-hidden="true"></i><span>Open 24 hours Sunday to Thursday</span></span>'


def header(ctx):
    return f"""<a class="skip" href="#main">Skip to content</a>
<div class="topbar"><div class="wrap">{status_badge()}<span class="tb-area">{icon('pin','ico ico-s')} Brooklyn locksmith on Avenue F, Kensington</span><a class="tb-rating" href="{GOOGLE}" rel="noopener">{icon('star','ico ico-s')} {RATING} on Google &middot; {REVIEWS} reviews</a></div></div>
<header class="site-header"><div class="wrap">
<a class="logo" href="{ctx.url('')}"><img src="{ctx.asset('logo-sm.webp')}" alt="{NAME}, Brooklyn" width="336" height="120"></a>
<nav class="nav" id="site-nav" aria-label="Main">{nav_html(ctx)}</nav>
<a class="hdr-call" href="tel:{TEL}" data-call>{icon('phone')}<span><small>Call now</small>{PHONE}</span></a>
<button class="menu-toggle" type="button" aria-expanded="false" aria-controls="site-nav"><span class="menu-bars" aria-hidden="true"></span><span class="sr">Menu</span></button>
</div></header>"""


def situation_picker(ctx, heading="What happened?"):
    data = json.dumps([{**s, "body": ctx.expand(s["body"]), "price": ctx.expand(s["price"]),
                        "link": ctx.url(s["link"]) if s["link"] in BUILT else ""} for s in SITUATIONS], ensure_ascii=False)
    safe = data.replace("</", "<\\/")
    btns = "".join(f'<button type="button" data-sit="{i}" aria-pressed="false">{icon(s["icon"])}<span>{s["label"]}</span></button>'
                   for i, s in enumerate(SITUATIONS))
    return f"""<div class="picker" data-picker>
<p class="picker-h">{heading}</p>
<div class="picker-btns" role="group" aria-label="{heading}">{btns}</div>
<div class="picker-out" aria-live="polite" hidden></div>
<script type="application/json" data-sits>{safe}</script>
<p class="picker-foot">Or just call: <a href="tel:{TEL}" data-call>{PHONE}</a>. A real person answers.</p>
</div>"""


REAL_REVIEWS = [
    ("Mauricio M.", "Midwood / Ditmas Park", "It only took like 15 minutes to show up and Ely worked very hard to save the lock. Price is extremely reasonable and service is very professional."),
    ("J. F.", "Brooklyn", "My entrance door lock broke late in the evening, and they arrived within two hours. The technician replaced all the necessary hardware and expertly retrofitted my old security plate to fit the new lock."),
    ("Mitchell G.", "Brooklyn", "When I contacted them that I had been locked out, they responded promptly and had someone outside my door within minutes. In little time, they were able to pick the lock and let me in."),
    ("Natalie W.", "Brooklyn", "I'm saving this in my contacts for any more lock issues. Their service on the phone and in person were both great, communication was clear, he showed up super-fast and got everything done quickly."),
    ("Tania A.", "Brooklyn", "I lost my keys and needed to get in the house. I called and they were super reliable! Sent a technician right away and was warm and friendly."),
]


def review_cards(n=3, start=0):
    picks = (REAL_REVIEWS[start:] + REAL_REVIEWS[:start])[:n]
    stars = "".join(icon("star", "ico star") for _ in range(5))
    return "".join(f'<figure class="rev"><div class="stars" aria-label="5 out of 5 stars">{stars}</div><blockquote>{q}</blockquote>'
                   f'<figcaption><b>{n_}</b> &middot; Google review</figcaption></figure>' for n_, _, q in picks)


def reviews_band(ctx):
    start = sum(map(ord, ctx.page["path"])) % len(REAL_REVIEWS)
    return f"""<section class="band band-cream" aria-labelledby="rv-h"><div class="wrap">
<div class="band-head"><h2 id="rv-h">{RATING} stars from {REVIEWS} Google reviews</h2><a class="more" href="{GOOGLE}" rel="noopener">Read them on Google</a></div>
<div class="revs">{review_cards(3, start)}</div>
</div></section>"""


def callback(ctx):
    opts = "".join(f"<option>{s['label']}</option>" for s in SITUATIONS) + "<option>Something else</option>"
    return f"""<section class="band band-navy cb" id="callback" aria-labelledby="cb-h"><div class="wrap">
<div class="cb-copy">
<h2 id="cb-h">Locked out right now? Call. Planning ahead? Leave your number.</h2>
<p>For a lockout, calling is fastest: {ARRIVAL} is typical across our part of Brooklyn. For lock changes, upgrades and quotes, send the details and we call you back.</p>
<a class="btn btn-gold btn-xl" href="tel:{TEL}" data-call>{icon('phone')} Call {PHONE}</a>
<p class="cb-hours">{status_badge()}<br>{HOURS_TEXT}</p>
</div>
<form class="cb-form" data-form="{FORM_ENDPOINT}" novalidate>
<input type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true" class="hp">
<input type="hidden" name="page" value="/{ctx.page['path']}">
<div class="f2"><label>Name<input name="name" type="text" autocomplete="name" required></label>
<label>Phone<input name="phone" type="tel" autocomplete="tel" inputmode="tel" required></label></div>
<div class="f2"><label>What do you need?<select name="need">{opts}</select></label>
<label>Neighborhood or cross streets<input name="where" type="text" autocomplete="address-level3" placeholder="e.g. Kensington, E 3rd &amp; Ave C"></label></div>
<label><span>Anything we should know? <span class="opt">(optional)</span></span><textarea name="notes" rows="3" placeholder="Lock brand, door type, car make and year..."></textarea></label>
<button class="btn btn-blue" type="submit">Call me back</button>
<p class="form-msg" role="status" hidden></p>
<p class="fine">We only use your number to call you about this job.</p>
</form>
</div></section>"""


def footer(ctx):
    svc = "".join(f"<li>{ctx.link(s['path'], s['nav'])}</li>" for s in SERVICES)
    areas = "".join(f"<li>{ctx.link(a['path'], a['area'])}</li>" for a in AREAS)
    profiles = "".join(f'<li><a href="{u}" rel="noopener">{n}</a></li>' for n, u in PROFILES if u)
    return f"""<footer class="site-footer"><div class="wrap">
<div class="ft-brand"><a class="logo" href="{ctx.url('')}"><img src="{ctx.asset('logo-sm.webp')}" alt="{NAME}" width="336" height="120" loading="lazy"></a>
<p>Locksmith for Brooklyn homes, cars and businesses since {SINCE}.</p>
<p class="ft-nap"><b>{NAME}</b><br>{STREET}<br>Brooklyn, NY {ZIP}<br><a href="tel:{TEL}" data-call>{PHONE}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p>
<p class="ft-hours">{HOURS_TEXT}</p></div>
<div><p class="ft-h">Services</p><ul>{svc}<li>{ctx.link('emergency-locksmith-brooklyn/', '24-hour emergency locksmith')}</li></ul></div>
<div><p class="ft-h">Brooklyn neighborhoods</p><ul>{areas}<li>{ctx.link('areas/', 'All of Brooklyn')}</li></ul></div>
<div><p class="ft-h">ANJ Locksmith</p><ul><li>{ctx.link('about/', 'About us')}</li><li>{ctx.link('pricing/', 'Pricing')}</li><li>{ctx.link('reviews/', 'Reviews')}</li><li>{ctx.link('faq/', 'FAQ')}</li><li>{ctx.link('guides/', 'Guides')}</li><li>{ctx.link('contact/', 'Contact')}</li><li>{ctx.link('privacy/', 'Privacy')}</li></ul>
<p class="ft-h">Find us</p><ul>{profiles}</ul></div>
</div><div class="wrap ft-base"><p>&copy; 2026 {NAME}. Brooklyn, New York.</p><p>Sister company: <a href="https://jacobintercom.com/" rel="noopener">Jacob Intercom</a>, building intercoms and access control.</p></div></footer>
<div class="callbar"><a class="btn btn-gold" href="tel:{TEL}" data-call>{icon('phone')} Call {PHONE}</a><a class="btn btn-ghost" href="#callback">Callback</a></div>
<script>window.ANJ_HOURS={json.dumps({str(k): v for k, v in HOURS.items()})}</script>
<script src="{ctx.asset('site.js')}?v={ASSET_V}" defer></script>"""


def related_html(ctx, items):
    return "".join(f"<li>{ctx.link(path, text)}</li>" for path, text in items)


def article(ctx):
    p = ctx.page
    trail = crumbs(ctx)
    bc = '<span aria-hidden="true">/</span>'.join(
        f'<a href="{ctx.url(path)}">{name}</a>' if i < len(trail) - 1 else f'<span aria-current="page">{name}</span>'
        for i, (path, name) in enumerate(trail))
    facts = "".join(f"<li>{icon('check','ico ico-s')}{ctx.expand(f)}</li>" for f in p.get("facts", []))
    faqs = ""
    if p.get("faqs"):
        items = "".join(f"<details><summary>{q}</summary><div>{ctx.expand(a)}</div></details>" for q, a in p["faqs"])
        faqs = f'<h2 id="faq">Questions people ask us</h2><div class="faq">{items}</div>'
    rel = p.get("related", [])
    rel = f'<p class="aside-h">Related</p><ul class="linklist">{related_html(ctx, rel)}</ul>' if rel else ""
    hero_ico = f'<span class="hero-ico">{icon(p["icon"])}</span>' if p.get("icon") else ""
    extra = ""
    if p.get("kind") == "area":
        d = miles(p["lat"], p["lng"])
        extra = f'<li>{icon("pin","ico ico-s")}About {d:.1f} miles from our shop on Avenue F</li>'
    return f"""<section class="hero hero-page"><div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb">{bc}</nav>
<div class="hero-grid">
<div class="hero-copy">{hero_ico}<h1>{p['h1']}</h1>
<p class="lead">{ctx.expand(p['lead'])}</p>
<ul class="chips">{facts}{extra}</ul>
<div class="btn-row"><a class="btn btn-gold btn-xl" href="tel:{TEL}" data-call>{icon('phone')} Call {PHONE}</a><a class="btn btn-ghost" href="#callback">Request a callback</a></div>
</div></div></div></section>
<div class="article"><div class="wrap">
<article class="prose">{ctx.expand(p['body'])}{faqs}</article>
<aside class="aside" aria-label="Call ANJ Locksmith">
<div class="aside-card">
{status_badge()}
<p class="aside-big">{p.get('aside_head', 'A Brooklyn locksmith, not a call center')}</p>
<p>{ctx.expand(p.get('aside_text', 'Call and you talk to ANJ, on Avenue F. We ask a few questions, give you the price, and tell you when the tech will be there.'))}</p>
<a class="btn btn-gold" href="tel:{TEL}" data-call>{icon('phone')} {PHONE}</a>
<a class="btn btn-line" href="#callback">Request a callback</a>
<p class="aside-rating"><a href="{GOOGLE}" rel="noopener">{''.join(icon('star','ico star') for _ in range(5))} <span>{RATING} from {REVIEWS} Google reviews</span></a></p>
</div>
{rel}
</aside>
</div></div>"""


def render(page, mode):
    ctx = Ctx(page, mode)
    main = ctx.expand(page["html"]) if page.get("html") else article(ctx)
    main = main.replace("<!--picker-->", situation_picker(ctx)).replace("<!--reviews-all-->", review_cards(5))
    if "AREA_GRID" in main:
        grid = "".join(f'<a href="{ctx.url(a["path"])}">{a["area"]}<small>{miles(a["lat"], a["lng"]):.1f} mi</small></a>'
                       for a in sorted(AREAS, key=lambda a: miles(a["lat"], a["lng"])))
        main = main.replace("AREA_GRID", grid)
    if "SVC_GRID" in main:
        em = PAGES_BY["emergency-locksmith-brooklyn/"]
        grid = "".join(f'<a class="svc{" svc-em" if s is em else ""}" href="{ctx.url(s["path"])}">{icon(s["icon"])}<h3>{s["nav"]}</h3><p>{ctx.expand(s["desc"].split(". ")[0])}.</p><span class="more">Details</span></a>'
                       for s in [em] + SERVICES)
        main = main.replace("SVC_GRID", grid)
    tail = ("" if page.get("no_reviews") else reviews_band(ctx)) + ("" if page.get("no_form") else callback(ctx))
    body = header(ctx) + '\n<main id="main">' + main + tail + "</main>\n" + footer(ctx)
    return ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
            + head(ctx) + "\n</head>\n<body>\n" + body + "\n</body>\n</html>\n")


# Old WordPress URLs -> new pages. GitHub Pages has no server redirects, so each gets a forwarding page.
REDIRECTS = {
    "/about-us/": "/about/",
    "/blog-page/": "/guides/",
    "/team/": "/about/",
    "/sample-page/": "/",
    "/how-to-choose-the-right-smart-lock-for-your-home/": "/smart-lock-installation-brooklyn/",
    "/upgrade-your-front-door-lock-with-a-quality-deadbolt/": "/high-security-locks-brooklyn/",
    "/common-reasons-why-you-need-anj-locksmith-you-can-rely-on/": "/",
    "/category/locksmith-article/": "/guides/",
    "/tag/locksmith/": "/guides/",
    "/author/26701pwpadmin/": "/about/",
    "/gutenverse-form/form-action/": "/contact/",
    "/gutenverse-form/form-appointment/": "/contact/",
    "/products/": "/",
}


def forwarding_page(dst):
    return ('<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Moved</title>'
            f'<link rel="canonical" href="{BASE}{dst}"><meta http-equiv="refresh" content="0; url={dst}">'
            f'<meta name="robots" content="noindex"></head><body><p>This page moved to <a href="{dst}">{BASE}{dst}</a>.</p></body></html>')


def main():
    out = os.path.join(HERE, "out")
    shutil.rmtree(out, ignore_errors=True)
    for mode in ("site", "preview"):
        root = os.path.join(out, mode)
        shutil.copytree(os.path.join(HERE, "assets"), os.path.join(root, "assets"))
        for page in PAGES:
            d = os.path.join(root, page["path"])
            os.makedirs(d, exist_ok=True)
            open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(render(page, mode))
    root = os.path.join(out, "site")
    shutil.copy(os.path.join(root, "404", "index.html"), os.path.join(root, "404.html"))
    for src, dst in REDIRECTS.items():
        d = os.path.join(root, src.strip("/"))
        if not os.path.exists(os.path.join(d, "index.html")):
            os.makedirs(d, exist_ok=True)
            open(os.path.join(d, "index.html"), "w").write(forwarding_page(dst))
    urls = "".join(f"<url><loc>{BASE}/{p['path']}</loc></url>" for p in PAGES if not p.get("noindex"))
    open(os.path.join(root, "sitemap.xml"), "w").write(
        f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>')
    open(os.path.join(root, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    open(os.path.join(root, ".nojekyll"), "w").write("")
    # staging: hidden copy for review
    stg = os.path.join(out, "staging")
    shutil.copytree(root, stg)
    fbp = re.compile(r"<script>!function\(f,b,e,v,n,t,s\).*?</script><noscript><img[^>]*facebook\.com/tr[^>]*></noscript>", re.S)
    gtm = re.compile(r"<script>\(function\(w,d,s,l,i\).*?</script>|<script async src=\"https://www.googletagmanager.com/gtag/js[^<]*</script><script>window.dataLayer.*?</script>", re.S)
    for dp, _, fs in os.walk(stg):
        for f in fs:
            if f.endswith(".html"):
                fp = os.path.join(dp, f)
                t = fbp.sub("", gtm.sub("", open(fp, encoding="utf-8").read())).replace("<head>\n", '<head>\n<meta name="robots" content="noindex, nofollow">\n', 1)
                open(fp, "w", encoding="utf-8").write(t)
    open(os.path.join(stg, "robots.txt"), "w").write("User-agent: *\nDisallow: /\n")
    os.remove(os.path.join(stg, "sitemap.xml"))
    words = {p["path"] or "/": len(re.sub("<[^>]+>", " ", p.get("html") or p["body"]).split()) for p in PAGES}
    print(len(PAGES), "pages,", sum(words.values()), "words")
    for k, w in words.items():
        print(f"  {w:5d}  {k}")


if __name__ == "__main__":
    main()
