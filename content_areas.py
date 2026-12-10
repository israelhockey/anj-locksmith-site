"""Brooklyn neighborhood pages and the areas hub."""
from pagedefs import page

AREA_FACTS = ["Typical arrival {{arrival}}", "Price on the phone first"]


def area(slug, name, zips, lat, lng, title_kw, intro, homes, jobs, route, nearby, faqs, desc):
    jobs_html = "".join(f"<li>{j}</li>" for j in jobs)
    near = ", ".join(f"[[{p}|{n}]]" for p, n in nearby)
    body = f"""
{intro}
<h2>Homes and buildings in {name}</h2>
{homes}
<h2>What we're called for in {name}</h2>
<ul class="ticks">{jobs_html}</ul>
<h2>Getting to you</h2>
<p>{route}</p>
<p>We cover all of {name}, including ZIP {"codes" if len(zips) > 1 else "code"} {", ".join(zips)}. Nearby, we also cover {near}.</p>
<div class="inline-cta"><p>Need a locksmith in {name}?</p><a class="btn btn-gold" href="tel:+17182559998" data-call>Call 718-255-9998</a></div>
<h2>Services in {name}</h2>
<p>[[lockout-service-brooklyn/|Lockouts]] &middot; [[lock-change-brooklyn/|Lock change and rekey]] &middot; [[high-security-locks-brooklyn/|High-security locks]] &middot; [[car-locksmith-brooklyn/|Car lockouts]] &middot; [[car-key-replacement-brooklyn/|Car keys]] &middot; [[mailbox-lock-replacement-brooklyn/|Mailbox locks]] &middot; [[commercial-locksmith-brooklyn/|Storefronts and gates]] &middot; [[safe-locksmith-brooklyn/|Safes]] &middot; [[emergency-locksmith-brooklyn/|24-hour emergency]]</p>
"""
    page(path=f"{slug}/", nav=name, kind="area", parent="areas/", area=name, zips=zips, lat=lat, lng=lng, icon="pin",
         title=f"{title_kw} | ANJ Locksmith",
         desc=desc,
         h1=f"Locksmith in {name}, Brooklyn",
         lead=f"Lockouts, lock changes, car keys and high-security locks in {name}, from our shop on Avenue F. Call {{{{tel}}}}.",
         facts=AREA_FACTS, body=body, faqs=faqs,
         aside_head=f"Your {name} locksmith",
         related=[(p, n) for p, n in nearby])


area("locksmith-kensington-brooklyn", "Kensington", ["11218"], 40.6400, -73.9760,
     "Locksmith Kensington Brooklyn",
     "<p>Kensington is home. Our shop is at 209 Avenue F, so for most of the neighborhood we're a few minutes away, not a dispatch call from across the borough. If you're between Church Avenue and Avenue F, there's a good chance we'll be at your door before you've finished looking for the spare.</p>",
     "<p>Kensington is mostly pre-war apartment buildings along Ocean Parkway, Beverley Road and Caton Avenue, with attached and semi-detached houses on the numbered East streets and around Fort Hamilton Parkway. That means a lot of apartment doors with old Segal rim locks and police locks, building entrance doors that take a beating, and mailbox banks that haven't been rekeyed in decades.</p>",
     ["Apartment lockouts in the Ocean Parkway and Beverley Road buildings",
      "Upgrading worn apartment-door cylinders to Medeco or Mul-T-Lock",
      "Mailbox lock replacements for new tenants",
      "Storefront and gate locks on Church Avenue and McDonald Avenue",
      "Car lockouts and keys for cars parked on the side streets"],
     "We're on Avenue F off Ocean Parkway, so anywhere in Kensington is a short drive: up Ocean Parkway or East 2nd Street, or along Fort Hamilton Parkway and Church Avenue.",
     [("locksmith-borough-park/", "Borough Park"), ("locksmith-windsor-terrace-brooklyn/", "Windsor Terrace"),
      ("locksmith-ditmas-park-flatbush/", "Ditmas Park and Flatbush"), ("locksmith-midwood-brooklyn/", "Midwood")],
     [("Where exactly is your shop?", "209 Avenue F, Brooklyn, NY 11218, off Ocean Parkway. Call before you walk over. Our locksmiths are usually out on jobs."),
      ("How fast can you get to me in Kensington?", "Often within 15 minutes, since we're in the neighborhood. We'll tell you the real time when you call.")],
     "Locksmith in Kensington, Brooklyn, based on Avenue F. Apartment lockouts, lock changes, Medeco and mailbox locks, often within 15 minutes. 718-255-9998.")

