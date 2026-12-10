"""Pricing, reviews, about, FAQ, contact, guides, privacy, 404."""
from pagedefs import page

# ───────────── Pricing (how it works; ANJ doesn't publish prices) ─────────────
page(path="pricing/", nav="Pricing", icon="check",
     title="Locksmith Prices Brooklyn | How Our Pricing Works | ANJ",
     desc="How ANJ Locksmith prices jobs in Brooklyn: the full price on the phone before anyone drives over, and no bait-and-switch service fees.",
     h1="How our pricing works",
     lead="You get the price on the phone, before anyone drives over. No \"$19 service call\" that turns into hundreds at the door. Call {{tel}} and ask.",
     facts=["Price before we drive over", "Pay when the job is done", "No bait-and-switch fees"],
     body="""
<h2>Why we don't list prices on the website</h2>
<p>Two lockouts can be very different jobs. A spring latch on a standard knob takes a minute. A Medeco deadbolt with a police lock behind it takes a lot longer and sometimes a new cylinder. Any website price is either too low to be honest or too high to be fair. So we ask a few questions and quote <i>your</i> job.</p>
<h2>What changes the price</h2>
<ul>
<li><b>The lock.</b> Standard, high-security (Medeco, Mul-T-Lock), police lock, mortise lock, smart lock.</li>
<li><b>The job.</b> Opening a door, rekeying it, replacing the lock, or all three.</li>
<li><b>Parts.</b> A rekey reuses your lock. A new high-security cylinder or a smart lock is a part you're buying.</li>
<li><b>Time of day.</b> Late-night calls can cost more than daytime calls.</li>
<li><b>For cars:</b> make, model and year, and whether a key needs programming.</li>
</ul>
<h2>What you can count on</h2>
<ul class="ticks">
<li>The price we give on the phone is the price for the job we described.</li>
<li>If something changes once we see the lock, we tell you and you decide, before any extra work.</li>
<li>You pay when the job is done and you've tested the keys.</li>
</ul>
<div class="callout warn"><h3>The Brooklyn locksmith scam to watch for</h3><p>Some ads quote a tiny "service call" price on the phone. When the locksmith arrives, the lock "has to be drilled" and the bill is many times higher. If a price sounds too low, ask: "Is that the total for opening my door?" Read our [[guides/avoid-locksmith-scams-brooklyn/|guide to avoiding locksmith scams]].</p></div>
""",
     faqs=[("Can you give me a price by text?", "Yes. Text or send a photo of the lock and we'll quote it. For lockouts, calling is faster."),
           ("Do you charge if you can't open the door?", "Ask us on the phone. We'll explain exactly what you pay in every case before we come.")],
     related=[("guides/avoid-locksmith-scams-brooklyn/", "How to avoid locksmith scams"), ("lock-change-brooklyn/", "Rekey or replace?"),
              ("faq/", "FAQ")])

# ───────────── Reviews ─────────────
REVIEWS = """
<section class="hero hero-page"><div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><a href="{{u:}}">Home</a><span aria-hidden="true">/</span><span aria-current="page">Reviews</span></nav>
<div class="hero-copy"><h1>{{rating}} stars from {{reviews}} Google reviews</h1>
<p class="lead">What Brooklyn customers say about ANJ Locksmith, in their words. Every review below is from our Google profile.</p>
<div class="btn-row"><a class="btn btn-gold" href="{{google}}" rel="noopener">Read all reviews on Google</a><a class="btn btn-ghost" href="{{review_link}}" rel="noopener">Leave us a review</a></div></div>
</div></section>
<section class="band band-cream"><div class="wrap"><div class="revs revs-cols"><!--reviews-all--></div></div></section>
<section class="band"><div class="wrap" style="max-width:860px">
<h2 style="margin-bottom:16px">Used ANJ Locksmith?</h2>
<p>A review takes a minute and helps your neighbors find a locksmith they can trust instead of a call center. Thank you.</p>
<p style="margin-top:20px"><a class="btn btn-blue" href="{{review_link}}" rel="noopener">Write a Google review</a></p>
</div></section>
"""
page(path="reviews/", nav="Reviews", html=REVIEWS, no_reviews=True,
     title="ANJ Locksmith Reviews | 4.9 Stars on Google | Brooklyn",
     desc="Read ANJ Locksmith reviews from Brooklyn customers. 4.9 stars on Google for lockouts, lock changes and fast, friendly service.",
     h1="ANJ Locksmith reviews")

