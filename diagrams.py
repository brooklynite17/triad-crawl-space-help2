# Draws the site's SVG diagrams. Numbered badges match the legend under each figure.

WOOD, WOOD_D = "#d9b47c", "#9c7a45"
BLOCK, BLOCK_D = "#b3b8bc", "#7d858b"
SOIL, SOIL_D = "#c9895c", "#a96a40"
CRAWL = "#e4ddd0"
ROOM = "#f1ece2"
WATER = "#2f7fc1"
BRAND = "#2f5d50"
ACCENT = "#c8692b"
STEEL = "#8a949b"

DEFS = f"""<defs>
<marker id="aw" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{WATER}"/></marker>
<marker id="ab" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{BRAND}"/></marker>
<pattern id="clay" width="24" height="24" patternUnits="userSpaceOnUse"><rect width="24" height="24" fill="{SOIL}"/><circle cx="5" cy="7" r="1.6" fill="{SOIL_D}"/><circle cx="17" cy="15" r="1.3" fill="{SOIL_D}"/><circle cx="10" cy="20" r="1" fill="#b87a4e"/></pattern>
<pattern id="gravel" width="12" height="12" patternUnits="userSpaceOnUse"><rect width="12" height="12" fill="#cfcac2"/><circle cx="3" cy="3" r="2.2" fill="#9c968c"/><circle cx="9" cy="8" r="2" fill="#aaa398"/></pattern>
</defs>"""


def svg(inner, w=800, h=460, title=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{title}">'
            f'<title>{title}</title>{DEFS}<rect width="{w}" height="{h}" fill="#fbfaf7"/>{inner}</svg>')


def badge(x, y, n, color=ACCENT):
    return (f'<g><circle cx="{x}" cy="{y}" r="21" fill="{color}" stroke="#fff" stroke-width="3"/>'
            f'<text x="{x}" y="{y+8}" text-anchor="middle" font-family="Arial,Helvetica,sans-serif" '
            f'font-size="23" font-weight="700" fill="#fff">{n}</text></g>')


def leader(x1, y1, x2, y2):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{ACCENT}" stroke-width="2.5"/>'


def block_wall(x, y1, y2, w=30):
    s = f'<rect x="{x}" y="{y1}" width="{w}" height="{y2-y1}" fill="{BLOCK}" stroke="{BLOCK_D}" stroke-width="1.5"/>'
    for i, yy in enumerate(range(y1 + 20, y2, 20)):
        s += f'<line x1="{x}" y1="{yy}" x2="{x+w}" y2="{yy}" stroke="{BLOCK_D}" stroke-width="1"/>'
    return s