area("locksmith-borough-park", "Borough Park", ["11219", "11204", "11218"], 40.6340, -73.9930,
     "Locksmith Borough Park (Boro Park) Brooklyn",
     "<p>Borough Park is right next door to our shop on Avenue F. Whether you call it Borough Park or Boro Park, we're a few minutes from 13th Avenue and a short drive to anywhere between Fort Hamilton Parkway and McDonald Avenue.</p>",
     "<p>Borough Park is dense: attached two- and three-family houses, newer multi-unit buildings, and some of the busiest shopping streets in Brooklyn along 13th Avenue and 16th Avenue. Big families mean a lot of keys in circulation, and busy storefronts mean roll-down gates and storefront locks that get used hard every single day.</p>",
     ["Lock changes and rekeys when keys go missing in a big household",
      "Restricted-key systems so building and house keys can't be copied freely",
      "Roll-down gate padlocks and storefront locks on 13th and 16th Avenue",
      "Lockouts in two- and three-family houses and multi-unit buildings",
      "Mailbox locks for new tenants",
      "Keyless and keypad locks, so the whole family doesn't need a key"],
     "From Avenue F we reach Borough Park along Fort Hamilton Parkway, 18th Avenue or McDonald Avenue in a few minutes. Before Shabbat and yom tov, call early. We close Friday at 5 pm and reopen Saturday at 8 pm.",
     [("locksmith-kensington-brooklyn/", "Kensington"), ("locksmith-bensonhurst-brooklyn/", "Bensonhurst"),
      ("locksmith-midwood-brooklyn/", "Midwood"), ("locksmith-sunset-park-brooklyn/", "Sunset Park")],
     [("Are you open on Shabbat?", "No. We're closed from Friday at 5 pm until Saturday at 8 pm, and open again Saturday night. Sunday to Thursday we answer 24 hours."),
      ("Can you key all our doors to one key?", "Usually, yes. Front door, back door, side gate and basement can often run on one key, and a restricted key stops copies being made at the hardware store.")],
     "Locksmith in Borough Park (Boro Park), Brooklyn. Lockouts, lock changes, restricted keys, storefronts and gates on 13th Avenue. Call 718-255-9998.")

area("locksmith-midwood-brooklyn", "Midwood", ["11230", "11210"], 40.6200, -73.9600,
     "Locksmith Midwood Brooklyn",
     "<p>Midwood starts a few blocks from our shop on Avenue F. From Avenue J to Kings Highway, Coney Island Avenue to Brooklyn College, we're one of the closest locksmiths you can call.</p>",
     "<p>Midwood is a mix: large detached houses on the tree-lined blocks of Midwood Park and around Avenue J, pre-war apartment buildings along Ocean Avenue and Ocean Parkway, and shopping strips on Avenue J, Avenue M, Kings Highway and Coney Island Avenue. Older detached houses often have several entry doors, side doors and basement doors, each with its own key.</p>",
     ["House lockouts, including side and back doors",
      "Rekeying every door in a house to one key after moving in",
      "Deadbolts and security plates on back and basement doors",
      "Apartment and mailbox locks in the Ocean Avenue and Ocean Parkway buildings",
      "Storefront locks on Avenue J and Coney Island Avenue",
      "Safes in homes and businesses"],
     "We're a short drive away: down Ocean Parkway or Coney Island Avenue, or across Avenue F and Avenue J. One Google reviewer in Midwood timed us at about 15 minutes.",
     [("locksmith-ditmas-park-flatbush/", "Ditmas Park and Flatbush"), ("locksmith-kensington-brooklyn/", "Kensington"),
      ("locksmith-gravesend-brooklyn/", "Gravesend"), ("locksmith-sheepshead-bay-brooklyn/", "Sheepshead Bay")],
     [("Can you rekey all the doors in an older house?", "Yes. Older houses often have a mix of lock brands. We rekey what can be rekeyed and swap the cylinders that can't, so one key runs the house."),
      ("Do you go to Brooklyn College area?", "Yes, all of Midwood including the blocks around Brooklyn College and Midwood Park.")],
     "Locksmith in Midwood, Brooklyn, minutes from Avenue F. House and apartment lockouts, rekeying, deadbolts, storefronts and safes. Call 718-255-9998.")