# ───────────── About ─────────────
ABOUT = """
<section class="hero hero-page"><div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><a href="{{u:}}">Home</a><span aria-hidden="true">/</span><span aria-current="page">About</span></nav>
<div class="hero-copy"><h1>A Brooklyn locksmith on Avenue F</h1>
<p class="lead">ANJ Locksmith has been opening, fixing and changing locks in Brooklyn since {{since}}. Same shop, same phone number, same people.</p></div>
</div></section>
<section class="band"><div class="wrap owner">
<img src="{{a:img/jacob.webp}}" alt="Jacob, owner of ANJ Locksmith" width="900" height="1350">
<div class="stack prose" style="max-width:none">
<h2 style="margin-top:0">Who we are</h2>
<p>ANJ Locksmith is a family business run by Jacob out of 209 Avenue F, off Ocean Parkway in Kensington. Jacob has spent more than 35 years on Brooklyn doors and building entrances through his first company, <a href="https://jacobintercom.com/" rel="noopener">Jacob Intercom</a>, which installs and repairs intercoms for apartment buildings across New York. ANJ Locksmith is the other half of that work: the locks themselves.</p>
<p>We stay in Brooklyn on purpose. A locksmith who covers "all of New York" is a locksmith who's 45 minutes away. Staying in one borough is how we keep arrival times to {{arrival}} in our part of it.</p>
<h2>How we work</h2>
<ul class="ticks">
<li><b>A real person answers.</b> Not a national lead line that sells your call to whoever bids.</li>
<li><b>The price on the phone first.</b> Before anyone drives over.</li>
<li><b>No-damage entry first.</b> Drilling only when there's no other way, and only after we tell you.</li>
<li><b>We check ID or proof of address</b> before opening any home, car, business or safe.</li>
<li><b>We tell you when you don't need us.</b> If your landlord has a key, or the fix is a $5 battery, we'll say so.</li>
</ul>
<h2>Our hours</h2>
<p>{{hours}} Outside those hours, [[contact/|request a callback]] and we'll call you when we open.</p>
</div>
</div></section>
"""
page(path="about/", nav="About", html=ABOUT,
     title="About ANJ Locksmith | Family Locksmith in Kensington, Brooklyn",
     desc="ANJ Locksmith is a family-run Brooklyn locksmith at 209 Avenue F, Kensington, since 2010. Sister company of Jacob Intercom.",
     h1="About ANJ Locksmith")

# ───────────── FAQ ─────────────
FAQS = [
    ("How fast can you get to me?", "{{arrival}} is typical in central and south Brooklyn: Kensington, Borough Park, Midwood, Ditmas Park, Flatbush, Windsor Terrace and Park Slope. Further neighborhoods take a little longer. We give you a real time on the phone."),
    ("What are your hours?", "{{hours}}"),
    ("How much does a locksmith cost?", "It depends on the lock, the job and the time of day. We give you the full price on the phone before anyone drives over. [[pricing/|How our pricing works]]."),
    ("Do you work outside Brooklyn?", "No. Brooklyn only. That's how we keep arrival times short."),
    ("Will you damage my door to open it?", "For most locks, no. We pick or bypass the lock. Drilling is a last resort and we tell you before we do it."),
    ("What do I need to show you?", "ID with the address, or a lease, bill or mail with your name. For cars, registration and ID. For safes, proof of ownership. If it's all locked inside, we check once we've opened the door."),
    ("Can you make a key without the original?", "For cars, yes: we cut and program a new key at the car. For homes, we usually rekey the lock instead, which gives you new keys and stops any lost ones working."),
    ("Do you rekey locks and copy keys?", "Yes. We rekey locks of all common brands and cut keys for the locks we work on, including restricted high-security keys for the people you authorize."),
    ("Should I rekey or replace my locks?", "Rekey if the lock is in good shape and you just want old keys to stop working. Replace if it's worn, damaged or you want an upgrade. [[lock-change-brooklyn/|More on rekey vs replace]]."),
    ("Do you install smart locks?", "Yes, and we fix them. [[smart-lock-installation-brooklyn/|Smart lock installation]]."),
    ("Do you work with landlords and property managers?", "Yes: turnovers, mailbox locks, building entrances and master keys. For intercoms and fobs, our sister company Jacob Intercom handles it."),
    ("How do I pay?", "You pay when the job is done and you've tested the keys. Ask on the phone which payment methods the locksmith can take for your job."),
]
FAQ_HTML = "".join(f"<details><summary>{q}</summary><div>{a}</div></details>" for q, a in FAQS)
FAQ = """
<section class="hero hero-page"><div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><a href="{{u:}}">Home</a><span aria-hidden="true">/</span><span aria-current="page">FAQ</span></nav>
<div class="hero-copy"><h1>Locksmith questions, answered</h1>
<p class="lead">The things Brooklyn customers ask us most. Don't see yours? Call {{tel}}.</p></div>
</div></section>
<section class="band"><div class="wrap" style="max-width:900px"><div class="faq">""" + FAQ_HTML + """</div></div></section>
"""
page(path="faq/", nav="FAQ", html=FAQ, faqs=FAQS,
     title="Locksmith FAQ Brooklyn | Arrival Times, Prices, Lockouts | ANJ",
     desc="Answers to common locksmith questions in Brooklyn: how fast we arrive, pricing, lockouts, rekeying, car keys and what ID to have ready.",
     h1="Locksmith FAQ")