def house_base(vents=True, liner=False, sealed_vents=False, vapor=False, right_eave=False):
    s = ""
    # room above the floor
    s += f'<rect x="118" y="40" width="564" height="116" fill="{ROOM}"/>'
    s += f'<rect x="100" y="40" width="18" height="116" fill="#e0d9cb" stroke="#b9b0a0"/><rect x="682" y="40" width="18" height="116" fill="#e0d9cb" stroke="#b9b0a0"/>'
    s += '<rect x="118" y="146" width="564" height="10" fill="#d8cfbe"/>'
    # crawl space air
    s += f'<rect x="150" y="192" width="500" height="140" fill="{CRAWL}"/>'
    # soil (outside grade higher than crawl floor)
    s += '<path d="M0,290 L150,290 L150,330 L650,330 L650,290 L800,290 L800,460 L0,460 Z" fill="url(#clay)"/>'
    s += '<rect x="0" y="285" width="120" height="6" fill="#7f9c5c"/><rect x="680" y="285" width="120" height="6" fill="#7f9c5c"/>'
    # footings + walls
    s += f'<rect x="105" y="345" width="60" height="20" fill="#9aa1a6" stroke="{BLOCK_D}"/><rect x="635" y="345" width="60" height="20" fill="#9aa1a6" stroke="{BLOCK_D}"/>'
    s += block_wall(120, 200, 345) + block_wall(650, 200, 345)
    # pier + girder
    s += f'<rect x="372" y="330" width="56" height="15" fill="#9aa1a6" stroke="{BLOCK_D}"/>'
    s += block_wall(386, 222, 330, 28)
    s += f'<rect x="382" y="192" width="36" height="30" fill="{WOOD}" stroke="{WOOD_D}" stroke-width="1.5"/>'
    # sill plates, joist, subfloor
    s += f'<rect x="120" y="192" width="40" height="8" fill="{WOOD}" stroke="{WOOD_D}"/><rect x="640" y="192" width="40" height="8" fill="{WOOD}" stroke="{WOOD_D}"/>'
    s += f'<rect x="115" y="166" width="570" height="26" fill="{WOOD}" stroke="{WOOD_D}" stroke-width="1.5"/>'
    s += f'<rect x="100" y="156" width="600" height="10" fill="#c79c5f" stroke="{WOOD_D}"/>'
    # duct
    s += f'<rect x="470" y="196" width="140" height="26" rx="13" fill="#c9cfd4" stroke="{STEEL}" stroke-width="1.5"/>'
    s += f'<line x1="490" y1="192" x2="490" y2="198" stroke="{STEEL}" stroke-width="2"/><line x1="590" y1="192" x2="590" y2="198" stroke="{STEEL}" stroke-width="2"/>'
    # vents
    if vents:
        for vx in (120, 650):
            if sealed_vents:
                s += f'<rect x="{vx-2}" y="214" width="34" height="26" fill="{BRAND}" rx="3"/>'
            else:
                s += f'<rect x="{vx}" y="214" width="30" height="26" fill="#5b6268"/>'
                for k in range(4):
                    s += f'<line x1="{vx}" y1="{218+k*6}" x2="{vx+30}" y2="{218+k*6}" stroke="#c9cfd4" stroke-width="2"/>'
    if vapor:
        s += '<path d="M152,328 L648,328" stroke="#5d6b74" stroke-width="3"/>'
    if liner:
        s += ('<path d="M153,206 L153,327 L647,327 L647,206" fill="none" stroke="#dfe9f0" stroke-width="8" stroke-linejoin="round"/>'
              '<path d="M153,206 L153,327 L647,327 L647,206" fill="none" stroke="#7fa6bf" stroke-width="2" stroke-dasharray="0" stroke-linejoin="round" transform="translate(4,-4)"/>')
    return s


def anatomy():
    s = house_base(vapor=True)
    s += badge(400, 110, 1) + leader(400, 131, 400, 158)
    s += badge(250, 250, 2) + leader(250, 229, 250, 190)
    s += badge(200, 300, 3) + leader(185, 284, 150, 200)
    s += badge(470, 260, 4) + leader(450, 252, 418, 212)
    s += badge(330, 285, 5) + leader(351, 285, 386, 285)
    s += badge(85, 380, 6) + leader(104, 370, 122, 330)
    s += badge(705, 227, 7) + leader(684, 227, 680, 227)
    s += badge(560, 300, 8) + leader(560, 321, 560, 328)
    s += badge(640, 110, 9) + leader(620, 125, 580, 198)
    return svg(s, title="Cross-section of a crawl space showing subfloor, joists, sill plate, beam, pier, foundation wall, vent, vapor barrier and ductwork")