area("locksmith-ditmas-park-flatbush", "Ditmas Park and Flatbush", ["11226", "11218", "11230"], 40.6410, -73.9620,
     "Locksmith Ditmas Park & Flatbush Brooklyn",
     "<p>Ditmas Park and Flatbush are just east of our shop across Ocean Parkway. Cortelyou Road, Newkirk Avenue and the Victorian blocks are a short drive from Avenue F.</p>",
     "<p>Victorian Flatbush has some of the most distinctive doors in Brooklyn: large freestanding wood-frame houses with porches, original front doors, side doors and old mortise locks. Further north and east, Flatbush is mostly pre-war apartment buildings along Ocean Avenue, Flatbush Avenue and the side streets, with busy storefronts on Flatbush Avenue, Church Avenue and Cortelyou Road.</p>",
     ["Lockouts at old Victorian front doors with mortise locks",
      "Repairing original mortise locks instead of drilling the door",
      "Apartment door cylinders and police locks in Ocean Avenue buildings",
      "Mailbox locks in pre-war buildings",
      "Storefront and gate locks on Flatbush Avenue, Church Avenue and Cortelyou Road",
      "Lock changes after a break-in"],
     "From Avenue F we cross Ocean Parkway and head up Coney Island Avenue or Ocean Avenue. Ditmas Park is typically one of our quickest areas.",
     [("locksmith-kensington-brooklyn/", "Kensington"), ("locksmith-midwood-brooklyn/", "Midwood"),
      ("locksmith-windsor-terrace-brooklyn/", "Windsor Terrace"), ("locksmith-park-slope-brooklyn/", "Park Slope")],
     [("Can you fix the original lock on my Victorian door?", "Often, yes. Many old mortise locks can be serviced or fitted with a new cylinder, which keeps the original hardware and the look of the door."),
      ("Do you cover East Flatbush and Prospect Lefferts Gardens?", "Yes. We cover all of Flatbush. Arrival times further east are a little longer, and we'll tell you the time when you call.")],
     "Locksmith in Ditmas Park and Flatbush, Brooklyn. Victorian door mortise locks, apartment lockouts, mailbox and storefront locks. Call 718-255-9998.")

area("locksmith-windsor-terrace-brooklyn", "Windsor Terrace", ["11218", "11215"], 40.6540, -73.9780,
     "Locksmith Windsor Terrace Brooklyn",
     "<p>Windsor Terrace sits between Prospect Park and Green-Wood Cemetery, just north of Kensington. From our shop on Avenue F we're up Ocean Parkway or Fort Hamilton Parkway in minutes.</p>",
     "<p>The neighborhood is mostly small attached row houses, some frame and some brick, on short blocks off Prospect Avenue and Prospect Park Southwest, plus apartment buildings near the park. Row houses usually have a vestibule door and an inner door, a back door to the yard, and sometimes a basement entrance, which adds up to a lot of locks for a small house.</p>",
     ["Lockouts at row-house front and vestibule doors",
      "Rekeying front, back and basement doors to one key",
      "High-security cylinders for street-level doors",
      "Smart locks and keypads for families and dog walkers",
      "Car lockouts on the blocks near the park"],
     "We come up Ocean Parkway or Fort Hamilton Parkway, so Windsor Terrace is one of our closer neighborhoods.",
     [("locksmith-kensington-brooklyn/", "Kensington"), ("locksmith-park-slope-brooklyn/", "Park Slope"),
      ("locksmith-ditmas-park-flatbush/", "Ditmas Park and Flatbush"), ("locksmith-borough-park/", "Borough Park")],
     [("Can you put a smart lock on a row-house door?", "Often, yes. We check that the door and deadbolt line up first, because a smart lock on a sticking door drains batteries and fails early.")],
     "Locksmith in Windsor Terrace, Brooklyn. Row-house lockouts, one-key rekeying, high-security cylinders and smart locks. Call 718-255-9998.")

