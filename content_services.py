"""The ten service pages."""
from pagedefs import page

FACTS = ["Typical arrival {{arrival}}", "Price on the phone first", "{{rating}}&#9733; on Google"]


def svc(**kw):
    kw.setdefault("facts", FACTS)
    page(kind="service", parent="services/", **kw)


# ───────────── Lockouts ─────────────
svc(path="lockout-service-brooklyn/", nav="House and apartment lockouts", icon="home",
    title="Lockout Service Brooklyn | House & Apartment Lockouts | ANJ",
    desc="Locked out of your Brooklyn apartment or house? ANJ Locksmith opens doors without damage, typically in 15 to 30 minutes. Call 718-255-9998.",
    h1="Locked out? We'll get you back inside.",
    lead="House and apartment lockouts anywhere in Brooklyn. We open the door without drilling whenever possible, so your lock still works when we leave. Call {{tel}}.",
    body="""
<p>Most lockouts in Brooklyn are one of three things: the door shut behind you with the keys on the counter, the keys are lost, or the key is in your hand and the lock won't turn. We handle all three, at every kind of door: brownstone double doors, apartment doors in walk-ups and elevator buildings, two-family house doors, back doors and basement doors.</p>
<h2>How we open your door</h2>
<p>We start with the gentlest method that works on your lock:</p>
<ul>
<li><b>Picking or bypassing the lock.</b> Works on most standard deadbolts and knob locks, leaves no marks, and the lock keeps working.</li>
<li><b>Latch slipping.</b> If only the spring latch is engaged and the deadbolt isn't thrown, many doors open in seconds.</li>
<li><b>Specialty tools for police locks and high-security cylinders.</b> Medeco, Mul-T-Lock and similar are built to resist picking. Some open without damage, some don't.</li>
<li><b>Drilling, as a last resort.</b> Only if there's no other way in, and only after we've told you why and what the replacement lock will be. We then fit a new lock on the spot.</li>
</ul>
<div class="callout"><h3>We check that it's your home</h3><p>Before we open anything, we ask for ID with the address, or a lease, bill or mail with your name. If it's all inside, we open the door and check it there. A locksmith who opens doors without asking will open yours for someone else too.</p></div>
<h2>Locked out of an apartment building</h2>
<p>If the building's front door is locked too, buzz a neighbor or call the super, or meet us outside and we'll work the street door first. If you're a tenant, it's worth knowing that your landlord or super may have a key to your apartment. Calling them first can save you the call-out. If they can't come, we can.</p>
<h2>Should you change the lock after a lockout?</h2>
<p>Usually not. If the keys are locked inside, the lock is fine. If the keys are lost, and especially if they had your address or a building fob on the ring, have the lock [[lock-change-brooklyn/|rekeyed or changed]] while we're there. It's one visit instead of two.</p>
<div class="inline-cta"><p>Locked out right now?</p><a class="btn btn-gold" href="tel:+17182559998" data-call>Call 718-255-9998</a></div>
""",
    faqs=[
        ("How long does it take to open the door?", "Most standard locks open in a few minutes once we're there. High-security cylinders and police locks take longer. Getting to you, typically {{arrival}}, is usually the longer part."),
        ("Will you damage my lock?", "Not if we can help it. Picking and bypass methods leave the lock working. If a lock has to be drilled, we tell you first and replace it on the spot."),
        ("My ID is inside. Can you still help?", "Yes. We open the door and you show us the ID inside, or a neighbor or super confirms you live there."),
        ("I rent. Can I call a locksmith or do I need the landlord?", "You can call us. You can't change the lock on a rental without following your lease, but opening a door you live in is fine. If you want the lock changed afterwards, check with your landlord first, and give them a copy of the new key."),
    ],
    related=[("emergency-locksmith-brooklyn/", "24-hour emergency locksmith"), ("lock-change-brooklyn/", "Lock change and rekey"),
             ("high-security-locks-brooklyn/", "High-security locks"), ("guides/locked-out-brooklyn-apartment/", "Guide: locked out of your apartment")])