# ───────────── Contact ─────────────
CONTACT = """
<section class="hero hero-page"><div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><a href="{{u:}}">Home</a><span aria-hidden="true">/</span><span aria-current="page">Contact</span></nav>
<div class="hero-copy"><h1>Call ANJ Locksmith</h1>
<p class="lead">The fastest way to get a locksmith is to call {{tel}}. For anything that can wait, request a callback below.</p>
<div class="btn-row"><a class="btn btn-gold btn-xl" href="tel:+17182559998" data-call>{{i:phone}} Call 718-255-9998</a></div></div>
</div></section>
<section class="band"><div class="wrap home-areas">
<div class="prose" style="max-width:none">
<h2 style="margin-top:0">ANJ Locksmith</h2>
<p>209 Avenue F<br>Brooklyn, NY 11218</p>
<p>Phone: {{tel}}<br>Email: {{email}}</p>
<h3>Hours</h3>
<p>{{hours}}</p>
<p>Our locksmiths are usually out on jobs, so please call before visiting the shop.</p>
<p><a class="more" href="{{google}}" rel="noopener">Directions on Google Maps</a></p>
</div>
<div><img src="{{a:img/jacob-phone.webp}}" alt="Jacob of ANJ Locksmith answering the phone" width="634" height="628" style="border-radius:14px;max-width:420px"></div>
</div></section>
"""
page(path="contact/", nav="Contact", html=CONTACT,
     title="Contact ANJ Locksmith | 718-255-9998 | 209 Avenue F, Brooklyn",
     desc="Call ANJ Locksmith at 718-255-9998 or request a callback. 209 Avenue F, Brooklyn, NY 11218. Open 24 hours Sunday to Thursday.",
     h1="Contact ANJ Locksmith")

