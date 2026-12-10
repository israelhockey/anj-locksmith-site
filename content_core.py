"""Home page, the "What happened?" picker, emergency page and services hub."""
from pagedefs import page

# ───────────── "What happened?" picker: home page and emergency page ─────────────
SITUATIONS = [
    dict(icon="home", label="Locked out of home", title="Locked out of your house or apartment",
         body="<ul><li>Stay where you are and call. Tell us the address and the kind of lock if you know it (deadbolt, police lock, Medeco, Mul-T-Lock).</li>"
              "<li>Most doors open without drilling. We pick or bypass the lock, so your lock and door stay as they were.</li>"
              "<li>Have ID or something showing the address ready, like a lease, a bill or mail. We check before we open any door.</li></ul>",
         price="Typical arrival {{arrival}}. You get the price on the phone before anyone drives over.",
         link="lockout-service-brooklyn/"),
    dict(icon="car", label="Locked out of car", title="Locked out of your car",
         body="<ul><li>Tell us the make, model and year, and where the car is parked.</li>"
              "<li>We open cars without damage to the door, the window or the alarm.</li>"
              "<li>If the keys are lost rather than locked inside, we can cut and program a new key at the car.</li></ul>",
         price="Have the registration or ID handy. It's usually in the glovebox, which we can get to once the door is open.",
         link="car-locksmith-brooklyn/"),
    dict(icon="key", label="Lost my keys", title="Lost your keys",
         body="<ul><li>If the keys had your address on them, or might be in someone else's hands, get the locks rekeyed or changed the same day.</li>"
              "<li>Rekeying keeps the lock you have and makes the old keys useless. It's the quicker, cheaper option.</li>"
              "<li>Lost car keys: we cut and program a replacement at the car, without a tow to the dealer.</li></ul>",
         price="We'll ask what's on the keyring so we bring the right parts the first time.",
         link="lock-change-brooklyn/"),
    dict(icon="broken", label="Lock broken or key stuck", title="Broken lock, or a key that's stuck or snapped",
         body="<ul><li>Don't force it. Pulling on a stuck key or jamming in pliers usually snaps the key deeper into the cylinder.</li>"
              "<li>We extract broken keys, free up seized cylinders and fix loose or misaligned locks.</li>"
              "<li>If the lock is finished, we replace it on the spot with a better one.</li></ul>",
         price="Tell us whether the door is locked or unlocked right now. It changes what we bring.",
         link="lock-repair-brooklyn/"),
    dict(icon="cylinder", label="Change my locks", title="Change or rekey your locks",
         body="<ul><li>Moved in, a tenant moved out, a roommate or ex still has keys, or there's been a break-in: that's the time to rekey or replace.</li>"
              "<li>We carry high-security cylinders (Medeco, Mul-T-Lock) for front doors and keys that can't be copied at the hardware store.</li>"
              "<li>All the doors can work on one key.</li></ul>",
         price="Send us a photo of the lock and we'll tell you what makes sense for it.",
         link="lock-change-brooklyn/"),
    dict(icon="safe", label="Safe won't open", title="Safe won't open",
         body="<ul><li>Forgotten combination, dead keypad battery, lost key or a jammed bolt.</li>"
              "<li>We try to open it without damage first. Drilling is the last resort, and we repair the hole so the safe can be used again.</li>"
              "<li>We'll ask for proof of ownership before opening any safe.</li></ul>",
         price="Tell us the brand, rough size and lock type (dial, keypad or key).",
         link="safe-locksmith-brooklyn/"),
]


def faq_block(faqs):
    items = "".join(f"<details><summary>{q}</summary><div>{a}</div></details>" for q, a in faqs)
    return f'<div class="faq">{items}</div>'


HOME_FAQS = [
    ("How fast can you get to me?",
     "Across our part of Brooklyn (Kensington, Borough Park, Midwood, Ditmas Park, Flatbush, Windsor Terrace and Park Slope), {{arrival}} is typical. "
     "Further out, like Bay Ridge or Sheepshead Bay, can take a little longer. We'll give you an honest time on the phone."),
    ("How much will it cost?",
     "It depends on the job, the lock and the time of night. We ask a few questions and give you the price on the phone, before anyone drives over. "
     "No surprise trip fees once we're there. [[pricing/|How our pricing works]]."),
    ("Will you damage my door or lock?",
     "For most lockouts, no. We pick or bypass the lock so it keeps working. Drilling is a last resort, for a few high-security or broken locks, and we'll tell you before we do it."),
    ("Are you open on weekends?",
     "{{hours}} Outside those hours, leave a message or [[contact/|request a callback]] and we'll call you as soon as we're open."),
    ("Do you work outside Brooklyn?",
     "We focus on Brooklyn. Staying in one borough is how we keep arrival times short."),
]