area("locksmith-park-slope-brooklyn", "Park Slope", ["11215", "11217"], 40.6710, -73.9800,
     "Locksmith Park Slope Brooklyn",
     "<p>Park Slope is a quick drive from our shop in Kensington, up Prospect Park Southwest or along 7th Avenue. We handle brownstone doors, co-op apartments and storefronts from the South Slope to Flatbush Avenue.</p>",
     "<p>Park Slope is brownstone and limestone row houses, many split into co-ops and rentals, with pre-war apartment buildings along Prospect Park West and 8th Avenue and shops along 5th and 7th Avenue. Brownstone front doors are heavy double doors with mortise locks, often with a second set of vestibule doors behind them. A lot of those locks are older than anyone living there.</p>",
     ["Lockouts at brownstone double doors and vestibule doors",
      "Mortise lock repair and new cylinders for original doors",
      "Medeco and Mul-T-Lock upgrades for garden-level apartments",
      "Rekeying co-op and rental units between owners and tenants",
      "Building entrance and mailbox locks for co-op boards and managing agents",
      "Storefront locks on 5th and 7th Avenue"],
     "From Avenue F we take Prospect Park Southwest or Prospect Expressway toward the South Slope. Park Slope is a little further than Kensington, and we'll give you a real arrival time on the phone.",
     [("locksmith-windsor-terrace-brooklyn/", "Windsor Terrace"), ("locksmith-sunset-park-brooklyn/", "Sunset Park"),
      ("locksmith-kensington-brooklyn/", "Kensington"), ("locksmith-ditmas-park-flatbush/", "Ditmas Park and Flatbush")],
     [("Can you rekey the lock on a brownstone's original door?", "Usually. Most mortise locks take a standard cylinder, so we can rekey it or swap in a high-security cylinder without touching the door itself."),
      ("Do you work with co-op boards?", "Yes. Building entrance cylinders, mailbox locks and restricted keys for the whole building. For intercoms and key fobs, our sister company Jacob Intercom does that work.")],
     "Locksmith in Park Slope, Brooklyn. Brownstone door mortise locks, co-op lock changes, Medeco upgrades and storefronts on 5th and 7th Ave. 718-255-9998.")

area("locksmith-bensonhurst-brooklyn", "Bensonhurst", ["11214", "11204"], 40.6020, -73.9940,
     "Locksmith Bensonhurst Brooklyn",
     "<p>Bensonhurst is straight down McDonald Avenue and Bay Parkway from our shop. From 18th Avenue to 86th Street, we cover the whole neighborhood.</p>",
     "<p>Bensonhurst is mostly two-family and semi-detached brick houses, with apartment buildings along Bay Parkway and 86th Street and long commercial strips on 18th Avenue, 86th Street and Bay Parkway. Two-family houses mean shared hallways, separate apartment doors and owners who rent one floor and need to control the keys.</p>",
     ["Rekeying the rental floor of a two-family house between tenants",
      "Lockouts in houses and apartment buildings",
      "Gate locks and storefront locks on 86th Street and 18th Avenue",
      "High-security cylinders for street and hallway doors",
      "Car lockouts and car keys"],
     "We head down McDonald Avenue or Bay Parkway from Avenue F. Bensonhurst is close enough that we're usually there quickly.",
     [("locksmith-borough-park/", "Borough Park"), ("locksmith-gravesend-brooklyn/", "Gravesend"),
      ("locksmith-dyker-heights-brooklyn/", "Dyker Heights"), ("locksmith-bay-ridge-brooklyn/", "Bay Ridge")],
     [("I rent out the second floor of my house. What should I do between tenants?", "Rekey the apartment door and any shared doors the tenant had keys to. It's quick, and you keep the locks you have.")],
     "Locksmith in Bensonhurst, Brooklyn. Two-family house rekeys, lockouts, gate and storefront locks on 86th St and 18th Ave, car keys. 718-255-9998.")

area("locksmith-gravesend-brooklyn", "Gravesend", ["11223", "11229"], 40.5950, -73.9750,
     "Locksmith Gravesend Brooklyn",
     "<p>Gravesend runs south of Avenue P toward Avenue X, straight down Ocean Parkway and McDonald Avenue from our shop.</p>",
     "<p>Gravesend is mostly one- and two-family houses, many of them large and detached, with apartment buildings along Ocean Parkway and Kings Highway and shops on Kings Highway, Avenue U and McDonald Avenue. Bigger houses mean more doors, garage entries and side gates.</p>",
     ["Rekeying every door in a house to one key",
      "Deadbolts and reinforced strikes on side and garage doors",
      "Smart and keypad locks for large households",
      "Lockouts in houses and apartments",
      "Safes for homes and businesses",
      "Storefront locks on Kings Highway and Avenue U"],
     "We come straight down Ocean Parkway or McDonald Avenue from Avenue F.",
     [("locksmith-midwood-brooklyn/", "Midwood"), ("locksmith-bensonhurst-brooklyn/", "Bensonhurst"),
      ("locksmith-sheepshead-bay-brooklyn/", "Sheepshead Bay")],
     [("Do you install safes in homes?", "Yes. We supply and bolt down home safes, and open and repair existing ones. See our [[safe-locksmith-brooklyn/|safe services]].")],
     "Locksmith in Gravesend, Brooklyn. House lockouts, rekeying, deadbolts, smart locks, safes and storefronts on Kings Hwy. Call 718-255-9998.")

