from diagrams import figure, photo
# Page content. Each page is plain HTML; {{CTA}} inserts a call box.

GUIDES = [
    ("crawl-space-failed-home-inspection", "Crawl space failed the home inspection", "What the common write-ups mean, what to fix before closing, and how to avoid overpaying under a deadline."),
    ("sagging-floors-crawl-space", "Sagging, bouncy or uneven floors", "How floor problems trace back to the crawl space, and the difference between a cheap fix and a structural one."),
    ("crawl-space-moisture-and-mold", "Moisture, musty smells and mold", "Why Triad crawl spaces get damp, the warning signs, and whether you need a vapor barrier or dehumidifier."),
    ("crawl-space-encapsulation-cost", "What encapsulation costs", "What goes into a crawl space encapsulation quote and what drives the price up or down."),
]

CITIES = [
    ("greensboro-nc-crawl-space-repair", "Greensboro"),
    ("high-point-nc-crawl-space-repair", "High Point"),
    ("burlington-nc-crawl-space-repair", "Burlington"),
]

NEARBY = "Greensboro, High Point, Burlington, Kernersville, Jamestown, Summerfield, Oak Ridge, Graham, Mebane, Elon, Asheboro, Archdale, Thomasville and Winston-Salem"


def guide_cards(exclude=None):
    return '<div class="grid">' + "".join(
        f'<div class="card"><h3>{t}</h3><p>{d}</p><a class="more" href="/{s}">Read the guide →</a></div>'
        for s, t, d in GUIDES if s != exclude) + "</div>"