def moisture():
    s = house_base(right_eave=True)
    # 1 humid air through vents
    for dy in (-14, 0, 14):
        s += f'<path d="M15,{227+dy} C55,{212+dy} 85,{242+dy} 118,{227+dy}" fill="none" stroke="{WATER}" stroke-width="3.5" marker-end="url(#aw)"/>'
    s += f'<path d="M650,227 C620,212 600,242 575,232" fill="none" stroke="{WATER}" stroke-width="3" stroke-dasharray="6 5" marker-end="url(#aw)"/>'
    # 2 ground moisture rising
    for x in (205, 265, 455, 600):
        s += f'<path d="M{x},326 q-8,-12 0,-24 q8,-12 0,-24 q-8,-12 0,-22" fill="none" stroke="{WATER}" stroke-width="3" marker-end="url(#aw)"/>'
    # 3 gutter / downspout on right, water into soil toward crawl
    s += '<path d="M682,40 L760,22" stroke="#6b5f52" stroke-width="10"/>'
    s += f'<rect x="742" y="20" width="24" height="16" fill="#a7afb5" stroke="{STEEL}"/><rect x="747" y="36" width="12" height="236" fill="#a7afb5" stroke="{STEEL}"/>'
    s += f'<path d="M753,272 L753,280 L732,284" fill="none" stroke="#a7afb5" stroke-width="12"/>'
    s += f'<ellipse cx="718" cy="290" rx="26" ry="5" fill="{WATER}" opacity=".75"/>'
    s += f'<path d="M712,300 C700,330 690,335 662,330" fill="none" stroke="{WATER}" stroke-width="4" marker-end="url(#aw)"/>'
    s += f'<path d="M730,305 C725,355 700,375 668,365" fill="none" stroke="{WATER}" stroke-width="3" stroke-dasharray="6 5" marker-end="url(#aw)"/>'
    # 4 condensation drips under duct
    for x in (490, 515, 540, 565, 590):
        s += f'<path d="M{x},226 q-5,9 0,13 q5,-4 0,-13 z" fill="{WATER}"/>'
    # 5 damp wood / mold spots on joist + sill
    for (x, y, r) in ((170, 180, 7), (190, 176, 5), (210, 184, 6), (300, 179, 5), (630, 182, 6), (614, 177, 4)):
        s += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#4b5a3f" opacity=".75"/>'
    s += '<rect x="122" y="193" width="36" height="7" fill="#6e5636" opacity=".8"/>'
    s += badge(40, 190, 1) + badge(330, 285, 2) + badge(775, 330, 3) + badge(540, 265, 4) + badge(240, 120, 5) + leader(240, 141, 205, 172)
    return svg(s, title="How moisture gets into a crawl space: humid air through vents, moisture rising from clay soil, rainwater from gutters, condensation on ducts, leading to damp wood and mold")


def encapsulation():
    s = house_base(sealed_vents=True, liner=True)
    # dehumidifier
    s += '<rect x="250" y="276" width="86" height="48" rx="5" fill="#eef2f5" stroke="#6f7c85" stroke-width="2"/>'
    s += '<circle cx="280" cy="300" r="14" fill="none" stroke="#6f7c85" stroke-width="2"/><path d="M280,288 L280,312 M268,300 L292,300" stroke="#6f7c85" stroke-width="2"/>'
    s += '<rect x="302" y="288" width="26" height="6" fill="#6f7c85"/><rect x="302" y="300" width="26" height="6" fill="#6f7c85"/>'
    s += f'<path d="M336,300 C380,290 420,280 450,262" fill="none" stroke="{BRAND}" stroke-width="3" stroke-dasharray="7 5" marker-end="url(#ab)"/>'
    # dry air check
    s += f'<circle cx="540" cy="275" r="20" fill="{BRAND}"/><path d="M530,276 L537,283 L551,267" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
    s += badge(480, 290, 1, BRAND) + leader(480, 311, 480, 324)
    s += badge(195, 260, 2, BRAND) + leader(174, 260, 160, 260)
    s += badge(60, 227, 3, BRAND) + leader(81, 227, 118, 227)
    s += badge(293, 245, 4, BRAND) + leader(293, 266, 293, 276)
    s += badge(600, 275, 5, BRAND)
    return svg(s, title="Encapsulated crawl space with a sealed liner on the floor and walls, closed vents, and a dehumidifier keeping the air dry")