# ───────────── Guides ─────────────
page(path="guides/locked-out-brooklyn-apartment/", nav="Locked out of your apartment", kind="guide", parent="guides/", icon="home",
     title="Locked Out of Your Brooklyn Apartment? What to Do | ANJ",
     desc="Locked out of your apartment in Brooklyn? What to do first, who to call, what a locksmith should ask you, and how to avoid paying too much.",
     h1="Locked out of your Brooklyn apartment? Do this.",
     lead="A calm, step-by-step plan from a Brooklyn locksmith, including the free options to try before you call anyone.",
     facts=["5-minute read", "Written by a Brooklyn locksmith"],
     body="""
<h2>1. Check the free options first</h2>
<ul>
<li><b>Every other door and window you can safely reach.</b> Back door, yard door, a ground-floor window you left open. Don't climb fire escapes or balconies.</li>
<li><b>Anyone with a spare.</b> Roommate, partner, family, a neighbor, your dog walker.</li>
<li><b>Your super or landlord.</b> In many Brooklyn buildings the super has a key to every apartment, or the landlord does. It's worth a call before you pay anyone.</li>
</ul>
<h2>2. If you need a locksmith, call a local one</h2>
<p>Search results are full of ads for "local" locksmiths that are really national call centers. They take your call, then sell the job to whoever is free, which is how a "$19 lockout" turns into a large bill. Signs of a real local locksmith:</p>
<ul class="ticks">
<li>A real street address in Brooklyn, with a Google profile and reviews that mention real neighborhoods.</li>
<li>They answer with the business name, not "locksmith service."</li>
<li>They give you a full price for your job on the phone, not just a "service call" fee.</li>
</ul>
<h2>3. What a good locksmith will ask you</h2>
<ol><li>Your address and which door.</li><li>What kind of lock, if you know (deadbolt, police lock, a brand name).</li><li>Whether the keys are inside or lost.</li><li>A phone number that will be with you.</li></ol>
<p>And when they arrive, they should ask for ID or proof you live there. If they don't, that's a red flag, not a convenience.</p>
<h2>4. While you wait</h2>
<p>Stay somewhere warm and safe nearby, and keep your phone on. If your ID is inside, tell the locksmith. They'll check it once the door is open.</p>
<h2>5. Should you change the lock afterwards?</h2>
<p>If the keys are safe inside: no. If they're lost, and especially if your address or a building fob was on the ring: have the lock [[lock-change-brooklyn/|rekeyed]] while the locksmith is there. Renters, check your lease and tell your landlord.</p>
<h2>6. Make next time easier</h2>
<ul><li>Leave a spare with someone you trust who lives nearby.</li><li>Save a local locksmith's number in your phone now, before you need it.</li><li>Consider a [[smart-lock-installation-brooklyn/|keypad lock]] if you get locked out often.</li></ul>
<div class="inline-cta"><p>Locked out right now?</p><a class="btn btn-gold" href="tel:+17182559998" data-call>Call 718-255-9998</a></div>
""",
     related=[("lockout-service-brooklyn/", "Lockout service"), ("guides/avoid-locksmith-scams-brooklyn/", "How to avoid locksmith scams"),
              ("emergency-locksmith-brooklyn/", "24-hour emergency locksmith")])

page(path="guides/avoid-locksmith-scams-brooklyn/", nav="How to avoid locksmith scams", kind="guide", parent="guides/", icon="shield",
     title="How to Avoid Locksmith Scams in Brooklyn | ANJ Locksmith",
     desc="How the Brooklyn locksmith scam works, the warning signs on the phone and at the door, and what to do if you've been overcharged.",
     h1="How to avoid locksmith scams in Brooklyn",
     lead="The \"cheap locksmith\" ad that turns into a huge bill at the door is one of the most common scams in New York. Here's how it works and how to avoid it.",
     facts=["5-minute read", "Written by a Brooklyn locksmith"],
     body="""
<h2>How the scam works</h2>
<ol>
<li>You search "locksmith near me" and call a number from an ad or a listing with a generic name.</li>
<li>The person who answers is a call center, often out of state. They quote a very low "service call" price.</li>
<li>Someone arrives, often in an unmarked car. They say your lock is "high-security" and has to be drilled.</li>
<li>They drill a lock that could have been picked, install a cheap replacement, and present a bill many times the quoted price. Cash only, please.</li>
</ol>
<h2>Warning signs on the phone</h2>
<ul>
<li>They answer "locksmith" or "locksmith service" instead of a business name.</li>
<li>They won't give you a full price for the job, just a "service fee" or "starting at."</li>
<li>They can't tell you where they're based, or the address is a mailbox or a random building.</li>
</ul>
<h2>Warning signs at the door</h2>
<ul>
<li>The price suddenly goes up before they've even tried to open the lock.</li>
<li>They go straight to drilling a standard lock.</li>
<li>They don't ask for ID or proof you live there.</li>
<li>No business name on the invoice, or no invoice at all.</li>
</ul>
<h2>How to protect yourself</h2>
<ul class="ticks">
<li>Find a locksmith with a real Brooklyn address and a Google profile with real reviews.</li>
<li>Ask on the phone: "What's the total price for opening my door?" Write it down.</li>
<li>If the price changes at the door, you can say no and send them away before any work starts.</li>
<li>Get an itemized invoice with the business name and address.</li>
<li>Pay by card when you can. It's easier to dispute.</li>
</ul>
<h2>If you've already been overcharged</h2>
<p>Keep the invoice, the phone number you called and any texts. Dispute the charge with your card company, and file a complaint with the NYC Department of Consumer and Worker Protection (call 311) and with the New York State Attorney General's office. Leave an honest review so the next person sees it.</p>
<div class="callout"><h3>Our approach</h3><p>ANJ Locksmith is at 209 Avenue F in Kensington. We answer as ANJ Locksmith, give you the price on the phone before we drive over, check ID on every lockout, and only drill when there's no other way, after telling you. [[pricing/|How our pricing works]].</p></div>
""",
     related=[("pricing/", "How our pricing works"), ("guides/locked-out-brooklyn-apartment/", "Locked out of your apartment"),
              ("reviews/", "Our Google reviews")])