# ───────────── Lock change and rekey ─────────────
svc(path="lock-change-brooklyn/", nav="Lock change and rekey", icon="cylinder",
    title="Lock Change & Rekey Brooklyn | Same-Day | ANJ Locksmith",
    desc="Lock change and rekeying in Brooklyn. New tenants, lost keys, break-ins. Old keys stop working the same day. Call ANJ Locksmith at 718-255-9998.",
    h1="Lock change and rekeying in Brooklyn",
    lead="New apartment, lost keys, a roommate or tenant who moved out, a break-in. We make the old keys useless the same day, by rekeying the lock you have or fitting a better one. Call {{tel}}.",
    body="""
<h2>Rekey or replace?</h2>
<div class="cols">
<div><h3>Rekey</h3><p>We take the cylinder apart, change the pins inside, and give you new keys. The lock stays on the door; the old keys stop working.</p><p><b>Best when</b> the lock is in good shape and you just need to cut off old keys.</p></div>
<div><h3>Replace</h3><p>A new lock or a new cylinder. Sometimes a different kind of lock altogether, like adding a deadbolt where there's only a knob.</p><p><b>Best when</b> the lock is worn, damaged, cheap, or you want an upgrade like a [[high-security-locks-brooklyn/|high-security cylinder]].</p></div>
</div>
<p>We'll look at your lock and tell you which makes sense. Often rekeying is all you need.</p>
<h2>When people call us for this</h2>
<ul class="ticks">
<li><b>Moving into a new apartment or house.</b> You don't know how many copies of the old key exist. Neither does the landlord.</li>
<li><b>Lost keys,</b> especially with your address, car or a building fob on the ring.</li>
<li><b>A tenant, roommate, nanny, contractor or ex moved on</b> and still has a key.</li>
<li><b>After a break-in</b>, or a lock that was forced and now feels loose.</li>
<li><b>Landlords between tenants.</b> Rekey every apartment door at turnover, keep the hardware.</li>
<li><b>Too many keys.</b> We can set front door, back door and gate to work on one key.</li>
</ul>
<h2>Landlords and property managers</h2>
<p>Brooklyn buildings change tenants all the time. We rekey apartment doors, mailbox locks and building entrance cylinders at turnover, and set up master key systems so the super carries one key instead of thirty. If your building also needs intercom or door-entry work, our sister company <a href="https://jacobintercom.com/" rel="noopener">Jacob Intercom</a> handles that, so it's one call for the whole entrance.</p>
<h2>Locks we work on</h2>
<p>Schlage, Kwikset, Segal, Yale, Baldwin, Medeco, Mul-T-Lock, Abloy, Sargent, Corbin Russwin, Fox and other police locks, mortise locks in brownstone doors, rim locks, and most apartment door hardware you'll find in Brooklyn.</p>
""",
    faqs=[
        ("How long does a lock change take?", "Rekeying a standard lock takes a few minutes per door once we're there. Replacing a lock is usually under half an hour per door, longer if the door needs drilling or a new strike plate."),
        ("Can I change the locks on my rental apartment?", "Check your lease first. In New York, tenants are generally allowed to add their own lock but must give the landlord a key if asked. We're not lawyers, so if you're unsure, ask your landlord before we come."),
        ("Can you make all my locks work with one key?", "Usually, yes, if the locks take the same type of key. If they don't, we can swap cylinders so they do."),
        ("Do I need to be there?", "Yes, or someone you trust who can show they have the right to be there. We check before we change any lock."),
    ],
    related=[("high-security-locks-brooklyn/", "High-security locks"), ("mailbox-lock-replacement-brooklyn/", "Mailbox locks"),
             ("commercial-locksmith-brooklyn/", "Commercial locksmith"), ("lockout-service-brooklyn/", "Lockouts")])