area("locksmith-sunset-park-brooklyn", "Sunset Park", ["11220", "11232"], 40.6450, -74.0120,
     "Locksmith Sunset Park Brooklyn",
     "<p>Sunset Park is a short drive west from our shop along Fort Hamilton Parkway. We cover the whole neighborhood, from the 8th Avenue shops to the 5th Avenue strip and the industrial waterfront.</p>",
     "<p>Sunset Park is brick and brownstone row houses on the side streets, apartment buildings along 4th to 8th Avenue, very busy shopping on 8th Avenue and 5th Avenue, and warehouses and studios near the waterfront and Industry City. That means a lot of storefronts, roll-down gates and commercial doors alongside the homes.</p>",
     ["Storefront locks and roll-down gate padlocks on 8th and 5th Avenue",
      "Rekeying commercial doors after staff turnover",
      "Lockouts in row houses and apartment buildings",
      "Mailbox locks for new tenants",
      "Master key systems for small businesses with several doors"],
     "We head west on Fort Hamilton Parkway or 39th Street from Avenue F.",
     [("locksmith-borough-park/", "Borough Park"), ("locksmith-park-slope-brooklyn/", "Park Slope"),
      ("locksmith-bay-ridge-brooklyn/", "Bay Ridge"), ("locksmith-windsor-terrace-brooklyn/", "Windsor Terrace")],
     [("Can you replace a cut gate padlock first thing in the morning?", "Yes, during our hours. Call as early as you need, and we'll bring a heavy-duty padlock keyed the way you want.")],
     "Locksmith in Sunset Park, Brooklyn. Storefront and gate locks on 8th and 5th Ave, commercial rekeying, lockouts and mailbox locks. 718-255-9998.")

area("locksmith-bay-ridge-brooklyn", "Bay Ridge", ["11209"], 40.6260, -74.0300,
     "Locksmith Bay Ridge Brooklyn",
     "<p>Bay Ridge is the far southwest corner of our area. It takes a little longer to get there than Kensington, and we'll always give you an honest arrival time on the phone.</p>",
     "<p>Bay Ridge has pre-war co-op buildings along Shore Road and Ridge Boulevard, one- and two-family houses on the side streets, and restaurants and shops along 3rd Avenue, 5th Avenue and 86th Street. Co-op buildings mean building entrance locks, mailbox banks and apartment doors with decades-old cylinders.</p>",
     ["Apartment lockouts in Shore Road and Ridge Boulevard co-ops",
      "Mailbox lock replacement for new owners and tenants",
      "Rekeying after buying a co-op or house",
      "Storefront and restaurant locks on 3rd and 5th Avenue",
      "Car lockouts and car key replacement"],
     "From Avenue F we take Fort Hamilton Parkway or the Gowanus toward Bay Ridge. It's further than our closest neighborhoods, so we'll quote you a real time when you call.",
     [("locksmith-dyker-heights-brooklyn/", "Dyker Heights"), ("locksmith-sunset-park-brooklyn/", "Sunset Park"),
      ("locksmith-bensonhurst-brooklyn/", "Bensonhurst")],
     [("Just bought a co-op. Should I change the lock?", "Yes. Rekey the apartment door and the mailbox lock. You don't know how many keys the previous owners, cleaners and contractors had.")],
     "Locksmith in Bay Ridge, Brooklyn. Co-op apartment lockouts, rekeying, mailbox locks and storefronts on 3rd and 5th Ave. Call 718-255-9998.")