GUIDES = """
<section class="hero hero-page"><div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><a href="{{u:}}">Home</a><span aria-hidden="true">/</span><span aria-current="page">Guides</span></nav>
<div class="hero-copy"><h1>Locksmith guides for Brooklyn</h1>
<p class="lead">Straight answers from a Brooklyn locksmith about locks, keys and lockouts.</p></div>
</div></section>
<section class="band"><div class="wrap" style="max-width:900px"><div class="guide-list">
<a href="{{u:guides/locked-out-brooklyn-apartment/}}"><h3>Locked out of your Brooklyn apartment? Do this.</h3><p>The free options to try first, who to call, and what a good locksmith should ask you.</p></a>
<a href="{{u:guides/avoid-locksmith-scams-brooklyn/}}"><h3>How to avoid locksmith scams in Brooklyn</h3><p>How the "cheap locksmith" scam works, the warning signs, and what to do if you've been overcharged.</p></a>
<a href="{{u:lock-change-brooklyn/}}"><h3>Rekey or replace your locks?</h3><p>When rekeying is enough, and when a new or high-security lock is worth it.</p></a>
<a href="{{u:high-security-locks-brooklyn/}}"><h3>What makes a lock high-security</h3><p>Pick and bump resistance, drill and snap resistance, and keys that can't be copied.</p></a>
</div></div></section>
"""
page(path="guides/", nav="Guides", html=GUIDES,
     title="Locksmith Guides & Tips | Brooklyn | ANJ Locksmith",
     desc="Guides from a Brooklyn locksmith: what to do when you're locked out, how to avoid locksmith scams, rekey vs replace, and high-security locks.",
     h1="Locksmith guides")

# ───────────── Privacy and 404 ─────────────
PRIVACY = """
<section class="hero hero-page"><div class="wrap"><div class="hero-copy"><h1>Privacy</h1></div></div></section>
<section class="band"><div class="wrap prose">
<p>If you send us a callback request, we receive your name, phone number, neighborhood and the details you type, by email. We use them only to contact you about your request. We don't sell or share them.</p>
<p>This website may use basic analytics (Google Analytics through Google Tag Manager) to count visits and calls. It doesn't identify you personally. We also use a Meta (Facebook) pixel, so if you visit from Facebook or Instagram, Meta may show you our ads later. You can turn that off in your Facebook ad settings.</p>
<p>Questions: {{email}} or {{tel}}.</p>
</div></section>
"""
page(path="privacy/", nav="Privacy", html=PRIVACY, no_reviews=True, no_form=True,
     title="Privacy | ANJ Locksmith", desc="Privacy policy for anjlocksmith.com.", h1="Privacy")

NOTFOUND = """
<section class="notfound"><div class="wrap">
<h1>Page not found</h1>
<p class="band-sub" style="margin-inline:auto">The page may have moved when we rebuilt the site. If you need a locksmith, the quickest thing is to call.</p>
<div class="btn-row"><a class="btn btn-gold btn-xl" href="tel:+17182559998" data-call>{{i:phone}} Call 718-255-9998</a><a class="btn btn-line" href="{{u:}}">Go to the home page</a></div>
</div></section>
"""
page(path="404/", nav="Not found", html=NOTFOUND, noindex=True, no_reviews=True,
     title="Page not found | ANJ Locksmith", desc="Page not found.", h1="Page not found")