# ───────────── Car lockouts ─────────────
svc(path="car-locksmith-brooklyn/", nav="Car lockouts", icon="car",
    title="Car Locksmith Brooklyn | Car Lockout Service | ANJ Locksmith",
    desc="Locked out of your car in Brooklyn? ANJ Locksmith opens cars and trunks without damage, extracts broken keys and fixes ignitions. Call 718-255-9998.",
    h1="Car locksmith in Brooklyn",
    lead="Keys locked in the car, a trunk lockout, a key snapped in the door or ignition. We come to wherever the car is parked in Brooklyn and open it without damage. Call {{tel}}.",
    body="""
<p>Cars in Brooklyn live on the street, which means lockouts happen at alternate-side time, outside the gym, in a supermarket lot or with the engine running and a kid's car seat in the back. If anyone or any pet is locked inside a car, call 911 first. Then call us.</p>
<h2>What we do for cars</h2>
<ul class="ticks">
<li><b>Car lockouts.</b> Keys inside, keys in the trunk, a door that won't unlock with the fob.</li>
<li><b>Trunk lockouts.</b> Including cars where the trunk only opens from the fob or the inside release.</li>
<li><b>Broken key extraction.</b> From the door lock or the ignition, without replacing the cylinder.</li>
<li><b>Ignition repair and replacement.</b> A key that won't turn, or an ignition that turns without a key.</li>
<li><b>New and spare keys.</b> See [[car-key-replacement-brooklyn/|car key replacement]] for lost keys, fobs and transponder programming.</li>
</ul>
<h2>Without damage</h2>
<p>We use car-specific entry tools that work through the door seal or the lock. No coat hangers, no wedged-open windows, no scratched paint, and the alarm and airbags stay as they were.</p>
<h2>What to tell us when you call</h2>
<ol>
<li>Make, model and year.</li>
<li>Where it's parked. A cross street is enough.</li>
<li>Where the keys are: inside, lost, or broken.</li>
<li>Whether it's a push-to-start car or a regular key.</li>
</ol>
<p>We ask for registration or ID once the car is open. It's usually in the glovebox.</p>
""",
    faqs=[
        ("Will the car alarm go off?", "It might when the door opens. As soon as you're in, the key or fob turns it off."),
        ("My car is in a garage. Can you still come?", "Yes, as long as we can get to it. Tell us the garage name and level."),
        ("Can you open a car with a dead fob battery?", "Yes. Most fobs also hide a physical key, and we can show you where it is and change the battery while we're there."),
    ],
    related=[("car-key-replacement-brooklyn/", "Car key replacement and programming"), ("emergency-locksmith-brooklyn/", "Emergency locksmith"),
             ("lock-repair-brooklyn/", "Broken key extraction")])

# ───────────── Car keys ─────────────
svc(path="car-key-replacement-brooklyn/", nav="Car key replacement", icon="key",
    title="Car Key Replacement Brooklyn | Fobs & Transponder Keys | ANJ",
    desc="Lost your car keys in Brooklyn? ANJ Locksmith cuts and programs transponder keys and fobs at your car, no dealer tow. Call 718-255-9998.",
    h1="Car key replacement in Brooklyn",
    lead="Lost car keys, a broken fob or a spare you've meant to get for years. We cut and program keys at your car, so there's no tow to the dealer. Call {{tel}}.",
    body="""
<h2>Keys we make and program</h2>
<ul class="ticks">
<li><b>Transponder keys.</b> The key has a chip the car has to recognize before it will start. We cut the blade and program the chip to your car.</li>
<li><b>Remote head keys and fobs.</b> Key and remote in one, or a separate fob.</li>
<li><b>Flip keys.</b> Including replacing a broken flip housing while keeping your working chip.</li>
<li><b>Spare keys.</b> Much quicker and cheaper to make while you still have one working key.</li>
</ul>
<p>Make and year matter. Some newer models, especially some push-to-start and European cars, can only be programmed by the dealer. Tell us the car when you call and we'll tell you straight whether we can do it.</p>
<h2>Locksmith or dealer?</h2>
<div class="cols">
<div><h3>Us</h3><p>We come to the car, wherever it's parked. No tow, no waiting for a service appointment, and usually done the same day.</p></div>
<div><h3>The dealer</h3><p>The car has to get there, often on a flatbed if every key is lost, and keys may need to be ordered first.</p></div>
</div>
<h2>Lost every key?</h2>
<p>We can still make one. We'll need proof the car is yours (registration and ID) and the VIN, which is on the dashboard through the windshield. If the old key could be anywhere, we can also erase it from the car's memory so it won't start the car again.</p>
<h2>What to have ready</h2>
<ol><li>Make, model and year.</li><li>Registration and photo ID with matching name.</li><li>Any working key, if you have one.</li></ol>
""",
    faqs=[
        ("How long does it take to make a car key?", "Usually under an hour at the car once we're there, depending on the model."),
        ("Can you program a fob I bought online?", "Sometimes. Many online fobs are the wrong frequency or already locked to another car. Send us the part number before you buy and we'll tell you."),
        ("Can you replace just the case of my key?", "Yes, if the chip and electronics still work. It's a lot cheaper than a whole new key."),
    ],
    related=[("car-locksmith-brooklyn/", "Car lockouts"), ("lock-repair-brooklyn/", "Broken key extraction")])

