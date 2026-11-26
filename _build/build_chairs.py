#!/usr/bin/env python3
"""Generates the new-chair product pages and the Task and Executive category pages."""
import json, html
from build import make_nav, FOOT, QUOTE, FAVICON

CATS = {
    'task': dict(file='task-chairs.html', name='Task chairs', h1='Task chairs.', sub='New office chairs from $%d.', title='New Task Chairs NYC | Office Chairs from $%d | Startup Furniture NYC',
                 desc='New task chairs for NYC startups and growing teams, from $%d per chair. Mesh and fabric office chairs, delivered by our team.', one='task chair'),
    'exec': dict(file='executive-chairs.html', name='Executive chairs', h1='Executive chairs.', sub='New high-back chairs from $%d.', title='New Executive Chairs NYC | High-Back Office Chairs from $%d | Startup Furniture NYC',
                 desc='New executive and high-back office chairs for NYC offices, from $%d per chair. Delivered by our team.', one='executive chair'),
}

# stats: (number, unit, label, small)
CHAIRS = [
    dict(key='next', cat='task', file='next-mesh-back-chair.html', name='NEXT Mesh Back Chair', price=195, color='Black',
         img=[('next-1', 'NEXT Mesh Back Chair in black, three-quarter front view'), ('next-2', 'Front view of the NEXT Mesh Back Chair with adjustable arms'), ('next-3', 'Back view of the NEXT Mesh Back Chair showing the mesh back and frame')],
         sub='New. Breathable mesh. $195 per chair.', lede='Mesh back, adjustable lumbar and arms with pads.', line='Mesh back. Adjustable lumbar and arms.',
         what='It is a new mid-back task chair with a breathable mesh back, adjustable lumbar support and arms with pads.',
         adjust='You can adjust the lumbar support height, the arm height, the seat depth with the seat slider, and lock the tilt in 3 positions.',
         heading='Simple, cool and adjustable.', big='A new task chair that fits a whole team on a budget.',
         stats=[(275, 'lb', 'Weight capacity', 'Up to 275 lb'), (3, '', 'Tilt lock positions', 'Synchro control'), (38, 'in', 'Lowest overall height', 'Highest is 41.75 in'), (33, 'lb', 'Chair weight', 'Easy to move')],
         cards=[('Stays cool', 'The mesh back lets air through all day.'), ('Fits your back', 'The lumbar support moves up and down for the lower and mid spine.'), ('Set it your way', 'Adjust the arms, slide the seat and lock the tilt in 3 positions.')],
         specs=[('Style', 'Mid-back task chair'), ('Colour', 'Black'), ('Back', 'Breathable mesh'), ('Lumbar', 'Height-adjustable'), ('Arms', 'Height-adjustable, with pads'), ('Control', 'Synchro with seat slider, 3-position lock'), ('Base', 'Nylon'), ('Overall size', '26 in wide, 24 in deep, 38 to 41.75 in high'), ('Chair weight', '33 lb'), ('Weight capacity', '275 lb')],
         ld='New mid-back task chair with a breathable mesh back, adjustable lumbar support, height-adjustable arms with pads, seat slider and 3-position tilt lock. 275 lb capacity.'),
    dict(key='ax', cat='task', file='ax-mid-back-chair.html', name='AX Mid Back Chair', price=275, color='Gray',
         img=[('ax-1', 'AX Mid Back Chair with gray mesh back and charcoal seat, three-quarter view'), ('ax-2', 'Side view of the AX Mid Back Chair'), ('ax-3', 'Front view of the AX Mid Back Chair')],
         sub='New. Gray mesh. $275 per chair.', lede='Gray mesh back and a charcoal fabric seat.', line='Gray mesh back. Charcoal fabric seat.',
         what='It is a new mid-back task chair with a gray mesh back, a charcoal fabric seat and a charcoal frame. It is designed for natural movement.',
         adjust=None, heading='Made to move.', big='A task chair that supports natural movement through the day.',
         stats=[(275, 'lb', 'Weight capacity', 'Up to 275 lb'), (39.9, 'in', 'Lowest overall height', 'Highest is 43.8 in'), (28.5, 'in', 'Overall width', 'Seat to seat across arms'), (34.1, 'lb', 'Chair weight', 'Easy to move')],
         cards=[('Stays cool', 'The mesh back lets air through all day.'), ('Made to move', 'An active seating design that encourages natural movement and flexibility.'), ('Neat look', 'Gray mesh with a charcoal seat and frame fits most offices.')],
         specs=[('Style', 'Mid-back task chair'), ('Colour', 'Gray mesh, charcoal seat and frame'), ('Back', 'Mesh'), ('Seat', 'Fabric'), ('Overall size', '28.5 in wide, 27.6 in deep, 39.9 to 43.8 in high'), ('Chair weight', '34.1 lb'), ('Weight capacity', '275 lb')],
         ld='New mid-back task chair with a gray mesh back, charcoal fabric seat and charcoal frame. 275 lb capacity.'),
    dict(key='sense', cat='task', file='sense-mid-back-chair.html', name='Sense Mid Back Chair', price=355, color='Black',
         img=[('sense-1', 'Sense Mid Back Chair in black, three-quarter view'), ('sense-2', 'Side view of the Sense Mid Back Chair'), ('sense-3', 'Back view of the Sense Mid Back Chair')],
         sub='New. Dual lumbar support. $355 per chair.', lede='Breathable mesh, dual lumbar support and a seat slider.', line='Dual lumbar support. Seat slider.',
         what='It is a new mid-back task chair made with 100% recycled plastic. It has a breathable mesh back, dual lumbar support and a synchro mechanism that moves the seat and back as you lean.',
         adjust='You can slide the seat to adjust its depth and adjust the dual lumbar support. The synchro mechanism tilts the seat and back together, with 3 degrees of forward tilt.',
         heading='Support that follows you.', big='A task chair with flexible lumbar support and a synchro mechanism.',
         stats=[(275, 'lb', 'Weight capacity', 'Up to 275 lb'), (45, 'in', 'Overall height', 'Floor to top of back'), (33, 'lb', 'Chair weight', 'Easy to move'), (3, '°', 'Forward tilt', 'With the synchro mechanism')],
         cards=[('Dual lumbar support', 'A flexible, two-sided lumbar support that you can adjust.'), ('Moves with you', 'The synchro mechanism tilts the seat and back together as you move.'), ('Made greener', 'Made with 100% recycled plastic.')],
         specs=[('Style', 'Mid-back task chair'), ('Colour', 'Black'), ('Back', 'Breathable mesh'), ('Seat', 'High-density foam, with a depth-adjustable slide'), ('Lumbar', 'Dual, adjustable'), ('Control', 'Synchro, with 3 degrees of forward tilt'), ('Made from', '100% recycled plastic'), ('Overall size', '25.25 in wide, 25.75 in deep, 45 in high'), ('Chair weight', '33 lb'), ('Weight capacity', '275 lb')],
         ld='New black mid-back task chair made with 100% recycled plastic, breathable mesh back, dual lumbar support, seat slider and synchro mechanism. 275 lb capacity.'),
    dict(key='verde', cat='task', file='verde-high-back-chair.html', name='Verde High Back Chair', price=265, color='Blue',
         img=[('verde-1', 'Verde High Back Chair in blue with mesh back and flip-up arms')],
         sub='New. High back mesh. $265 per chair.', lede='Blue mesh high back with flip-up arms.', line='High back mesh. Flip-up arms.',
         what='It is a new high-back mesh chair in blue, with a fabric seat and flip-up arms.',
         adjust=None, heading='A modern high back.', big='Full back support in a fresh blue, with arms that flip up.',
         stats=[(275, 'lb', 'Weight capacity', 'Up to 275 lb'), (42.7, 'in', 'Lowest overall height', 'Highest is 46.5 in'), (25.2, 'in', 'Overall width', 'Narrow enough for tight rows'), (39.7, 'lb', 'Chair weight', 'Easy to move')],
         cards=[('Stays cool', 'The mesh high back lets air through all day.'), ('Arms that flip up', 'Flip the arms up when you need to pull in close.'), ('A pop of colour', 'Blue mesh and frame add colour to a plain office.')],
         specs=[('Style', 'High back mesh swivel tilter'), ('Colour', 'Blue'), ('Back', 'Mesh'), ('Seat', 'Fabric'), ('Arms', 'Flip and swivel'), ('Overall size', '25.2 in wide, 26.8 in deep, 42.7 to 46.5 in high'), ('Chair weight', '39.7 lb'), ('Weight capacity', '275 lb')],
         ld='New blue high-back mesh chair with a fabric seat and flip-up arms. 275 lb capacity.'),
    dict(key='em600', cat='exec', file='em600-high-back-chair.html', name='EM600 High Back Chair', price=325, color='Black',
         img=[('em600-1', 'EM600 High Back Chair in black with headrest and flip-up arms, three-quarter view'), ('em600-2', 'Side view of the EM600 High Back Chair'), ('em600-3', 'Back view of the EM600 High Back Chair')],
         sub='New. Headrest and flip-up arms. $325 per chair.', lede='Black mesh high back with a headrest and a chrome base.', line='High back mesh. Headrest and flip-up arms.',
         what='It is a new high-back mesh chair in black, with a headrest, padded flip-up arms and a chrome base.',
         adjust=None, heading=None, big=None, stats=None,
         cards=[('Head and back support', 'A high mesh back and a headrest support you through long days.'), ('Arms that flip up', 'Flip the padded arms up when you need to pull in close.'), ('Clean look', 'Black mesh with a chrome base.')],
         specs=[('Style', 'High back mesh chair'), ('Colour', 'Black, with a chrome base'), ('Back', 'Mesh, with a headrest'), ('Arms', 'Padded, flip-up'), ('Base', 'Chrome'), ('Full size and weight capacity', 'Ask us. We send the spec sheet with your quote.')],
         ld='New black high-back mesh chair with a headrest, padded flip-up arms and a chrome base.'),
    dict(key='apex', cat='exec', file='apex-high-back-chair.html', name='Apex High Back Chair', price=375, color='Black',
         img=[('apex-1', 'Apex High Back Chair in black vinyl with headrest, three-quarter view'), ('apex-2', 'Side view of the Apex High Back Chair'), ('apex-3', 'Back view of the Apex High Back Chair')],
         sub='New. Black vinyl, headrest. $375 per chair.', lede='Black antimicrobial vinyl with a headrest.', line='Black vinyl. Headrest and seat slider.',
         what='It is a new high-back executive chair in black antimicrobial vinyl, with a headrest and a molded foam back and seat.',
         adjust='You can slide the seat to adjust its depth, and the chair has a 3-position mechanism.',
         heading='A clean executive look.', big='A high-back chair in black vinyl that is easy to wipe clean.',
         stats=[(275, 'lb', 'Weight capacity', 'Up to 275 lb'), (3, '', 'Position mechanism', 'With a seat slider'), (49, 'lb', 'Chair weight', 'Solid and stable')],
         cards=[('Easy to clean', 'Antimicrobial vinyl wipes clean.'), ('Headrest', 'A headrest with a silver finish on the back.'), ('Molded foam', 'A molded foam back and seat for comfort.')],
         specs=[('Style', 'High-back executive chair'), ('Colour', 'Black'), ('Upholstery', 'Antimicrobial vinyl'), ('Back and seat', 'Molded foam'), ('Headrest', 'Yes, with a silver finish on the back'), ('Control', '3-position mechanism, with a seat slider'), ('Chair weight', '49 lb'), ('Weight capacity', '275 lb')],
         ld='New high-back executive chair in black antimicrobial vinyl with a headrest, molded foam back and seat, 3-position mechanism and seat slider. 275 lb capacity.'),
    dict(key='wren', cat='exec', file='wren-executive-chair.html', name='Wren Executive Chair', price=285, color='Brown and chrome',
         img=[('wren-1', 'Wren Executive Chair in brown with chrome arms and base, three-quarter view'), ('wren-2', 'Side view of the Wren Executive Chair'), ('wren-3', 'Front view of the Wren Executive Chair')],
         sub='New. Brown with chrome. $285 per chair.', lede='Brown upholstery with chrome arms and base.', line='High back. Brown with chrome.',
         what='It is a new high-back executive chair in brown polyurethane, with chrome arms and a chrome base.',
         adjust='You can adjust the seat height, the seat tilt and the back angle.',
         heading='Executive style, on a budget.', big='A high-back chair with a polished look for meeting and manager rooms.',
         stats=[(275, 'lb', 'Weight capacity', 'Up to 275 lb'), (40.9, 'in', 'Lowest overall height', 'Highest is 44.9 in'), (26.8, 'in', 'Overall width', 'Chrome arm to arm'), (45.9, 'lb', 'Chair weight', 'Solid and stable')],
         cards=[('Polished look', 'Brown upholstery with chrome arms and base.'), ('Set it your way', 'Adjust the seat height, the seat tilt and the back angle.'), ('Easy to wipe', 'The polyurethane surface wipes clean.')],
         specs=[('Style', 'High-back executive chair'), ('Colour', 'Brown and chrome'), ('Upholstery', 'Polyurethane'), ('Adjusts', 'Seat height, seat tilt and back angle'), ('Overall size', '26.8 in wide, 29.5 in deep, 40.9 to 44.9 in high'), ('Chair weight', '45.9 lb'), ('Weight capacity', '275 lb')],
         ld='New high-back executive chair in brown polyurethane with chrome arms and base. Adjustable seat height, seat tilt and back angle. 275 lb capacity.'),
]
BYKEY = {c['key']: c for c in CHAIRS}