def build(page, article, cta, C):
    out = []
    phone = C["PHONE_DISPLAY"]

    # ---------------- HOME ----------------
    home = f"""
<section class="hero"><div class="wrap">
<h1>Crawl space or foundation trouble in the Triad?</h1>
<p class="lead">Musty smells, standing water, sagging floors or a bad home inspection report. Get plain answers here, or call to be connected with a local crawl space pro.</p>
<a class="btn" href="tel:{C['PHONE_TEL']}">Call {phone}</a>
<p class="note">Free to call · Serving Greensboro, High Point, Burlington and surrounding areas</p>
</div></section>
<main><div class="wrap">
<section><h2>What's going on under your house?</h2>{guide_cards()}</section>
<section><h2>How it works</h2>
<ol class="steps">
<li><strong>Call us.</strong> Tell us what you're seeing: water, smells, soft floors, or a list from your home inspector.</li>
<li><strong>Get connected with a local company.</strong> Your call goes to an independent crawl space or foundation contractor that serves your area.</li>
<li><strong>Get an inspection and a written estimate.</strong> Many local companies inspect for free. Compare more than one quote before you sign anything.</li>
</ol>
<p><a href="/how-it-works">More about how this service works →</a></p></section>
<section><h2>Why Triad crawl spaces have problems</h2>
<p>Most homes in the Piedmont Triad sit on a crawl space rather than a slab or basement. Our humid summers, heavy rains and red clay soil, which holds water and drains slowly, make those crawl spaces prone to moisture. Over years, damp air leads to wood rot, mold, sagging floor framing, higher energy bills and pests.</p>
{photo('standing-water')}
{figure('crawl-space-moisture')}
<p>The good news: most problems are fixable, and catching them early is far cheaper than waiting.</p>
{{{{CTA}}}}</section>
<section><h2>Areas we serve</h2>
<div class="grid">{''.join(f'<div class="card"><h3>{n}</h3><a class="more" href="/{s}">Crawl space help in {n} →</a></div>' for s, n in CITIES)}</div>
<p>Also serving {NEARBY}. <a href="/areas-we-serve">See all areas →</a></p></section>
</div></main>"""
    out.append(page("index", f"Crawl Space & Foundation Repair Help | Greensboro, High Point, Burlington NC",
        "Crawl space moisture, mold, sagging floors or a failed home inspection in the NC Triad? Get plain answers and connect with a local crawl space pro.",
        home, faq=[
            ("Is it free to call?", "Yes. Calling is free and there's no obligation. You'll be connected with an independent local contractor, who can schedule an inspection and give you an estimate."),
            ("Are you a contractor?", f"No. {C['SITE_NAME']} is a referral service. We don't do repairs ourselves. Local companies may pay us for referrals, which is how we keep this free for homeowners."),
            ("How fast can someone come out?", "It depends on the company and the season, but many local crawl space companies can schedule an inspection within a few days. If you're under a home-sale deadline, say so when you call."),
        ]))

    # ---------------- GUIDES INDEX ----------------
    out.append(page("crawl-space-guides", "Crawl Space Guides for Triad Homeowners",
        "Plain-language guides to crawl space moisture, mold, sagging floors, failed home inspections and encapsulation costs in the NC Triad.",
        f'<main><div class="wrap"><article><h1>Crawl space guides</h1><p class="meta">Plain answers for Triad homeowners</p>{guide_cards()}{{{{CTA}}}}</article></div></main>',
        crumbs="Guides"))

    # ---------------- FAILED INSPECTION ----------------
    out.append(page("crawl-space-failed-home-inspection",
        "Crawl Space Failed Home Inspection? What to Do Next (NC Triad)",
        "Home inspector flagged the crawl space? What common write-ups mean, what usually needs fixing before closing, and how to get quotes fast in the Triad.",
        article("Your crawl space failed the home inspection. Now what?", "For buyers and sellers in Greensboro, High Point, Burlington and the Triad", f"""
<div class="quick"><p class="qlabel">Quick answer</p><p>Most crawl space problems found during a home inspection are fixable. In the first few days, get the inspector's notes and photos, book an inspection with a crawl space specialist (many are free), and get two or three written estimates. Those estimates give you a number to negotiate a repair, credit or price change before your closing deadline.</p></div>
<p>Crawl space issues are one of the most common items on home inspection reports in central North Carolina. Seeing them in writing, often with photos of damp wood or white fuzz, can feel alarming in the middle of a sale. Usually the problem is fixable. The key is understanding what was actually found and getting a qualified opinion quickly.</p>
<h2>Common crawl space write-ups and what they mean</h2>
<p>It helps to know the parts an inspector is looking at:</p>
{figure('crawl-space-anatomy')}
<ul>
<li><strong>High moisture readings in the wood.</strong> Damp framing. Not a disaster on its own, but if it stays wet it leads to rot and mold.</li>
<li><strong>Microbial growth or "suspected mold."</strong> Often surface growth on joists from humid air. Usually treated, and the moisture source fixed so it doesn't return.</li>
<li><strong>Standing water.</strong> Water is getting in from outside, from poor grading, gutters or groundwater. Usually needs drainage work, such as a French drain or sump pump.</li>
<li><strong>Missing, torn or inadequate vapor barrier.</strong> The plastic over the dirt floor is damaged or missing, letting ground moisture into the air.</li>
<li><strong>Wood rot or damaged joists, beams or sills.</strong> Structural framing has deteriorated. Needs a structural repair, such as sistering joists or adding support posts.</li>
<li><strong>Sagging or improperly supported framing.</strong> Floors may feel bouncy or uneven. Often fixed with added supports. See our <a href="/sagging-floors-crawl-space">sagging floors guide</a>.</li>
<li><strong>Wood-destroying insects.</strong> Termites or wood-boring beetles. Usually a pest control item, plus repair of any damage.</li>
</ul>
{photo('torn-vapor-barrier')}
<div class="callout"><strong>Under a closing deadline?</strong> Tell the contractor your closing date when you call. Many crawl space companies are used to working on home-sale timelines and can prioritize an inspection.</div>
<h2>What to do next</h2>
<h3>1. Get the inspector's notes and photos</h3>
<p>Ask for the full report section, photos and any moisture readings. A contractor can quote more accurately with these in hand.</p>
<h3>2. Get a specialist inspection</h3>
<p>A general home inspector flags problems; a crawl space or foundation company diagnoses the cause and prices the fix. Many offer free inspections.</p>
<h3>3. Get more than one written estimate</h3>
<p>Prices and recommended scope vary a lot between companies. Two or three written estimates help you separate what's needed from upsells.</p>
<h3>4. Decide how to handle it in the deal</h3>
<p>Buyers and sellers commonly handle crawl space repairs as a repair before closing, a price reduction, or a seller credit. Your real estate agent can advise on what's typical; written estimates give you a number to negotiate with.</p>
<h2>Repair or full encapsulation?</h2>
<p>Not every failed inspection needs a full encapsulation. Sometimes the fix is narrower: replacing a vapor barrier, fixing gutters and grading, treating surface mold, or repairing a few joists. Full encapsulation can be worth it for chronic moisture, but be cautious of anyone who recommends it without explaining why. Our <a href="/crawl-space-encapsulation-cost">encapsulation cost guide</a> explains what goes into the price.</p>
{{{{CTA}}}}
"""), crumbs='<a href="/crawl-space-guides">Guides</a> › Failed home inspection', faq=[
            ("Will a crawl space problem kill my home sale?", "Usually not. Crawl space repairs are common in North Carolina home sales and are often handled with a repair, credit or price adjustment. Getting written estimates quickly keeps the deal moving."),
            ("Who should pay for crawl space repairs found during inspection?", "It's negotiated between buyer and seller. Common outcomes are the seller making repairs before closing, a seller credit, or a lower price. Your agent can advise on what's typical locally."),
            ("Can I just use the home inspector's recommendation?", "Home inspectors identify issues but generally don't diagnose causes or price repairs. A crawl space specialist can tell you what's actually needed and what it will cost."),
        ]))

    # ---------------- SAGGING FLOORS ----------------
    out.append(page("sagging-floors-crawl-space",
        "Sagging or Bouncy Floors? Crawl Space Causes & Fixes (Greensboro, NC)",
        "Uneven, sagging or bouncy floors often start in the crawl space. Learn the common causes, warning signs and repair options for Triad homes.",
        article("Sagging, bouncy or uneven floors", "When floor problems start in the crawl space", f"""
<div class="quick"><p class="qlabel">Quick answer</p><p>Sagging or bouncy floors in a crawl space home usually come from moisture-damaged wood, support posts spaced too far apart, or posts sinking into soft soil. The usual fix is adding adjustable steel support posts on concrete pads, strengthening weak joists, and fixing the moisture that caused the damage. Sagging tends to get worse slowly, so it's worth an inspection sooner rather than later.</p></div>
<p>If a marble rolls across your kitchen, a floor feels springy when you walk, or doors have started sticking, the cause is often underneath the house. In crawl space homes, the floor is held up by wood framing (joists, beams and support posts) that can weaken over time.</p>
<h2>Warning signs</h2>
<ul>
<li>Floors that dip, slope or feel soft or bouncy</li>
<li>Doors and windows that stick or won't latch</li>
<li>Gaps between floors and baseboards, or new cracks in drywall above doors</li>
<li>Tile or hardwood cracking or separating</li>
<li>Dishes rattling when someone walks by</li>
</ul>
<h2>Common causes</h2>
<h3>Moisture and wood rot</h3>
<p>The most common cause in the Triad. Years of humid crawl space air or water exposure soften and rot joists, beams and sill plates. Rotting wood loses strength and begins to sag.</p>
<h3>Support posts that are too far apart or sinking</h3>
<p>Older homes, and homes with later additions, sometimes have beams spanning too far between supports. Posts on undersized footings can also sink into soft, wet clay soil.</p>
<h3>Cut, notched or overloaded joists</h3>
<p>Past plumbing, HVAC or remodeling work sometimes cuts into joists. Heavy items such as a large tub, piano or kitchen island can overload framing that wasn't designed for them.</p>
<h3>Pests</h3>
<p>Termites and wood-boring beetles weaken framing from the inside.</p>
<h2>How it's usually fixed</h2>
{figure('sagging-floor-repair')}
{photo('steel-support-posts')}
<ul>
<li><strong>Adjustable steel support posts (jacks).</strong> Added under sagging beams to shorten spans and gradually lift the floor back toward level.</li>
<li><strong>Sistering joists.</strong> Fastening new lumber alongside weak or damaged joists to restore strength.</li>
<li><strong>Replacing rotted beams or sill plates.</strong> For more advanced damage.</li>
<li><strong>Fixing the moisture source.</strong> Without it, new wood can rot too. This may mean a vapor barrier, drainage, a dehumidifier or encapsulation.</li>
</ul>
<div class="callout"><strong>Don't wait too long.</strong> Sagging usually gets worse gradually, and a few supports today often cost far less than replacing rotted framing later.</div>
<p>A crawl space or foundation specialist can inspect the framing, measure how far floors are out of level, and explain whether you need a few supports or a bigger structural repair.</p>
{{{{CTA}}}}
"""), crumbs='<a href="/crawl-space-guides">Guides</a> › Sagging floors', faq=[
            ("Is a sagging floor dangerous?", "Most sagging develops slowly and isn't an immediate emergency, but it can signal rot or failing supports that get worse over time. Have it inspected, especially if it's changing quickly or you see cracked framing."),
            ("Can floors be leveled completely?", "Floors can usually be raised and stabilized, but older homes are rarely perfectly level, and lifting too fast can crack drywall or tile. Good contractors raise floors gradually."),
            ("Is this a foundation problem or a crawl space problem?", "It can be either. Many sagging floors come from the wood framing in the crawl space, not the foundation walls themselves. A specialist can tell you which."),
        ]))

    # ---------------- MOISTURE & MOLD ----------------
    out.append(page("crawl-space-moisture-and-mold",
        "Crawl Space Moisture, Musty Smell & Mold in the NC Triad",
        "Why Triad crawl spaces get damp, the warning signs of moisture and mold, and when you need a vapor barrier, dehumidifier or drainage.",
        article("Crawl space moisture, musty smells and mold", "Why Triad crawl spaces get damp and what to do about it", f"""
<div class="quick"><p class="qlabel">Quick answer</p><p>A musty smell, damp wood or dripping ducts usually mean humid air and ground moisture are getting into the crawl space. Start with the cheap fixes: clean gutters, extend downspouts and slope soil away from the house. If that isn't enough, the next steps are a better vapor barrier, a crawl space dehumidifier, drainage if water pools, or full encapsulation.</p></div>
<p>A musty smell inside the house, especially in summer, is one of the most common signs of a damp crawl space. Air from the crawl space moves up into the living space, so what happens under the house affects the air you breathe and your energy bills.</p>
<h2>Why it happens here</h2>
{figure('crawl-space-moisture')}
<ul>
<li><strong>Humid summers.</strong> Warm, humid outdoor air enters through vents and condenses on cooler surfaces like ducts, pipes and floor framing.</li>
<li><strong>Red clay soil.</strong> Piedmont clay holds water and drains slowly, so moisture lingers around and under foundations.</li>
<li><strong>Bare dirt floors.</strong> Exposed soil, or a torn or thin vapor barrier, lets ground moisture evaporate into the crawl space.</li>
<li><strong>Water from outside.</strong> Clogged gutters, short downspouts and soil sloping toward the house send rainwater into the crawl space.</li>
</ul>
<h2>Signs of a moisture problem</h2>
<ul>
<li>Musty or earthy smell in the house</li>
<li>Higher indoor humidity, or a home that feels clammy</li>
<li>Condensation dripping from ducts or pipes</li>
<li>White, gray or black growth on joists</li>
<li>Standing water or wet soil after rain</li>
<li>More bugs, especially camel crickets</li>
<li>Cupping hardwood floors</li>
</ul>
{photo('moldy-joists')}
<h2>Common fixes, from simplest to most complete</h2>
<h3>Fix the water outside</h3>
<p>Clean gutters, extend downspouts well away from the house, and regrade soil to slope away. Cheap, and sometimes enough on its own.</p>
<h3>Install or replace the vapor barrier</h3>
<p>A heavier plastic liner over the dirt floor cuts down on ground moisture. Thicker liners hold up better when people crawl over them.</p>
<h3>Add a crawl space dehumidifier</h3>
<p>A dehumidifier built for crawl spaces controls humidity year-round. It works best in a crawl space that's been sealed or encapsulated.</p>
<h3>Drainage: French drain or sump pump</h3>
<p>If water pools in the crawl space, it needs a path out. Drains collect water and a sump pump removes it.</p>
{photo('standing-water')}
{figure('crawl-space-drainage')}
<h3>Full encapsulation</h3>
<p>Seals the crawl space with a heavy liner on the floor and walls, closes the vents, and controls humidity with a dehumidifier. The most complete fix for chronic moisture. See <a href="/crawl-space-encapsulation-cost">what it costs</a>.</p>
<h2>What about the mold itself?</h2>
<p>Surface mold on joists is common in damp crawl spaces. It's usually treated and the wood cleaned, but it will come back unless the moisture problem is fixed. If anyone in your home has health concerns, talk to a doctor; for large amounts of mold, consider a professional mold assessment.</p>
{{{{CTA}}}}
"""), crumbs='<a href="/crawl-space-guides">Guides</a> › Moisture and mold', faq=[
            ("Do I need a crawl space dehumidifier in North Carolina?", "Many Triad homes benefit from one, especially sealed or encapsulated crawl spaces. In a vented crawl space a dehumidifier struggles because it's drying outdoor air. A specialist can measure humidity and tell you whether you need one."),
            ("Should crawl space vents be open or closed?", "Traditional vented crawl spaces let humid summer air in, which can make moisture worse in our climate. Closing vents only makes sense as part of a properly sealed crawl space with moisture control, so get advice before closing them."),
            ("Is crawl space mold dangerous?", "Surface mold in crawl spaces is common. Whether it affects health depends on the amount and the people in the home. Fixing the moisture source matters most, because mold returns if the crawl space stays damp."),
        ]))

    # ---------------- ENCAPSULATION COST ----------------
    out.append(page("crawl-space-encapsulation-cost",
        "Crawl Space Encapsulation Cost in Greensboro & the NC Triad",
        "What goes into a crawl space encapsulation quote in the Triad, what drives the price up or down, and how to compare estimates.",
        article("What does crawl space encapsulation cost?", "How quotes are built, and how to compare them", f"""
<div class="quick"><p class="qlabel">Quick answer</p><p>Crawl space encapsulation in the Triad commonly costs several thousand dollars, and jobs that add drainage or structural repairs can reach five figures. The price depends on the crawl space's size and access, standing water, mold treatment and any repairs. Get two or three written quotes and compare them line by line before you sign.</p></div>
<p>There's no single price for encapsulation, because no two crawl spaces are alike. Quotes in the Triad commonly run several thousand dollars, and jobs that include drainage or structural repairs can reach five figures. The only way to get a real number is an inspection and a written estimate. Here's what drives the price, so you can read those estimates with confidence.</p>
<h2>What's usually included</h2>
{photo('encapsulated-crawl-space')}
{figure('crawl-space-encapsulation')}
<ul>
<li><strong>Liner.</strong> A heavy plastic liner sealed over the floor and usually up the walls. Thicker liners cost more but last longer.</li>
<li><strong>Sealing vents and openings.</strong> Closing vents and gaps so humid outdoor air stays out.</li>
<li><strong>Dehumidifier.</strong> A crawl space dehumidifier to keep humidity under control.</li>
<li><strong>Insulation.</strong> Sometimes on the walls, or replacing old, wet insulation between floor joists.</li>
<li><strong>Prep work.</strong> Removing debris, old insulation and old vapor barrier.</li>
</ul>
<h2>What pushes the price up</h2>
<ul>
<li><strong>Size.</strong> Larger crawl spaces need more material and labor.</li>
<li><strong>Tight access.</strong> Low clearance and hard-to-reach areas slow the work.</li>
<li><strong>Standing water.</strong> A French drain or sump pump adds cost.</li>
<li><strong>Mold treatment.</strong> Cleaning and treating framing before sealing.</li>
<li><strong>Structural repairs.</strong> Added supports, sistered joists or replaced wood.</li>
<li><strong>Old insulation removal.</strong> Pulling out wet, sagging fiberglass takes time.</li>
</ul>
<h2>How to compare quotes</h2>
<ol>
<li><strong>Get at least two or three written estimates.</strong> Scope and price vary widely.</li>
<li><strong>Compare line by line.</strong> Check liner thickness, whether walls are covered, the dehumidifier model, and what drainage is included.</li>
<li><strong>Ask what's required versus recommended.</strong> A good contractor will explain which items fix the problem and which are upgrades.</li>
<li><strong>Read the warranty.</strong> Know what's covered, for how long, and whether it transfers if you sell.</li>
<li><strong>Ask about ongoing costs.</strong> Dehumidifiers use electricity and need occasional maintenance.</li>
<li><strong>Be wary of pressure.</strong> "Today only" discounts on a big project are a red flag. Take time to compare.</li>
</ol>
<div class="callout"><strong>Is it worth it?</strong> For chronic moisture, mold or musty smells, encapsulation can protect the framing, improve indoor air and comfort, and help with energy use. For a minor problem, a smaller fix like a new vapor barrier or better gutters may be enough.</div>
<p>Financing is often available from larger crawl space companies. Ask about it when you get your estimate.</p>
{{{{CTA}}}}
"""), crumbs='<a href="/crawl-space-guides">Guides</a> › Encapsulation cost', faq=[
            ("Why do encapsulation quotes vary so much?", "Companies propose different scopes: liner thickness, wall coverage, drainage, dehumidifier size and structural work. Comparing line by line usually explains the difference."),
            ("Do I need encapsulation or just a vapor barrier?", "If the crawl space is dry and the problem is a damaged liner, a new vapor barrier may be enough. Chronic humidity, mold or musty smells usually call for a fuller fix. A specialist can measure moisture and advise."),
            ("Does encapsulation lower energy bills?", "It can help, since a sealed, drier crawl space reduces the humid air your HVAC system has to deal with. How much depends on the home."),
        ]))

    # ---------------- CITY PAGES ----------------
    city_intro = {
        "Greensboro": "From older homes in neighborhoods like Fisher Park, Lindley Park and Sunset Hills to newer subdivisions across Guilford County, many Greensboro homes are built over crawl spaces. Older homes often have original framing, thin or missing vapor barriers and decades of exposure to humid summers. Newer homes aren't immune either, since poor grading or gutters can send water underneath within a few years.",
        "High Point": "High Point's housing ranges from older homes near Emerywood and the historic neighborhoods to newer construction toward Jamestown and Archdale. Many sit on crawl spaces over the same water-holding Piedmont clay found across the Triad, which makes moisture control and framing condition common concerns, especially in older homes.",
        "Burlington": "Burlington and the rest of Alamance County include plenty of older homes, from mill-era houses to mid-century neighborhoods, alongside newer construction toward Mebane and Elon. Many are built over crawl spaces, and older framing combined with humid summers and clay soil makes moisture and sagging floors common issues.",
    }
    city_photo = {'Greensboro': 'torn-vapor-barrier', 'High Point': 'moldy-joists', 'Burlington': 'standing-water'}
    for slug, name in CITIES:
        body = article(f"Crawl space & foundation repair help in {name}, NC", f"Connect with a local crawl space pro serving {name}", f"""
<div class="quick"><p class="qlabel">Quick answer</p><p>The most common crawl space problems in {name} are moisture, mold, sagging floors and items flagged on home inspections. Calling the number on this site connects you with an independent local crawl space or foundation company that serves {name}. Many offer free inspections, and it's worth getting written estimates from more than one company before hiring.</p></div>
<p>{city_intro[name]}</p>
<p>If you're dealing with a musty smell, standing water, sagging floors or a home inspection report that flagged the crawl space, call to be connected with a local, independent crawl space or foundation company that serves {name}.</p>
{{{{CTA}}}}
<h2>Common crawl space problems in {name}</h2>
{photo(city_photo[name])}
<ul>
<li><strong>Moisture and humidity.</strong> Humid summer air and damp soil lead to wet wood, mold and musty smells. <a href="/crawl-space-moisture-and-mold">Learn more</a></li>
<li><strong>Sagging or bouncy floors.</strong> Often from rotted or under-supported framing. <a href="/sagging-floors-crawl-space">Learn more</a></li>
<li><strong>Failed home inspections.</strong> Crawl space items are common on {name} inspection reports. <a href="/crawl-space-failed-home-inspection">Learn more</a></li>
<li><strong>Standing water.</strong> Poor drainage, gutters or grading sending water under the house.</li>
<li><strong>Old or damaged vapor barriers and insulation.</strong> Torn plastic and sagging, wet insulation.</li>
</ul>
<h2>Services local companies commonly offer</h2>
{figure('crawl-space-encapsulation')}
<ul>
<li>Crawl space inspections</li>
<li>Vapor barriers and full encapsulation (<a href="/crawl-space-encapsulation-cost">cost guide</a>)</li>
<li>Crawl space dehumidifiers</li>
<li>French drains and sump pumps</li>
<li>Joist sistering, support posts and floor leveling</li>
<li>Mold treatment and insulation replacement</li>
</ul>
<h2>Tips for hiring in {name}</h2>
<ul>
<li>Get two or three written estimates and compare them line by line.</li>
<li>Confirm the company is licensed and insured for the work it's doing.</li>
<li>Ask what's required to fix the problem versus what's an upgrade.</li>
<li>Read the warranty, and ask whether it transfers if you sell.</li>
</ul>
<p>We also help homeowners in nearby areas, including {NEARBY}.</p>
{{{{CTA}}}}
""")
        out.append(page(slug, f"Crawl Space Repair {name}, NC | Encapsulation, Moisture & Sagging Floors",
            f"Crawl space problems in {name}, NC? Moisture, mold, sagging floors or a failed inspection. Get connected with a local crawl space and foundation pro.",
            body, crumbs=f'<a href="/areas-we-serve">Areas</a> › {name}', faq=[
                (f"Is calling free for {name} homeowners?", "Yes. It's free and there's no obligation. You'll be connected with an independent local company that can schedule an inspection."),
                (f"Do companies serve all of {name}?", f"Local crawl space companies generally serve {name} and surrounding communities. When you call, mention your address or zip code."),
            ]))

    # ---------------- AREAS ----------------
    out.append(page("areas-we-serve", "Areas We Serve | Crawl Space Help Across the NC Triad",
        "Crawl space and foundation help across the Piedmont Triad, including Greensboro, High Point, Burlington, Kernersville and nearby communities.",
        article("Areas we serve", "Across the Piedmont Triad of North Carolina", f"""
<p>We connect homeowners with independent crawl space and foundation companies across the Triad.</p>
<div class="grid">{''.join(f'<div class="card"><h3>{n}</h3><a class="more" href="/{s}">Crawl space help in {n} →</a></div>' for s, n in CITIES)}</div>
<h2>Also serving</h2>
<p>{NEARBY}, and communities across Guilford, Forsyth, Alamance, Randolph and Davidson counties.</p>
{{{{CTA}}}}
"""), crumbs="Areas"))

    # ---------------- HOW IT WORKS ----------------
    out.append(page("how-it-works", f"How It Works | {C['SITE_NAME']}",
        f"{C['SITE_NAME']} is a free referral service that connects Triad homeowners with independent local crawl space and foundation companies.",
        article("How it works", "A free, plain-language resource for Triad homeowners", f"""
<p>{C['SITE_NAME']} exists to help homeowners understand crawl space and foundation problems and reach a local company quickly.</p>
<h2>What we are</h2>
<p>We're a <strong>referral service</strong>, not a contractor. We don't inspect, repair or sell crawl space products ourselves.</p>
<h2>What happens when you call</h2>
<ol class="steps">
<li>You call the number on this site.</li>
<li>Your call is routed to an independent crawl space or foundation company that serves your area.</li>
<li>That company talks with you directly, schedules any inspection and gives you its own estimate. Any work is between you and that company.</li>
</ol>
<h2>How we're paid</h2>
<p>Calling is free for homeowners. The companies we connect you with, or the call networks that work with them, may pay us when you call. That's how we keep this site and its guides free.</p>
<h2>Do your own homework</h2>
<p>We don't guarantee any company's work. Before hiring anyone, confirm their license and insurance, get written estimates (ideally more than one), read the warranty, and check reviews.</p>
<h2>Our guides</h2>
<p>Our guides are general information to help you ask good questions. They aren't a substitute for an inspection of your home by a qualified professional.</p>
{{{{CTA}}}}
"""), crumbs="How it works"))

    # ---------------- PRIVACY ----------------
    out.append(page("privacy", f"Privacy Policy | {C['SITE_NAME']}", f"Privacy policy for {C['SITE_NAME']}.",
        article("Privacy policy", "Last updated: [DATE]", f"""
<p>This page explains what information {C['SITE_NAME']} collects and how it's used.</p>
<h2>Phone calls</h2>
<p>Calls to the phone number on this site are handled by a call tracking and routing provider and forwarded to an independent local company. The provider may record basic call information, such as your phone number, the time and length of the call, and your general location, and calls may be recorded for quality purposes. That information is shared with the company your call is connected to so they can help you.</p>
<h2>Website visits</h2>
<p>Our hosting provider and any analytics tools we use may collect standard technical information such as your browser type, pages visited and approximate location. We don't sell this information.</p>
<h2>Contact</h2>
<p>Questions about this policy: [CONTACT EMAIL]</p>
<p><em>This is general template language. Review it, and update it to match the call network and analytics tools you actually use.</em></p>
"""), crumbs="Privacy"))

    # ---------------- 404 ----------------
    out.append(page("404", f"Page not found | {C['SITE_NAME']}", "Page not found.",
        article("Page not found", "", '<p>That page doesn\'t exist. Try the <a href="/">home page</a> or our <a href="/crawl-space-guides">guides</a>.</p>{{CTA}}')))

    return out