def sagging():
    s = ""
    for px, title in ((20, "Before"), (420, "After")):
        s += f'<rect x="{px}" y="20" width="360" height="420" rx="14" fill="#fff" stroke="#e3ded5"/>'
        s += f'<text x="{px+180}" y="62" text-anchor="middle" font-family="Arial,Helvetica,sans-serif" font-size="28" font-weight="700" fill="#1d2a33">{title}</text>'
        # soil + piers
        s += f'<rect x="{px+1}" y="360" width="358" height="79" fill="url(#clay)"/>'
        s += block_wall(px + 30, 220, 360, 30) + block_wall(px + 300, 220, 360, 30)
        s += f'<line x1="{px+60}" y1="236" x2="{px+300}" y2="236" stroke="#7d858b" stroke-width="1.5" stroke-dasharray="6 6"/>'
    # BEFORE: sagging joist + floor
    s += f'<path d="M40,172 Q200,214 340,172 L340,198 Q200,240 40,198 Z" fill="{WOOD}" stroke="{WOOD_D}" stroke-width="1.5"/>'
    s += f'<path d="M35,162 Q200,204 345,162 L345,172 Q200,214 35,172 Z" fill="#c79c5f" stroke="{WOOD_D}"/>'
    s += '<path d="M56,196 L100,200 L96,214 L52,206 Z" fill="#5e4a30" opacity=".85"/>'
    s += f'<line x1="40" y1="160" x2="340" y2="160" stroke="{ACCENT}" stroke-width="2" stroke-dasharray="8 6"/>'
    s += badge(200, 120, 1) + leader(200, 141, 200, 184) + badge(78, 255, 2) + leader(78, 234, 78, 210)
    # AFTER: straight joist, sister, steel post
    s += f'<rect x="440" y="172" width="300" height="26" fill="{WOOD}" stroke="{WOOD_D}" stroke-width="1.5"/>'
    s += f'<rect x="435" y="162" width="310" height="10" fill="#c79c5f" stroke="{WOOD_D}"/>'
    s += '<rect x="480" y="198" width="220" height="16" fill="#e9cf9f" stroke="#a88650" stroke-width="1.5"/>'
    for x in (500, 560, 620, 680):
        s += f'<circle cx="{x}" cy="206" r="2.5" fill="#6b5a3e"/>'
    # steel post on pad
    s += f'<rect x="582" y="214" width="16" height="118" fill="{STEEL}" stroke="#5f686e"/>'
    s += f'<rect x="570" y="214" width="40" height="8" fill="#6f787e"/><rect x="570" y="326" width="40" height="8" fill="#6f787e"/>'
    s += '<path d="M584,240 L596,246 M584,250 L596,256 M584,260 L596,266" stroke="#5f686e" stroke-width="2"/>'
    s += '<rect x="555" y="334" width="70" height="24" fill="#a2a8ac" stroke="#7d858b"/>'
    s += '<line x1="440" y1="160" x2="740" y2="160" stroke="#2f5d50" stroke-width="2" stroke-dasharray="8 6"/>'
    s += badge(660, 280, 3, BRAND) + leader(639, 280, 598, 280)
    s += badge(500, 330, 4, BRAND) + leader(521, 336, 555, 344)
    s += badge(520, 120, 5, BRAND) + leader(520, 141, 520, 198)
    return svg(s, title="Before and after: a sagging, rotted floor joist compared with a joist straightened with a steel support post on a concrete pad and a sistered joist")


def drainage():
    s = house_base()
    # sump pit cut into soil
    s += '<path d="M520,330 L520,410 L590,410 L590,330 Z" fill="#9aa1a6" stroke="#6f787e" stroke-width="2"/>'
    s += f'<rect x="526" y="372" width="58" height="34" fill="{WATER}" opacity=".55"/>'
    s += '<rect x="538" y="352" width="34" height="42" rx="5" fill="#3d4a52"/>'
    # perimeter gravel trench + pipe along floor (left wall to pit)
    s += '<rect x="152" y="318" width="40" height="24" fill="url(#gravel)" stroke="#8d877d"/>'
    s += '<circle cx="172" cy="330" r="8" fill="#e9edf0" stroke="#5f686e" stroke-width="2"/>'
    s += '<path d="M192,330 L520,345" stroke="#5f686e" stroke-width="5" stroke-dasharray="10 4"/>'
    s += '<rect x="608" y="318" width="40" height="24" fill="url(#gravel)" stroke="#8d877d"/>'
    s += '<circle cx="628" cy="330" r="8" fill="#e9edf0" stroke="#5f686e" stroke-width="2"/>'
    s += '<path d="M608,331 L590,338" stroke="#5f686e" stroke-width="5" stroke-dasharray="10 4"/>'
    # water seeping in from outside
    for dy in (0, 22):
        s += f'<path d="M40,{315+dy} C80,{305+dy} 110,{335+dy} 150,{326+dy/3}" fill="none" stroke="{WATER}" stroke-width="3.5" marker-end="url(#aw)"/>'
    s += f'<path d="M260,341 L420,346" stroke="{WATER}" stroke-width="3" marker-end="url(#aw)"/>'
    # discharge line up and out the wall, away from house
    s += '<path d="M555,352 L555,250 L720,250 L720,280" fill="none" stroke="#e9edf0" stroke-width="9" stroke-linejoin="round"/>'
    s += '<path d="M555,352 L555,250 L720,250 L720,280" fill="none" stroke="#5f686e" stroke-width="2" stroke-linejoin="round"/>'
    s += f'<path d="M725,288 C745,292 765,292 790,288" fill="none" stroke="{WATER}" stroke-width="4" marker-end="url(#aw)"/>'
    s += badge(60, 375, 1) + badge(220, 290, 2) + leader(207, 306, 185, 322) + badge(475, 395, 3) + leader(496, 390, 520, 380) + badge(760, 215, 4) + leader(740, 224, 720, 248)
    return svg(s, title="Crawl space drainage: water seeping in is collected by a perforated drain pipe in gravel, flows to a sump pit, and is pumped out through a discharge line away from the house")