# ───────────── High-security ─────────────
svc(path="high-security-locks-brooklyn/", nav="High-security locks", icon="shield",
    title="High Security Locks Brooklyn | Medeco, Mul-T-Lock | ANJ",
    desc="Medeco and Mul-T-Lock cylinders, deadbolts, police locks and security plates installed in Brooklyn. Keys that can't be copied. Call 718-255-9998.",
    h1="High-security locks for Brooklyn doors",
    lead="A standard cylinder can be picked, bumped or snapped in seconds. A high-security cylinder, a solid deadbolt and a security plate make your front door a much harder job. Call {{tel}}.",
    body="""
<h2>What makes a lock "high-security"</h2>
<p>Three things, and a good lock has all of them:</p>
<ul>
<li><b>Pick and bump resistance.</b> Extra pins, side bars and angled cuts that ordinary picking and bump keys don't defeat.</li>
<li><b>Drill and snap resistance.</b> Hardened steel inserts, and a cylinder that doesn't stick out of the door where it can be gripped and broken.</li>
<li><b>Key control.</b> Restricted keys can only be copied by an authorized locksmith with your card. Nobody walks into a hardware store with your key and walks out with a copy.</li>
</ul>
<h2>What we install</h2>
<ul class="ticks">
<li><b>Medeco and Mul-T-Lock cylinders</b> for apartment and front doors. Often a cylinder swap in your existing lock, no new holes.</li>
<li><b>Deadbolts</b> with a full one-inch throw and a reinforced strike, screwed into the frame, not just the trim.</li>
<li><b>Police locks</b> (Fox and similar bar locks), the classic New York brace lock for doors that take a beating.</li>
<li><b>Security plates and cylinder guards</b> that stop the cylinder from being pulled or snapped. One reviewer had us retrofit an old security plate onto a new lock, which we're happy to do.</li>
<li><b>Door reinforcement</b> like strike plates and wrap-around plates where the frame is weak.</li>
</ul>
<div class="callout"><h3>Start with the door</h3><p>The best cylinder in the world won't help if the frame splits. When we look at your lock, we look at the door and frame too, and tell you where the real weak point is.</p></div>
<h2>Who this is for</h2>
<p>Ground-floor and garden apartments, brownstone and row-house front doors, two-family houses with a shared hallway, anyone who has had a break-in or an attempted one, and landlords who want to stop tenants copying building keys.</p>
""",
    faqs=[
        ("Is Medeco or Mul-T-Lock better?", "Both are excellent. The right one depends on your door, your existing hardware and whether you want it keyed with other locks. We'll recommend one when we see the door."),
        ("Can you put a high-security cylinder in my existing lock?", "Often, yes. Many deadbolts and mortise locks take a replacement cylinder, which saves you a whole new lock."),
        ("Can I get copies of a restricted key?", "Yes, from us, with your key card or ID. That's the point: only the people you authorize can get copies."),
    ],
    related=[("lock-change-brooklyn/", "Lock change and rekey"), ("commercial-locksmith-brooklyn/", "Commercial locksmith"),
             ("smart-lock-installation-brooklyn/", "Smart locks")])