def of(cat):
    return [c for c in CHAIRS if c['cat'] == cat]


def card(c):
    return (f'<a class="pcard" href="{c["file"]}"><span class="pimg"><img src="img/{c["img"][0][0]}.jpg" alt="{html.escape(c["img"][0][1])}" width="1600" height="1280" loading="lazy"></span>'
            f'<span class="pbody"><b>{html.escape(c["name"])}</b><span class="pline">{html.escape(c["line"])}</span><span class="pprice">{c.get("ptxt") or "$" + str(c["price"])}</span></span></a>')


def head(title, desc, extra=''):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="icon" type="image/png" href="{FAVICON}">
<link rel="apple-touch-icon" href="img/apple-touch-icon.png">
<meta property="og:image" content="https://startupfurniturenyc.com/img/og.png">
<meta name="theme-color" content="#F5B800">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<script>document.documentElement.className+=" js"</script>
<link rel="stylesheet" href="css/site.css">
<link rel="stylesheet" href="css/product.css">
{extra}</head>
'''


def faq_list(c):
    cat = CATS[c['cat']]
    f = [(f'What is the {c["name"]}?', c['what']), ('Is it new?', f'Yes. This chair is new, in {c["color"].lower()}.'), ('How much does it cost?', f'${c["price"]} per chair. Delivery is quoted separately.')]
    if c['adjust']:
        f.append(('What can I adjust?', c['adjust']))
    if c['key'] != 'em600':
        f.append(('How much weight does it hold?', 'Up to 275 lb.'))
    else:
        f.append(('What are the exact size and weight limit?', 'Ask us and we send the spec sheet with your quote.'))
    f += [('Can I add chairs to my desk or bench quote?', 'Yes. Add the chairs to your quote with the desks or benches. One request covers everything.'),
          ('Do you deliver?', 'Yes. Our team delivers across New York City and the tristate area. Delivery is quoted separately.'),
          (f'Can I see other {cat["name"].lower()}?', f'Yes. See all {cat["name"].lower()} on the {cat["name"].lower()} page, or ask us about pre-owned and rental chairs.')]
    return f


def product_page(c):
    cat = CATS[c['cat']]
    imgs = c['img']
    sl = ''.join(f'<img src="img/{f}.jpg" alt="{html.escape(a)}" width="1600" height="1280"{" fetchpriority=\"high\"" if i == 0 else ""}>' for i, (f, a) in enumerate(imgs))
    th = ''.join(f'<button type="button" aria-label="Photo {i+1}"><img src="img/{f}.jpg" alt=""></button>' for i, (f, a) in enumerate(imgs))
    gal = f'<div class="gal"><div class="gal-main">{sl}</div><div class="thumbs{" one" if len(imgs) == 1 else ""}" role="group" aria-label="Photos">{th}</div></div>'
    panel = f'''<div class="panel" id="panel">
  <div><p class="brand">New. {c["color"]}</p><h2>{html.escape(c["name"])}</h2><p class="lede">{html.escape(c["lede"])}</p></div>
  <p class="price" id="price">${c["price"]}<small>per chair. Delivery quoted separately.</small></p>
  <div class="buyrow">
    <div class="qtyrow"><div><p class="mini">Chairs</p><div class="qty"><button type="button" id="qMinus" aria-label="Fewer chairs">&minus;</button><output id="qOut" aria-live="polite">4</output><button type="button" id="qPlus" aria-label="More chairs">+</button></div></div><p class="total" id="total"></p></div>
    <div class="cta"><button type="button" class="btn btn-signal" id="addBtn" aria-pressed="false">Add to quote</button><a class="btn btn-line" id="reqBtn" href="#quote">Request quote</a></div>
  </div>
  <ul class="facts-list"><li>New, in {c["color"].lower()}</li><li>Delivered by our team</li><li>Add them to a desk or bench quote</li></ul>
  <div id="panelEnd"></div>