HOME = """
<section class="hero hero-home"><div class="wrap">
<div class="hero-copy">
<p class="kicker">Brooklyn locksmith &middot; Avenue F, Kensington</p>
<h1>Brooklyn locksmith. <em>At your door fast.</em></h1>
<p class="lead">Lockouts, lock changes, car keys and safes for homes, cars and businesses across Brooklyn. Call and a real person answers, gives you the price, and sends a locksmith who is typically there in {{arrival}}.</p>
<div class="btn-row"><a class="btn btn-gold btn-xl" href="tel:+17182559998" data-call>{{i:phone}} Call 718-255-9998</a><a class="btn btn-ghost" href="#callback">Request a callback</a></div>
<ul class="proof">
<li><span class="stars"><svg class="ico star" viewBox="0 0 24 24" aria-hidden="true"><path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/></svg></span>{{rating}} on Google, {{reviews}} reviews</li>
<li>{{i:check}} In Brooklyn since {{since}}</li>
<li>{{i:check}} Price on the phone, up front</li>
</ul>
</div>
<!--picker-->
</div></section>

<section class="strip" aria-label="At a glance"><div class="wrap">
<div><b>15&ndash;30 min</b><span>typical arrival in our area</span></div>
<div><b>24 hours</b><span>Sunday to Thursday</span></div>
<div><b>{{rating}} &#9733;</b><span>from {{reviews}} Google reviews</span></div>
<div><b>Since {{since}}</b><span>locksmiths in Brooklyn</span></div>
</div></section>

<section class="band" aria-labelledby="svc-h"><div class="wrap">
<div class="band-head"><div><h2 id="svc-h">Locksmith services in Brooklyn</h2><p class="band-sub">Homes, apartment buildings, cars, storefronts and safes. One call, one locksmith, all of it.</p></div><a class="more" href="{{u:services/}}">All services</a></div>
<div class="svc-grid">
<a class="svc svc-em" href="{{u:emergency-locksmith-brooklyn/}}">{{i:bolt}}<h3>Emergency locksmith</h3><p>Locked out at 2 am, a break-in, a lock that just failed. We answer 24 hours Sunday to Thursday.</p><span class="more">Emergency service</span></a>
<a class="svc" href="{{u:lockout-service-brooklyn/}}">{{i:home}}<h3>House and apartment lockouts</h3><p>We open the door without drilling whenever possible, so your lock still works afterwards.</p><span class="more">Lockouts</span></a>
<a class="svc" href="{{u:lock-change-brooklyn/}}">{{i:cylinder}}<h3>Lock change and rekey</h3><p>New tenants, lost keys, a roommate who moved out. Old keys stop working the same day.</p><span class="more">Lock changes</span></a>
<a class="svc" href="{{u:car-locksmith-brooklyn/}}">{{i:car}}<h3>Car lockouts</h3><p>Keys locked inside, trunk lockouts, broken keys in the door or ignition.</p><span class="more">Car locksmith</span></a>
<a class="svc" href="{{u:car-key-replacement-brooklyn/}}">{{i:key}}<h3>Car key replacement</h3><p>Transponder keys and fobs cut and programmed at your car. No tow to the dealer.</p><span class="more">Car keys</span></a>
<a class="svc" href="{{u:high-security-locks-brooklyn/}}">{{i:shield}}<h3>High-security locks</h3><p>Medeco and Mul-T-Lock cylinders, police locks, security plates and deadbolts.</p><span class="more">High-security</span></a>
<a class="svc" href="{{u:commercial-locksmith-brooklyn/}}">{{i:store}}<h3>Commercial locksmith</h3><p>Storefronts, roll-down gates, office doors, master keys and staff turnover.</p><span class="more">Commercial</span></a>
<a class="svc" href="{{u:mailbox-lock-replacement-brooklyn/}}">{{i:mailbox}}<h3>Mailbox locks</h3><p>Lost mailbox key or a new tenant. We replace apartment mailbox locks same day.</p><span class="more">Mailbox locks</span></a>
<a class="svc" href="{{u:smart-lock-installation-brooklyn/}}">{{i:keypad}}<h3>Smart and keypad locks</h3><p>Installed, set up and fixed. Including the ones that died with you outside.</p><span class="more">Smart locks</span></a>
<a class="svc" href="{{u:safe-locksmith-brooklyn/}}">{{i:safe}}<h3>Safes</h3><p>Safe openings, combination changes, lock repairs and new safe installs.</p><span class="more">Safes</span></a>
<a class="svc" href="{{u:lock-repair-brooklyn/}}">{{i:broken}}<h3>Lock repair and broken keys</h3><p>Key snapped in the lock, a stiff deadbolt, a door that won't latch.</p><span class="more">Lock repair</span></a>
</div>
</div></section>

<section class="band band-navy" aria-labelledby="how-h"><div class="wrap">
<div class="band-head"><h2 id="how-h">What happens when you call</h2></div>
<ol class="steps">
<li><h3>You call. We answer.</h3><p>Not a national call center. Tell us what happened and where you are.</p></li>
<li><h3>You get the price</h3><p>On the phone, before anyone drives over. No bait-and-switch "service call" number.</p></li>
<li><h3>We're there fast</h3><p>Typically {{arrival}}. We check ID or proof of address before opening any door.</p></li>
<li><h3>Done, tested, paid</h3><p>You pay when the job is done and you've tried the keys yourself.</p></li>
</ol>
</div></section>

<section class="band band-cream" aria-labelledby="rv-h"><div class="wrap">
<div class="band-head"><h2 id="rv-h">{{rating}} stars from {{reviews}} Google reviews</h2><a class="more" href="{{google}}" rel="noopener">Read them all on Google</a></div>
<div class="revs revs-cols"><!--reviews-all--></div>
</div></section>

<section class="band" aria-labelledby="area-h"><div class="wrap home-areas">
<div>
<h2 id="area-h">Brooklyn is all we do</h2>
<p class="band-sub">Our shop is at 209 Avenue F, off Ocean Parkway in Kensington. That puts most of south and central Brooklyn within a short drive, which is why our arrival times are short.</p>
<p>We don't take jobs in Manhattan or Long Island. Staying in one borough means the locksmith you're waiting for isn't stuck on the BQE.</p>
<p class="zips">ZIP codes we cover most: 11204, 11209, 11210, 11214, 11215, 11218, 11219, 11220, 11223, 11226, 11228, 11229, 11230, 11232, 11235.</p>
<p>[[areas/|All Brooklyn neighborhoods we serve]]</p>
</div>
<div class="area-grid">AREA_GRID</div>
</div></section>

<section class="band band-cream" aria-labelledby="own-h"><div class="wrap owner">
<img src="{{a:img/jacob.webp}}" alt="Jacob, owner of ANJ Locksmith, on the phone with a customer" width="900" height="1350" loading="lazy">
<div class="stack">
<p class="kicker" style="color:var(--gold-d)">Who you're calling</p>
<h2 id="own-h">A family business on Avenue F</h2>
<p>ANJ Locksmith is run by Jacob, who has been working on Brooklyn doors and building entrances for more than 35 years through his other company, <a href="https://jacobintercom.com/" rel="noopener">Jacob Intercom</a>. Both work out of the same shop at 209 Avenue F.</p>
<p>When you call, you get someone who knows the neighborhood, knows the difference between a Segal rim lock and a Mul-T-Lock, and will tell you straight if you don't need a new lock at all.</p>
<ul>
<li>{{i:check}}<span>The price on the phone, before anyone drives over</span></li>
<li>{{i:check}}<span>No-damage entry first. Drilling only if there's no other way, and only after we tell you</span></li>
<li>{{i:check}}<span>ID or proof of address checked on every lockout, to protect you</span></li>
</ul>
<p><a class="more" href="{{u:about/}}">More about ANJ Locksmith</a></p>
</div>
</div></section>

<section class="band" aria-labelledby="faq-h"><div class="wrap" style="max-width:900px">
<h2 id="faq-h" style="margin-bottom:20px">Quick answers</h2>
HOME_FAQ
<p style="margin-top:20px"><a class="more" href="{{u:faq/}}">More questions and answers</a></p>
</div></section>
"""