# ───────────── Commercial ─────────────
svc(path="commercial-locksmith-brooklyn/", nav="Commercial locksmith", icon="store",
    title="Commercial Locksmith Brooklyn | Storefronts & Gates | ANJ",
    desc="Commercial locksmith in Brooklyn: storefront locks, roll-down gate padlocks, office rekeying, master key systems and panic bars. Call 718-255-9998.",
    h1="Commercial locksmith in Brooklyn",
    lead="Storefronts, roll-down gates, offices, warehouses and apartment buildings. Lockouts, lock changes after staff turnover, and master key systems. Call {{tel}}.",
    body="""
<h2>What we do for businesses</h2>
<ul class="ticks">
<li><b>Storefront lockouts</b> and broken storefront locks, including aluminum and glass doors with Adams Rite-style locks.</li>
<li><b>Roll-down gates.</b> Cut or seized gate padlocks, new heavy-duty padlocks and gate locks keyed to your other locks.</li>
<li><b>Rekeying after staff leave.</b> One visit, every door, new keys only for the people who need them.</li>
<li><b>Master key systems.</b> The owner opens everything, the manager opens most things, staff open their own door.</li>
<li><b>Panic bars and exit devices,</b> door closers and commercial-grade deadbolts.</li>
<li><b>Office and file-cabinet locks,</b> desk locks and key cabinets.</li>
<li><b>Safes</b> for cash and documents. See [[safe-locksmith-brooklyn/|safe services]].</li>
</ul>
<h2>Apartment buildings</h2>
<p>For landlords and managing agents: building entrance cylinders, apartment rekeys at turnover, [[mailbox-lock-replacement-brooklyn/|mailbox locks]], roof and basement doors, and master keys for the super. For intercoms, buzzers, video entry and key fobs, our sister company <a href="https://jacobintercom.com/" rel="noopener">Jacob Intercom</a> has been doing building entry systems in New York for more than 35 years.</p>
<h2>Why businesses call a local locksmith</h2>
<p>When the gate won't open at 7 am, you need someone 15 minutes away, not a dispatch center that sends whoever is free in Queens. We're on Avenue F, we know the commercial strips (13th Avenue, Coney Island Avenue, Church Avenue, 86th Street, Kings Highway, 5th Avenue) and we'll be the same people next time.</p>
""",
    faqs=[
        ("Can you open my store before opening hours?", "Yes, during our hours ({{hours}}). Call as early as you need."),
        ("What's the difference between rekeying and a master key system?", "Rekeying makes old keys stop working. A master key system decides which keys open which doors. We usually set it up during a rekey."),
        ("Do you work with property managers?", "Yes. Call or [[contact/|send us the addresses]] and we'll arrange access with your super."),
    ],
    related=[("lock-change-brooklyn/", "Lock change and rekey"), ("mailbox-lock-replacement-brooklyn/", "Mailbox locks"),
             ("high-security-locks-brooklyn/", "High-security locks"), ("safe-locksmith-brooklyn/", "Safes")])

# ───────────── Mailbox locks ─────────────
svc(path="mailbox-lock-replacement-brooklyn/", nav="Mailbox lock replacement", icon="mailbox",
    title="Mailbox Lock Replacement Brooklyn | Same Day | ANJ Locksmith",
    desc="Lost your apartment mailbox key in Brooklyn? ANJ Locksmith replaces mailbox locks same day for tenants, supers and landlords. Call 718-255-9998.",
    h1="Mailbox lock replacement in Brooklyn",
    lead="Lost your mailbox key, just moved in, or the lock is jammed. We open the box and fit a new lock with new keys, usually in one short visit. Call {{tel}}.",
    body="""
<p>Brooklyn apartment buildings are full of brass and aluminum mailbox banks, many of them decades old. Mailbox keys are small, easy to lose and almost never get changed between tenants. We replace them all the time.</p>
<h2>Who can change a mailbox lock</h2>
<p>In apartment buildings, the mailbox bank usually belongs to the building, and the Postal Service only opens the master door at the front. So the lock on your box is the building's responsibility, not the post office's. Most landlords and supers are happy for a tenant to get it changed. If you're a tenant, give your super a heads-up, and we'll ask to see something with your name and apartment number.</p>
<h2>What we do</h2>
<ul class="ticks">
<li>Open the box without damaging the door.</li>
<li>Fit a new lock that matches your mailbox bank (the common types are cam locks used in Salsbury, Florence, Auth and older brass boxes).</li>
<li>Give you two new keys.</li>
<li>For landlords: replace several or all locks at once, and key them how you want.</li>
</ul>
<div class="callout"><h3>Front-loading USPS master door?</h3><p>We don't touch the postal master lock at the front of the bank. That's the post office's lock. Everything else, we handle.</p></div>
""",
    faqs=[
        ("Is it cheaper to rekey or replace a mailbox lock?", "Replacing the small cam lock is usually the simplest and is what most people do."),
        ("Do I need my landlord's permission?", "It's the building's mailbox, so let your landlord or super know. Most don't mind, and some will even cover it."),
        ("Can you do all the mailboxes in our building?", "Yes. Supers and managing agents call us for turnovers and full replacements."),
    ],
    related=[("lock-change-brooklyn/", "Lock change and rekey"), ("commercial-locksmith-brooklyn/", "Apartment buildings and businesses")])