DIAGRAMS = {
    "crawl-space-anatomy": (anatomy, "Parts of a crawl space", [
        "Subfloor", "Floor joists", "Sill plate", "Girder beam", "Pier (support column)",
        "Foundation wall", "Foundation vent", "Vapor barrier", "Ductwork"]),
    "crawl-space-moisture": (moisture, "How moisture gets into a crawl space", [
        "Humid outdoor air comes in through the vents", "Moisture rises from the bare clay soil",
        "Rainwater from short downspouts soaks toward the foundation", "Humid air condenses and drips from cool ducts and pipes",
        "Damp wood leads to mold and rot"]),
    "crawl-space-encapsulation": (encapsulation, "What an encapsulated crawl space looks like", [
        "Heavy liner sealed over the floor", "Liner runs up the walls with sealed seams",
        "Vents closed so humid outdoor air stays out", "Dehumidifier controls humidity", "Dry, stable air under the house"]),
    "sagging-floor-repair": (sagging, "Fixing a sagging floor", [
        "Floor sags between supports (dashed line shows level)", "Rotted wood at the end of the joist",
        "Adjustable steel support post shortens the span", "Concrete pad spreads the load on the soil",
        "Sistered joist adds strength alongside the old one"]),
    "crawl-space-drainage": (drainage, "How crawl space drainage works", [
        "Groundwater seeps in at the base of the wall", "Perforated drain pipe in gravel collects it",
        "Water flows to a sump pit where a pump sits", "Discharge line sends it out and away from the house"]),
}


def write_all(outdir):
    import os
    os.makedirs(outdir, exist_ok=True)
    for name, (fn, _, _) in DIAGRAMS.items():
        open(os.path.join(outdir, name + ".svg"), "w").write(fn())


def figure(name):
    fn, title, legend = DIAGRAMS[name]
    alt = fn().split("<title>")[1].split("</title>")[0]
    items = "".join(f"<li>{x}</li>" for x in legend)
    return (f'<figure class="dia"><img src="/img/{name}.svg" alt="{alt}" width="800" height="460" loading="lazy">'
            f'<figcaption><strong>{title}</strong><ol>{items}</ol></figcaption></figure>')


PHOTOS = {
    "moldy-joists": (1200, 899, "Dark mold staining on wooden floor joists above a damp, sagging vapor barrier in a crawl space",
        "Illustration: mold staining on joists above a damp vapor barrier, a common sign of long-term crawl space moisture."),
    "torn-vapor-barrier": (1200, 675, "Torn, dirty vapor barrier and insulation falling from the floor joists in a crawl space",
        "Illustration: a torn vapor barrier and fallen insulation, both frequent items on home inspection reports."),
    "standing-water": (1200, 900, "Standing water flooding a crawl space around concrete block piers and plumbing",
        "Illustration: standing water in a crawl space. Water like this needs a drainage fix, not just a new liner."),
    "steel-support-posts": (1200, 675, "Adjustable steel support posts on concrete pads holding up a beam in a crawl space",
        "Illustration: adjustable steel support posts on concrete pads, a common fix for sagging floors."),
    "encapsulated-crawl-space": (1200, 900, "Encapsulated crawl space with white liner on the floor, walls and piers, plus a dehumidifier",
        "Illustration: an encapsulated crawl space with a sealed liner covering the floor, walls and piers, plus a dehumidifier."),
}


def photo(name):
    w, h, alt, cap = PHOTOS[name]
    return (f'<figure class="dia photo"><img src="/img/{name}.jpg" alt="{alt}" width="{w}" height="{h}" loading="lazy">'
            f'<figcaption>{cap}</figcaption></figure>')