</div>'''
    stats = ''
    if c['stats']:
        st = ''.join(f'<div class="stat"><b><span data-count="{n}">{n}</span>{"<i>" + u + "</i>" if u else ""}</b><span>{l}</span><small>{s}</small></div>' for n, u, l, s in c['stats'])
        stats = f'''<section class="statband"><div class="wrap">
  <h2 class="big-head wide">{html.escape(c["heading"])}</h2>
  <p class="big-sub">{html.escape(c["big"])}</p>
  <div class="stats{" three" if len(c["stats"]) == 3 else ""}">{st}</div>
</div></section>'''
    cards = ''.join(f'<div><h3>{t}</h3><p>{p}</p></div>' for t, p in c['cards'])
    why = f'<section class="pad"><div class="wrap"><h2 class="big-head wide">Why teams pick it.</h2><div class="cards3">{cards}</div></div></section>'
    others = [o for o in of(c['cat']) if o is not c]
    others += [o for o in CHAIRS if o['cat'] != c['cat'] and o not in others]
    others = others[:3]
    more = f'''<section class="cmp-sec grey-band" id="more"><div class="wrap">
  <h2 class="big-head wide">More chairs.</h2>
  <p class="big-sub">Other new chairs from the same range.</p>
  <div class="pgrid">{''.join(card(o) for o in others)}</div>
  <p class="seeall"><a href="{cat["file"]}">See all {cat["name"].lower()}</a></p>