# ───────────── Smart locks ─────────────
svc(path="smart-lock-installation-brooklyn/", nav="Smart and keypad locks", icon="keypad",
    title="Smart Lock Installation Brooklyn | Keypad Locks | ANJ",
    desc="Smart lock and keypad lock installation in Brooklyn. Setup, troubleshooting, code resets and lockouts from dead smart locks. Call 718-255-9998.",
    h1="Smart lock and keypad lock installation in Brooklyn",
    lead="Keyless entry for your home, Airbnb, office or rental unit, installed so it actually fits your door. We also fix smart locks that stop working. Call {{tel}}.",
    body="""
<h2>What we do</h2>
<ul class="ticks">
<li><b>Installation</b> of keypad and app-controlled locks (August, Yale, Schlage, Level, Lockly, Ultraloq and others).</li>
<li><b>Fitting older Brooklyn doors.</b> Thick doors, odd backsets, mortise locks and doors that were never drilled for a deadbolt.</li>
<li><b>Setup.</b> App, Wi-Fi bridge, user codes, auto-lock and a physical key backup.</li>
<li><b>Troubleshooting.</b> Jammed motors, bolts that don't fully throw, codes that won't take, locks that drop off Wi-Fi.</li>
<li><b>Lockouts from dead smart locks.</b> We get you in and get it working again.</li>
</ul>
<h2>Before you buy one</h2>
<p>Most smart lock trouble starts with the door, not the lock. If the deadbolt binds or the door sags, the motor strains, drains the battery and eventually fails. We check that the bolt slides freely before we fit anything, and we'll tell you if a smart lock is a bad idea for your door.</p>
<div class="callout"><h3>Security note</h3><p>A smart lock is only as strong as the deadbolt and frame behind it. For a ground-floor or street door, ask about pairing it with a [[high-security-locks-brooklyn/|security plate or reinforced strike]].</p></div>
<h2>Good uses for keyless locks</h2>
<p>Short-term and long-term rentals where codes change between guests, offices where staff come and go, dog walkers and cleaners who need a code instead of a key, and anyone who keeps getting locked out.</p>
""",
    faqs=[
        ("Can I install a smart lock in a rental apartment?", "Ask your landlord first. Many allow it if you put the original lock back when you move out. We can store the original for you to reinstall."),
        ("What happens when the battery dies?", "Most smart locks warn you for weeks first, and most have a key backup or an emergency battery terminal. If you're locked out, call us."),
        ("Do you sell the lock?", "We can supply one or install one you already bought. Tell us the model when you call."),
    ],
    related=[("high-security-locks-brooklyn/", "High-security locks"), ("lock-change-brooklyn/", "Lock change and rekey"),
             ("commercial-locksmith-brooklyn/", "Commercial locksmith")])

# ───────────── Safes ─────────────
svc(path="safe-locksmith-brooklyn/", nav="Safe opening and repair", icon="safe",
    title="Safe Locksmith Brooklyn | Safe Opening & Repair | ANJ",
    desc="Safe locksmith in Brooklyn: safe openings, lost combinations, keypad and lock repair, combination changes and safe installation. Call 718-255-9998.",
    h1="Safe opening and safe repair in Brooklyn",
    lead="Forgotten combination, a dead keypad, a lost key or a safe that just won't open. We open safes for homes and businesses, then get them working again. Call {{tel}}.",
    body="""
<h2>Safe services</h2>
<ul class="ticks">
<li><b>Safe openings.</b> Lost combination, lost key, failed keypad or a jammed bolt.</li>
<li><b>Combination changes</b> for new owners or staff changes.</li>
<li><b>Keypad and lock repair,</b> including replacing a failed electronic lock with a new one or a dial.</li>
<li><b>Key replacement</b> for key-lock safes and deposit safes.</li>
<li><b>Installation and bolting down</b> of new home and business safes.</li>
</ul>
<h2>How we open a safe</h2>
<p>Non-destructive first. Many electronic safes open with the override key or a new battery. Many dial safes can be manipulated open. Drilling is the last resort, done at a precise point so the lock can be replaced and the safe repaired to work again.</p>
<div class="callout"><h3>Proof of ownership</h3><p>We'll ask for ID and proof the safe is yours, or that you have the right to open it (for example, an estate). It's the same check you'd want if it were your safe.</p></div>
<h2>What to tell us</h2>
<ol><li>Brand and model if you can see it.</li><li>Lock type: dial, keypad or key.</li><li>Rough size, and whether it's bolted down.</li><li>What happened: forgot the code, battery died, handle won't turn.</li></ol>
""",
    faqs=[
        ("My electronic safe is dead. Is it just the battery?", "Often. Many keypads have a battery compartment on the outside, or terminals for a 9-volt. If a new battery doesn't wake it, the keypad or solenoid has likely failed and we can replace it."),
        ("Will you have to drill my safe?", "Only if nothing else works, and we'll tell you before we do. A properly drilled and repaired safe can keep being used."),
        ("Can you open an inherited safe with no combination?", "Yes, with paperwork showing you have the right to it, like estate documents."),
    ],
    related=[("commercial-locksmith-brooklyn/", "Commercial locksmith"), ("high-security-locks-brooklyn/", "High-security locks")])