page(path="", nav="Home", no_reviews=True,
     og_title="ANJ Locksmith | Your Brooklyn Locksmith",
     og_desc="Locked out, lost keys or need new locks? Fast locksmith service across Brooklyn. 4.9 stars on Google, since 2010. Call 718-255-9998.",
     title="Brooklyn Locksmith | 24 Hour Lockouts & Lock Changes | ANJ",
     desc="Brooklyn locksmith on Avenue F, Kensington. House and car lockouts, lock changes, car keys and safes. 4.9 stars on Google. Call 718-255-9998.",
     h1="Brooklyn locksmith", html=HOME, faqs=HOME_FAQS)

# ───────────── Emergency ─────────────
page(path="emergency-locksmith-brooklyn/", nav="Emergency locksmith", kind="hub", icon="bolt",
     title="24 Hour Emergency Locksmith Brooklyn | ANJ Locksmith",
     desc="Emergency locksmith in Brooklyn, 24 hours Sunday to Thursday. Lockouts, break-ins and broken locks. Typical arrival 15 to 30 minutes. 718-255-9998.",
     h1="24-hour emergency locksmith in Brooklyn",
     lead="Locked out at midnight, a lock that won't turn, a door kicked in. Call {{tel}}. We answer around the clock Sunday to Thursday and are typically at your door in {{arrival}}.",
     facts=["Answered 24 hours, Sunday to Thursday", "Typical arrival {{arrival}}", "Price on the phone first"],
     aside_head="Call now. We pick up.",
     body="""
<!--picker-->
<h2>When to call an emergency locksmith</h2>
<ul class="ticks">
<li><b>You're locked out</b> of your home, apartment, car or business, and there's no spare nearby.</li>
<li><b>Someone broke in</b> or tried to. The lock may still turn, but a forced cylinder or a split door frame isn't secure. We make it lock again tonight.</li>
<li><b>A key snapped</b> in the lock, or the key turns and nothing happens.</li>
<li><b>Your keys are gone</b> and they had your address on them.</li>
<li><b>A smart lock died</b> with you on the wrong side of the door.</li>
<li><b>A tenant or employee left on bad terms</b> and still has keys.</li>
</ul>
<h2>What we need from you on the phone</h2>
<p>Thirty seconds of information saves you twenty minutes of waiting:</p>
<ol>
<li>The address, and which door (front door, apartment door, back door, gate).</li>
<li>What's going on: locked out, broken lock, key snapped, break-in.</li>
<li>The lock, if you know it. A photo helps if you can text one. Brand names on the face of the lock, like Medeco, Mul-T-Lock, Segal or Schlage, tell us a lot.</li>
<li>A phone number that will be with you.</li>
</ol>
<p>Then we give you the price, and the time the locksmith will be there.</p>
<h2>Proof that it's your door</h2>
<p>Before we open any home, car or business, we ask for ID with the address on it, or something else that shows you live or work there: a lease, a utility bill, mail, a building super who knows you. If your ID is inside, we open the door and check it there. It takes a minute, and it's the same check that protects your door from anyone else.</p>
<h2>After a break-in</h2>
<p>If the police are on the way, wait for them before anything is touched. Once they're done, we can:</p>
<ul>
<li>Replace a forced or snapped cylinder, so the door locks again tonight.</li>
<li>Add a security plate or a high-security cylinder that resists the same attack. See [[high-security-locks-brooklyn/|high-security locks]].</li>
<li>Rekey the other doors if keys were taken.</li>
</ul>
<p>We can't rebuild a split door frame on the spot, but we'll make the door lockable and tell you exactly what a carpenter needs to fix.</p>
<h2>Our hours</h2>
<p>{{hours}} If you call when we're closed, leave a message or [[contact/|send a callback request]] and we'll get back to you the moment we're open.</p>
""",
     faqs=[
         ("Do you charge more at night?", "Late-night calls can cost more than daytime ones. Whatever the time, you get the full price on the phone before we come out."),
         ("Can you get there in 15 minutes?", "Sometimes. Our shop is in Kensington, so Kensington, Borough Park, Midwood and Ditmas Park are often that quick. {{arrival}} is typical in our area. We'll give you a real time when you call."),
         ("I'm locked out and my phone is dying. What should I do?", "Call us first and give us the address. Then go somewhere warm nearby, like a deli or a neighbor's place, and tell us where. The locksmith will find you."),
     ],
     related=[("lockout-service-brooklyn/", "House and apartment lockouts"), ("car-locksmith-brooklyn/", "Car lockouts"),
              ("lock-repair-brooklyn/", "Broken lock and key extraction"), ("guides/locked-out-brooklyn-apartment/", "Guide: locked out of your apartment")])

# ───────────── Services hub ─────────────
SERVICES_HUB = """
<section class="hero hero-page"><div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><a href="{{u:}}">Home</a><span aria-hidden="true">/</span><span aria-current="page">Services</span></nav>
<div class="hero-copy"><h1>Locksmith services in Brooklyn</h1>
<p class="lead">Residential, automotive and commercial locksmith work, from the shop on Avenue F. Call {{tel}} and tell us what you need.</p></div>
</div></section>
<section class="band"><div class="wrap">
<div class="svc-grid">SVC_GRID</div>
</div></section>
"""
page(path="services/", nav="Services", html=SERVICES_HUB,
     title="Locksmith Services Brooklyn | Home, Car & Business | ANJ",
     desc="All ANJ Locksmith services in Brooklyn: lockouts, lock changes and rekeying, car keys, high-security locks, mailbox locks, safes and commercial work.",
     h1="Locksmith services in Brooklyn")