area("locksmith-dyker-heights-brooklyn", "Dyker Heights", ["11228"], 40.6210, -74.0150,
     "Locksmith Dyker Heights Brooklyn",
     "<p>Dyker Heights is a short drive southwest of our shop. Yes, the blocks famous for their Christmas lights; we work on the doors behind them all year.</p>",
     "<p>Dyker Heights is mostly detached one- and two-family houses, many of them large, with driveways, garages, side gates and multiple entry doors. Shopping is along 13th Avenue and 86th Street.</p>",
     ["Rekeying all the doors of a house to one key",
      "High-security deadbolts and reinforced strikes",
      "Smart locks and keypads",
      "Safes for homes",
      "Garage and side-gate locks",
      "Car lockouts and car keys from the driveway"],
     "We head down Fort Hamilton Parkway or 13th Avenue from Avenue F.",
     [("locksmith-bay-ridge-brooklyn/", "Bay Ridge"), ("locksmith-bensonhurst-brooklyn/", "Bensonhurst"),
      ("locksmith-borough-park/", "Borough Park")],
     [("Can one key open my front door, side door and garage?", "Often, yes, if the locks take the same key type. If they don't, we swap the cylinders so they do.")],
     "Locksmith in Dyker Heights, Brooklyn. House rekeying to one key, high-security deadbolts, smart locks, safes and garage locks. Call 718-255-9998.")

area("locksmith-sheepshead-bay-brooklyn", "Sheepshead Bay", ["11229", "11235"], 40.5870, -73.9540,
     "Locksmith Sheepshead Bay Brooklyn",
     "<p>Sheepshead Bay is at the south end of our area, down Ocean Parkway, Coney Island Avenue or Ocean Avenue from our shop.</p>",
     "<p>Sheepshead Bay has bungalows and small houses on the courts near the water, newer condo buildings, large apartment complexes off Nostrand Avenue and Avenue Z, and shops and restaurants on Emmons Avenue and Sheepshead Bay Road. Condo and apartment buildings mean apartment door locks, mailbox locks and building entrances.</p>",
     ["Apartment and condo lockouts",
      "Mailbox lock replacements",
      "Rekeying after a move",
      "Storefront and restaurant locks on Emmons Avenue",
      "Car lockouts in building lots and on the street"],
     "We drive down Ocean Parkway or Coney Island Avenue. It's a little further than central Brooklyn, and we'll give you an honest arrival time on the phone.",
     [("locksmith-gravesend-brooklyn/", "Gravesend"), ("locksmith-midwood-brooklyn/", "Midwood")],
     [("Do you cover Manhattan Beach and Brighton Beach?", "Yes. Both are close to Sheepshead Bay and in our area.")],
     "Locksmith in Sheepshead Bay, Brooklyn. Apartment and condo lockouts, mailbox locks, rekeying and storefronts on Emmons Ave. Call 718-255-9998.")

AREAS_HUB = """
<section class="hero hero-page"><div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><a href="{{u:}}">Home</a><span aria-hidden="true">/</span><span aria-current="page">Brooklyn areas</span></nav>
<div class="hero-copy"><h1>Locksmith service across Brooklyn</h1>
<p class="lead">We're based at 209 Avenue F in Kensington and work only in Brooklyn. The closer you are, the faster we're there, but we cover the whole borough. Call {{tel}}.</p></div>
</div></section>
<section class="band"><div class="wrap">
<div class="band-head"><div><h2>Neighborhoods we cover most</h2><p class="band-sub">Distances are straight-line from our shop on Avenue F.</p></div></div>
<div class="area-grid">AREA_GRID</div>
</div></section>
<section class="band band-cream"><div class="wrap" style="max-width:900px">
<h2 style="margin-bottom:16px">Also in Brooklyn</h2>
<p>We also take jobs in Crown Heights, Prospect Lefferts Gardens, East Flatbush, Marine Park, Mill Basin, Bergen Beach, Brighton Beach, Manhattan Beach, Coney Island, Bath Beach, Gowanus, Carroll Gardens, Cobble Hill, Boerum Hill, Prospect Heights, Fort Greene, Clinton Hill, Bed-Stuy, Williamsburg and Greenpoint. Arrival times in north Brooklyn are longer, and we'll tell you the real time on the phone before you decide.</p>
</div></section>
"""
page(path="areas/", nav="Brooklyn areas", html=AREAS_HUB,
     title="Brooklyn Locksmith Service Areas | ANJ Locksmith",
     desc="ANJ Locksmith serves Brooklyn only: Kensington, Borough Park, Midwood, Ditmas Park, Flatbush, Park Slope, Bay Ridge, Bensonhurst and more.",
     h1="Locksmith service across Brooklyn")