</div></section>'''
    rows = [('Name', c['name']), ('Condition', 'New')] + c['specs']
    specs = '<section class="specs-sec pad"><div class="wrap"><h2 class="big-head wide">The details.</h2><dl class="spec-list">' + ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in rows) + '</dl></div></section>'
    fq = faq_list(c)
    faq = '<section class="faq-sec"><div class="wrap"><h2 class="big-head wide">Questions we get.</h2><div class="faq">' + ''.join(f'<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q, a in fq) + '</div></div></section>'
    ld = [{'@context': 'https://schema.org', '@type': 'Product', 'name': c['name'], 'color': c['color'], 'description': c['ld'],
           'offers': {'@type': 'Offer', 'priceCurrency': 'USD', 'price': str(c['price']), 'itemCondition': 'https://schema.org/NewCondition', 'availability': 'https://schema.org/InStock', 'seller': {'@type': 'Organization', 'name': 'Startup Furniture NYC'}}},
          {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in fq]}]
    extra = ''.join(f'<script type="application/ld+json">{json.dumps(o)}</script>\n' for o in ld)
    title = f'{c["name"]} NYC | New {cat["one"].capitalize()} ${c["price"]} | Startup Furniture NYC'
    desc = f'New {c["name"]} for NYC startups and growing teams. {c["lede"].rstrip(".")}. ${c["price"]} per chair. Delivered by our team.'
    pbar = f'<div class="pbar" id="pbar"><div class="wrap"><div><b>{html.escape(c["name"])}</b><span>${c["price"]} per chair</span></div><a class="btn btn-signal" href="#quote">Request quote</a></div></div>'
    body = f'''<body data-mode="chair-new" data-price="{c["price"]}" data-name="{html.escape(c["name"])}" data-color="{html.escape(c["color"])}">
{make_nav(cat["file"])}
{pbar}
<main id="top">
  <section class="pg-head">
    <div class="wrap">
      <h1>{html.escape(c["name"])}.</h1>
      <p class="sub">{html.escape(c["sub"])}</p>
    </div>
  </section>
  <section class="pdp"><div class="wrap">{gal}{panel}</div></section>
  {stats}
  {why}
  {more}
  {specs}
  {faq}
  {QUOTE.replace('__PAGE__', c["name"])}