# ───────────── Lock repair ─────────────
svc(path="lock-repair-brooklyn/", nav="Lock repair and broken keys", icon="broken",
    title="Lock Repair & Broken Key Extraction Brooklyn | ANJ Locksmith",
    desc="Key broken in the lock? Deadbolt sticking? ANJ Locksmith repairs locks and extracts broken keys across Brooklyn. Call 718-255-9998.",
    h1="Lock repair and broken key extraction",
    lead="A key snapped in the lock, a deadbolt that sticks, a door that won't latch, a lock that spins. Most of these get fixed, not replaced. Call {{tel}}.",
    body="""
<h2>Common problems we fix</h2>
<div class="tablebox"><table><thead><tr><th>What it's doing</th><th>Usual cause</th><th>Usual fix</th></tr></thead><tbody>
<tr><td>Key snapped in the lock</td><td>Worn key, or forcing a stiff lock</td><td>Extract the piece, check the cylinder, cut a new key</td></tr>
<tr><td>Key goes in but won't turn</td><td>Worn key, dirty or worn pins, wrong key</td><td>Clean and service the cylinder, or rekey</td></tr>
<tr><td>Deadbolt is hard to lock</td><td>Door has dropped, bolt hits the strike</td><td>Adjust the strike or hinges</td></tr>
<tr><td>Door won't latch</td><td>Strike out of line, broken latch spring</td><td>Realign strike, replace latch</td></tr>
<tr><td>Cylinder spins or feels loose</td><td>Set screw loose, or the lock was attacked</td><td>Tighten or replace, add a security plate</td></tr>
<tr><td>Lock works from outside only</td><td>Broken thumb turn or tailpiece</td><td>Replace the part, not the lock</td></tr>
</tbody></table></div>
<div class="callout warn"><h3>Key stuck or snapped? Stop pulling.</h3><p>Pliers, super glue and hair pins usually push the broken piece deeper or glue it in place. Leave it, and call us. If the door is locked and you're outside, it's a [[lockout-service-brooklyn/|lockout]] and we'll handle both.</p></div>
<h2>Repair or replace?</h2>
<p>If the lock is decent and the problem is wear or alignment, repair is quicker and cheaper. If it's a cheap lock, it's been attacked, or parts aren't made anymore, replacing it is the better money. We'll tell you which.</p>
<h2>Old Brooklyn doors</h2>
<p>Brownstone and pre-war doors often have mortise locks, and parts for many of them can still be found. We repair them instead of drilling a new deadbolt into a 100-year-old door whenever we can.</p>
""",
    faqs=[
        ("Can you get a broken key out without replacing the lock?", "Usually, yes. We extract the piece with key extractors, check the cylinder, and cut a fresh key."),
        ("Why is my lock suddenly stiff?", "Most often the door has shifted with the season, so the bolt rubs on the strike. Sometimes the cylinder needs cleaning. Don't use oil or WD-40; it collects dirt. We use dry lubricant."),
    ],
    related=[("lock-change-brooklyn/", "Lock change and rekey"), ("lockout-service-brooklyn/", "Lockouts"),
             ("car-locksmith-brooklyn/", "Car keys broken in the door or ignition")])