</main>
{FOOT}
<script src="js/nav.js"></script>
<script src="js/product.js"></script>
</body>'''
    return head(title, desc, extra) + body + '\n</html>\n'


def category_page(key):
    cat = CATS[key]
    items = of(key)
    lo = min(c['price'] for c in items)
    other = CATS['exec' if key == 'task' else 'task']
    pbar = ''
    body = f'''<body data-mode="catalog">
{make_nav(cat["file"])}
<main id="top">
  <section class="pg-head">
    <div class="wrap">
      <h1>{cat["h1"]}</h1>
      <p class="sub">{cat["sub"] % lo}</p>
    </div>
  </section>
  <section class="cat-sec"><div class="wrap">
    <div class="pgrid">{''.join(card(c) for c in items)}</div>
  </div></section>
  <section class="pad"><div class="wrap">
    <h2 class="big-head wide">Need something else?</h2>
    <p class="big-sub">See the {other["name"].lower()}, or choose a pre-owned chair to buy or rent.</p>
    <p class="seeall"><a href="{other["file"]}">See {other["name"].lower()}</a> &nbsp; <a href="preowned-chairs.html">Pre-owned and rental chairs</a></p>
  </div></section>
  {QUOTE.replace('__PAGE__', cat["name"])}
</main>
{FOOT}
<script src="js/nav.js"></script>
<script src="js/product.js"></script>
</body>'''
    return head(cat['title'] % lo, cat['desc'] % lo) + body + '\n</html>\n'


MIRRA = [
    dict(file='used-office-chairs.html', name='Herman Miller Mirra 2', line='Herman Miller. Flexible back, adjustable arms.', ptxt='Buy $450. Rent from $28/mo', price=450, img=[('chair-1', 'Herman Miller Mirra 2 office chair in graphite')]),
]

WEAR = 'Pre-owned. Expect light wear. Ask us for more photos any time.'
PRE = [
    dict(key='cabre', file='hbf-cabre-chair.html', name='HBF Cabre Chair', brand='HBF', model='Cabre', buy=190, rent=25, color='Brown leather',
         img=[('cabre-1', 'HBF Cabre high-back chair in brown leather with aluminum arms and base'), ('cabre-2', 'Three-quarter view of the HBF Cabre chair'), ('cabre-3', 'Front view of the HBF Cabre chair')],
         sub='Pre-owned. Brown leather high back.', lede='Brown leather high back with aluminum arms and base.', line='Brown leather high back. Aluminum arms and base.',
         what='It is a pre-owned high-back chair in brown leather, with aluminum arms and a polished aluminum five-star base.',
         cond='Pre-owned. The leather shows normal wear and creasing. Ask us for more photos any time.',
         cards=[('Leather throughout', 'Brown leather on the back and the seat.'), ('Full back support', 'A tall back supports you through long meetings.'), ('Metal arms and base', 'Aluminum arms with leather caps, and a polished aluminum base.')],
         specs=[('Brand', 'HBF'), ('Model', 'Cabre'), ('Style', 'High-back executive chair'), ('Colour', 'Brown leather, with aluminum arms and base'), ('Upholstery', 'Leather'), ('Arms', 'Aluminum, with leather arm caps'), ('Controls', 'Seat height and tilt'), ('Base', 'Polished aluminum five-star base with casters')],
         ld='Pre-owned HBF Cabre high-back chair in brown leather with aluminum arms and a polished aluminum base.'),
    dict(key='insight', file='stylex-insight-chair.html', name='Stylex Insight Chair', brand='Stylex', model='Insight', buy=150, rent=25, color='Black leather',
         img=[('insight-1', 'Stylex Insight mid-back chair in black leather with black loop arms'), ('insight-2', 'Three-quarter view of the Stylex Insight chair'), ('insight-3', 'Front view of the Stylex Insight chair')],
         sub='Pre-owned. Black leather mid back.', lede='Black leather mid back with a flexible back and loop arms.', line='Black leather mid back. Loop arms.',
         what='It is a pre-owned mid-back chair in black leather from the Stylex Insight line. The back has a flexible elastomer layer under the leather, so it gives a little as you lean.',
         cond=WEAR,
         cards=[('A back that flexes', 'A tensioned elastomer layer under the leather moves with you.'), ('Black leather', 'Leather on the back and the seat, with a stitched seam across the lumbar.'), ('Clean look', 'Black loop arms and a black five-star base fit any office.')],
         specs=[('Brand', 'Stylex'), ('Model', 'Insight'), ('Style', 'Mid-back task chair'), ('Colour', 'Black leather'), ('Upholstery', 'Leather'), ('Back', 'Sculpted, with a flexible elastomer layer'), ('Arms', 'Black loop arms'), ('Controls', 'Seat height and tilt'), ('Base', 'Black five-star base with casters')],
         ld='Pre-owned Stylex Insight mid-back chair in black leather with a flexible back and black loop arms.'),
    dict(key='loover', file='global-loover-chair.html', name='Global Loover Chair', brand='Global', model='Loover', buy=195, rent=25, color='Black mesh',
         img=[('loover-1', 'Global Loover task chair with black mesh back and fabric seat'), ('loover-2', 'Three-quarter view of the Global Loover chair'), ('loover-3', 'Front view of the Global Loover chair')],
         sub='Pre-owned. Black mesh back.', lede='Black mesh back, fabric seat and adjustable arms.', line='Black mesh back. Adjustable arms.',
         what='It is a pre-owned task chair from the Global Loover line. It has an open back frame covered in flexible mesh, a black fabric seat and adjustable arms.',
         cond=WEAR,
         cards=[('Stays cool', 'The mesh back lets air through and flexes with you.'), ('Arms that adjust', 'The arms move up and down to fit your desk.'), ('Clean look', 'Black mesh, a black seat and a black base fit any office.')],
         specs=[('Brand', 'Global'), ('Model', 'Loover'), ('Style', 'Task chair'), ('Colour', 'Black'), ('Back', 'Mesh over an open frame'), ('Seat', 'Fabric'), ('Arms', 'Adjustable'), ('Controls', 'Seat height and tilt'), ('Base', 'Black five-star base with casters')],
         ld='Pre-owned Global Loover task chair with a black mesh back, black fabric seat and adjustable arms.'),
    dict(key='bl1400p', file='dauphin-bl1400p-chair.html', name='Dauphin BL1400P Chair', brand='Dauphin', model='BL1400P', buy=195, rent=25, color='Black fabric',
         img=[('bl1400p-1', 'Dauphin BL1400P task chair in black fabric with adjustable arms'), ('bl1400p-2', 'Three-quarter view of the Dauphin BL1400P chair'), ('bl1400p-3', 'Front view of the Dauphin BL1400P chair')],
         sub='Pre-owned. Black fabric task chair.', lede='Black fabric with a shaped back and adjustable arms.', line='Black fabric. Shaped back. Adjustable arms.',
         what='It is a pre-owned task chair from Dauphin, with a shaped upholstered back, a padded fabric seat and adjustable arms.',
         cond=WEAR,
         cards=[('Shaped back', 'A curved, upholstered back follows the shape of your back.'), ('Padded seat', 'A thick fabric seat for long days.'), ('Arms that adjust', 'Set the arm height to fit your desk.')],
         specs=[('Brand', 'Dauphin'), ('Model', 'BL1400P'), ('Style', 'Task chair'), ('Colour', 'Black'), ('Upholstery', 'Fabric'), ('Arms', 'Adjustable'), ('Controls', 'Seat height and tilt'), ('Base', 'Black five-star base with casters')],
         ld='Pre-owned Dauphin BL1400P task chair in black fabric with a shaped back and adjustable arms.'),
]
for p in PRE:
    p['ptxt'] = f'Buy ${p["buy"]}. Rent ${p["rent"]}/mo'
    p['price'] = p['buy']
PRE_FILE = 'preowned-chairs.html'


def pre_faq(c):
    return [(f'What is the {c["name"]}?', c['what']),
            ('Is it new?', 'No. This chair is pre-owned. ' + c['cond'].replace('Pre-owned. ', '', 1)),
            ('How much does it cost?', f'Buy it for ${c["buy"]} per chair, or rent it for ${c["rent"]} per chair per month. Delivery is quoted separately.'),
            ('How does renting work?', 'Send a quote request with the number of chairs. We confirm availability and the monthly price the same business day.'),
            ('Can I buy some chairs and rent others?', 'Yes. Add some chairs from the pre-owned page and some from the rental page. One request covers both.'),
            ('Can I add chairs to my desk or bench quote?', 'Yes. Add the chairs to your quote with the desks or benches. One request covers everything.'),
            ('Do you deliver?', 'Yes. Our team delivers across New York City and the tristate area. Delivery is quoted separately.'),
            ('Can I see other chairs?', 'Yes. See all pre-owned and rental chairs, or the new task and executive chairs.')]


def rfile(c):
    return c['file'].replace('.html', '-rental.html')


def pre_page(c, mode='buy'):
    rent = mode == 'rent'
    imgs = c['img']
    sl = ''.join(f'<img src="img/{f}.jpg" alt="{html.escape(a)}" width="1600" height="1280"{" fetchpriority=\"high\"" if i == 0 else ""}>' for i, (f, a) in enumerate(imgs))
    th = ''.join(f'<button type="button" aria-label="Photo {i+1}"><img src="img/{f}.jpg" alt=""></button>' for i, (f, a) in enumerate(imgs))
    gal = f'<div class="gal"><div class="gal-main">{sl}</div><div class="thumbs" role="group" aria-label="Photos">{th}</div></div>'
    price = f'${c["rent"]}<small>per chair, per month</small>' if rent else f'${c["buy"]}<small>per chair. Delivery quoted separately.</small>'
    cond = c['cond'].split('. Ask')[0] + '.'
    panel = f"""<div class="panel" id="panel">
  <div><p class="brand">{"Rent" if rent else "Pre-owned"}. {html.escape(c["brand"])}</p><h2>{html.escape(c["name"])}</h2><p class="lede">{html.escape(c["lede"])}</p></div>
  <p class="price" id="price">{price}</p>
  <div class="buyrow">
    <div class="qtyrow"><div><p class="mini">Chairs</p><div class="qty"><button type="button" id="qMinus" aria-label="Fewer chairs">&minus;</button><output id="qOut" aria-live="polite">4</output><button type="button" id="qPlus" aria-label="More chairs">+</button></div></div><p class="total" id="total"></p></div>
    <div class="cta"><button type="button" class="btn btn-signal" id="addBtn" aria-pressed="false">Add to quote</button><a class="btn btn-line" id="reqBtn" href="#quote">Request quote</a></div>
  </div>
  <ul class="facts-list"><li>{html.escape(cond)}</li><li>Delivered by our team</li><li>Add them to a desk or bench quote</li></ul>
  <div id="panelEnd"></div>
</div>"""
    cards = ''.join(f'<div><h3>{t}</h3><p>{p}</p></div>' for t, p in c['cards'])
    why = f'<section class="pad"><div class="wrap"><h2 class="big-head wide">Why teams pick it.</h2><div class="cards3">{cards}</div></div></section>'
    rows = [('Price', [f'<span class="p">${c["buy"]} per chair</span>', f'<span class="p">${c["rent"]} per chair per month</span>']),
            ('How you pay', ['One payment', 'Monthly']),
            ('Condition', [cond, cond]),
            ('Best for', ['Chairs you will keep', 'Seats that may change']),
            ('Delivery', ['By our team. Quoted separately.', 'By our team. Quoted separately.'])]
    ORD = ['buy', 'rent']; NM = {'buy': 'Pre-owned', 'rent': 'Rent'}; FL = {'buy': c['file'], 'rent': rfile(c)}
    head_c = ''.join(f'<th scope="col"{" class=\"here\"" if m == mode else ""}><a href="{FL[m]}">{NM[m]}</a><small>{"You are here" if m == mode else "See this option"}</small></th>' for m in ORD)
    body_c = ''.join(f'<tr><th scope="row">{lab}</th>' + ''.join(f'<td{" class=\"here\"" if ORD[i] == mode else ""}>{v}</td>' for i, v in enumerate(vals)) + '</tr>' for lab, vals in rows)
    compare = f"""<section class="cmp-sec grey-band" id="compare"><div class="wrap">
  <h2 class="big-head wide">Compare pre-owned and rental.</h2>
  <p class="big-sub">See how price and flexibility differ for the {html.escape(c["name"])}.</p>
  <div class="cmp two" tabindex="0" aria-label="Compare pre-owned and rental {html.escape(c["name"])}"><table><thead><tr><th scope="col"></th>{head_c}</tr></thead><tbody>{body_c}</tbody></table></div>
</div></section>"""
    others = [o for o in PRE if o is not c] + MIRRA
    more = f"""<section class="pad" id="more"><div class="wrap">
  <h2 class="big-head wide">More chairs.</h2>
  <p class="big-sub">Other pre-owned chairs. Buy or rent.</p>
  <div class="pgrid">{''.join(card(o) for o in others[:3])}</div>
  <p class="seeall"><a href="{PRE_FILE}">See all pre-owned and rental chairs</a></p>
</div></section>"""
    rws = [('Name', c['name']), ('Condition', cond.rstrip('.')), ('Buy', f'${c["buy"]} per chair'), ('Rent', f'${c["rent"]} per chair, per month')] + c['specs']
    specs = '<section class="specs-sec pad grey-band"><div class="wrap"><h2 class="big-head wide">The details.</h2><dl class="spec-list">' + ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in rws) + '</dl></div></section>'
    fq = pre_faq(c)
    faq = '<section class="faq-sec"><div class="wrap"><h2 class="big-head wide">Questions we get.</h2><div class="faq">' + ''.join(f'<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q, a in fq) + '</div></div></section>'
    ld = []
    if not rent:
        ld.append({'@context': 'https://schema.org', '@type': 'Product', 'name': c['name'] + ' (pre-owned)', 'brand': {'@type': 'Brand', 'name': c['brand']}, 'description': c['ld'],
                   'offers': {'@type': 'Offer', 'priceCurrency': 'USD', 'price': str(c['buy']), 'itemCondition': 'https://schema.org/UsedCondition', 'availability': 'https://schema.org/InStock', 'seller': {'@type': 'Organization', 'name': 'Startup Furniture NYC'}}})
    ld.append({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in fq]})
    extra = ''.join(f'<script type="application/ld+json">{json.dumps(o)}</script>\n' for o in ld)
    if rent:
        title = f'{c["name"]} Rental NYC | Rent Office Chairs ${c["rent"]}/mo | Startup Furniture NYC'
        desc = f'Rent a {c["name"]} for your NYC startup. ${c["rent"]} per chair per month. {c["lede"].rstrip(".")}. Delivered by our team.'
        h1 = f'{c["name"]} rental.'; sub = f'By the chair, by the month. ${c["rent"]} per chair.'
        pb = f'Rent ${c["rent"]}/mo per chair'
    else:
        title = f'Pre-Owned {c["name"]} NYC | Buy ${c["buy"]} | Startup Furniture NYC'
        desc = f'Pre-owned {c["name"]} for NYC startups and growing teams. {c["lede"].rstrip(".")}. ${c["buy"]} per chair. Delivered by our team.'
        h1 = f'Pre-owned {c["name"]}.'; sub = f'{c["sub"].split(". ", 1)[1] if ". " in c["sub"] else c["sub"]} ${c["buy"]} per chair.'
        pb = f'Buy ${c["buy"]} per chair'
    modes_nav = ''.join(f'<a href="{FL[m]}"{" aria-current=\"page\"" if m == mode else ""}>{NM[m]}</a>' for m in ORD)
    pbar = f'<div class="pbar" id="pbar"><div class="wrap"><div><b>{html.escape(c["name"])}</b><span>{pb}</span></div><a class="btn btn-signal" href="#quote">Request quote</a></div></div>'
    body = f"""<body data-mode="chair-pre" data-plan="{mode}" data-price="{c["buy"]}" data-rent="{c["rent"]}" data-name="{html.escape(c["name"])}" data-color="{html.escape(c["color"])}">
{make_nav(PRE_FILE)}
{pbar}
<main id="top">
  <section class="pg-head">
    <div class="wrap">
      <h1>{html.escape(h1)}</h1>
      <p class="sub">{html.escape(sub)}</p>
      <nav class="modes-nav" aria-label="Choose Pre-owned or Rent">{modes_nav}</nav>
    </div>
  </section>
  <section class="pdp"><div class="wrap">{gal}{panel}</div></section>
  {why}
  {compare}
  {more}
  {specs}
  {faq}
  {QUOTE.replace('__PAGE__', c["name"] + ': ' + NM[mode])}
</main>
{FOOT}
<script src="js/nav.js"></script>
<script src="js/product.js"></script>
</body>"""
    return head(title, desc, extra) + body + '\n</html>\n'


def preowned_page():
    items = PRE + MIRRA
    body = f"""<body data-mode="catalog">
{make_nav(PRE_FILE)}
<main id="top">
  <section class="pg-head">
    <div class="wrap">
      <h1>Pre-owned and rental chairs.</h1>
      <p class="sub">Buy from $150 or rent from $25 per month.</p>
    </div>
  </section>
  <section class="cat-sec"><div class="wrap">
    <div class="pgrid">{''.join(card(c) for c in items)}</div>
  </div></section>
  <section class="pad"><div class="wrap">
    <h2 class="big-head wide">Need something else?</h2>
    <p class="big-sub">See the new chairs, or ask us for another pre-owned model.</p>
    <p class="seeall"><a href="task-chairs.html">New task chairs</a> &nbsp; <a href="executive-chairs.html">New executive chairs</a></p>
  </div></section>
  {QUOTE.replace('__PAGE__', 'Pre-owned and rental chairs')}
</main>
{FOOT}
<script src="js/nav.js"></script>
<script src="js/product.js"></script>
</body>"""
    return head('Pre-Owned and Rental Office Chairs NYC | Buy from $150 or Rent from $25/mo | Startup Furniture NYC',
                'Pre-owned office chairs for NYC startups and growing teams. Buy from $150 or rent from $25 per chair per month. HBF, Stylex, Global, Dauphin and Herman Miller. Delivered by our team.') + body + '\n</html>\n'

def all_page():
    t, e = of('task'), of('exec')
    lo = min(c['price'] for c in CHAIRS)
    def sec(id_, h, sub, items, grey):
        cls = 'cat-sec' if grey else 'pad catx'
        return f'<section class="{cls}" id="{id_}"><div class="wrap"><h2 class="big-head wide">{h}</h2><p class="big-sub">{sub}</p><div class="pgrid" style="margin-top:clamp(24px,3vw,40px)">' + ''.join(card(c) for c in items) + '</div></div></section>'
    body = f'''<body data-mode="catalog">
{make_nav('chairs.html')}
<main id="top">
  <section class="pg-head">
    <div class="wrap">
      <h1>Office chairs.</h1>
      <p class="sub">New from ${lo}. Pre-owned to buy or rent.</p>
      <nav class="modes-nav" aria-label="Jump to a chair type"><a href="#task">Task</a><a href="#executive">Executive</a><a href="#pre-owned">Pre-owned</a></nav>
    </div>
  </section>
  {sec('task', 'Task chairs.', f'New. From ${min(c["price"] for c in t)}.', t, True)}
  {sec('executive', 'Executive chairs.', f'New. From ${min(c["price"] for c in e)}.', e, False)}
  {sec('pre-owned', 'Pre-owned chairs.', 'Buy from $150 or rent from $25 per month.', PRE + MIRRA, True)}
  {QUOTE.replace('__PAGE__', 'Office chairs')}
</main>
{FOOT}
<script src="js/nav.js"></script>
<script src="js/product.js"></script>
</body>'''
    return head(f'Office Chairs NYC | New, Pre-Owned and Rental | Startup Furniture NYC', f'Office chairs for NYC startups and growing teams. New task and executive chairs from ${lo}, plus pre-owned chairs to buy from $150 or rent from $25 per month. Delivered by our team.') + body + '\n</html>\n'


if __name__ == '__main__':
    open('chairs.html', 'w').write(all_page()); print('wrote chairs.html')
    for c in CHAIRS:
        open(c['file'], 'w').write(product_page(c)); print('wrote', c['file'])
    for k in CATS:
        open(CATS[k]['file'], 'w').write(category_page(k)); print('wrote', CATS[k]['file'])
    for c in PRE:
        open(c['file'], 'w').write(pre_page(c, 'buy')); print('wrote', c['file'])
        open(rfile(c), 'w').write(pre_page(c, 'rent')); print('wrote', rfile(c))
    open(PRE_FILE, 'w').write(preowned_page()); print('wrote', PRE_FILE)
