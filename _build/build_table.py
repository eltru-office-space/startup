#!/usr/bin/env python3
"""Generates the boat-shape conference table page (new)."""
import json, html
from build import NAV, make_nav, FOOT, QUOTE, FAVICON

FILE = 'conference-tables.html'
TITLE = 'Boat Cube Base Table NYC | Conference Tables, 8, 10 and 12 ft | Startup Furniture NYC'
DESC = 'New Boat Cube Base conference tables for NYC startups and growing teams. 7 finishes, 8, 10 and 12 ft sizes from $950, with built-in power and data ports. Delivered and installed by our team.'
SIZES = [('8', '950', '6 to 8'), ('10', '1,200', '8 to 10'), ('12', '1,595', '10 to 12')]

FAQ = [
    ('What is a Boat Cube Base Table?', 'The sides curve out in the middle and narrow at the ends, like a boat. Everyone at the table has a clear line of sight to everyone else.'),
    ('Is it new?', 'Yes. It is a new table. Pick from 7 finishes.'),
    ('What finishes are there?', 'Aspen top with Aspen base, White top with Grey, White, Espresso or Aspen base, Grey top with Grey base, and Espresso top with Espresso base.'),
    ('What sizes are available?', '8, 10 and 12 ft long, all 4 ft wide. The 8 ft table is $950, the 10 ft is $1,200 and the 12 ft is $1,595.'),
    ('How many people does it seat?', 'About 6 to 8 people at 8 ft, 8 to 10 at 10 ft and 10 to 12 at 12 ft.'),
    ('Is power included?', 'Yes. A power module is built in. It has 2 power outlets, 2 USB charging ports, a USB 3.0 data port, an HDMI 2.0 port, an RJ45 Cat 6 data port and an RJ11 phone port.'),
    ('How is the top made?', 'High-density laminate, 1.5 in thick, with DuraEdge detailing on every exposed edge.'),
    ('Are chairs included?', 'No. Add chairs to the same quote. We have pre-owned Herman Miller Mirra 2 chairs.'),
    ('Do you deliver and install?', 'Yes. Our team delivers and installs across New York City and the tristate area. Delivery is quoted separately.'),
]


FIN = [('White top, Aspen base', '#ffffff', '#d9b07a', 7), ('Aspen top, Aspen base', '#d9b07a', '#d9b07a', 1), ('White top, Grey base', '#ffffff', '#6d6f72', 2),
       ('Grey top, Grey base', '#74777a', '#74777a', 3), ('White top, White base', '#ffffff', '#ffffff', 4), ('White top, Espresso base', '#ffffff', '#3b2b2a', 5), ('Espresso top, Espresso base', '#3b2b2a', '#3b2b2a', 6)]


def gallery():
    sl = ''.join(f'<img src="img/boat-{f}.jpg" alt="Boat Cube Base Table, {n.lower()}" width="1600" height="1280"{" fetchpriority=\"high\"" if i == 0 else " loading=\"lazy\""}>' for i, (n, _, _, f) in enumerate(FIN))
    th = ''.join(f'<button type="button" aria-label="{n}"><img src="img/boat-{f}.jpg" alt=""></button>' for i, (n, _, _, f) in enumerate(FIN))
    return f'<div class="gal"><div class="gal-main">{sl}</div><div class="thumbs" role="group" aria-label="Photos">{th}</div></div>'


def room():
    return '<section class="wide"><div class="wrap"><h2 class="big-head wide">Ready for a real meeting room.</h2><p class="big-sub">Illustration of a conference table with Mirra 2 chairs in a bright workspace.</p><div class="wide-frame"><img src="img/table-room.jpg" alt="Illustration of a team meeting at a conference table with Mirra 2 chairs" width="2400" height="1340" loading="lazy"></div></div></section>'


def panel():
    opts = ''.join(f'<button type="button" class="opt" role="radio" aria-checked="{"true" if s == "10" else "false"}" data-v="{s}" data-price="{p.replace(",", "")}"><b>{s} ft</b><span>${p}</span></button>' for s, p, _ in SIZES)
    fins = ''.join(f'<button type="button" class="sw" role="radio" aria-checked="{"true" if i == 0 else "false"}" aria-label="{n}" title="{n}" data-v="{n}" data-i="{i}" style="background:linear-gradient(135deg,{t} 50%,{b} 50%)"></button>' for i, (n, t, b, f) in enumerate(FIN))
    return f'''<div class="panel" id="panel">
  <div><p class="brand">New. Conference table</p><h2>Boat Cube Base Table</h2><p class="lede">Boat-shape top on two cube bases, with built-in power and data.</p></div>
  <p class="price" id="price">$1,200<small>per table</small></p>
  <div class="grp"><div class="lab">Size <span id="sizeLab">10 ft x 4 ft</span></div>
    <div class="opts" id="sizes" role="radiogroup" aria-label="Table length">{opts}</div></div>
  <div class="grp"><div class="lab">Finish <span id="finLab">{FIN[0][0]}</span></div>
    <div class="sws" id="fins" role="radiogroup" aria-label="Finish">{fins}</div></div>
  <p class="seatnote" id="seatNote"></p>
  <div class="buyrow">
    <div class="qtyrow"><div><p class="mini">Tables</p><div class="qty"><button type="button" id="qMinus" aria-label="Fewer tables">&minus;</button><output id="qOut" aria-live="polite">1</output><button type="button" id="qPlus" aria-label="More tables">+</button></div></div><p class="total" id="total"></p></div>
    <div class="cta"><button type="button" class="btn btn-signal" id="addBtn" aria-pressed="false">Add to quote</button><a class="btn btn-line" id="reqBtn" href="#quote">Request quote</a></div>
  </div>
  <ul class="facts-list"><li>New. Power module included</li><li>7 finishes</li><li>Delivered and installed by our team. Quoted separately.</li><li>Add chairs to the same quote</li></ul>
  <div id="panelEnd"></div>
</div>'''


def stats():
    return '''<section class="statband"><div class="wrap">
  <h2 class="big-head wide">Ready for your next meeting.</h2>
  <p class="big-sub">Power and data are built into the table.</p>
  <div class="stats">
    <div class="stat"><b><span data-count="4">4</span><i>ft</i></b><span>Wide</span><small>At the middle of the table</small></div>
    <div class="stat"><b><span data-count="1.5">1.5</span><i>in</i></b><span>Top thickness</span><small>High-density laminate</small></div>
    <div class="stat"><b><span data-count="2">2</span></b><span>Power outlets</span><small>Plus USB, HDMI and data ports</small></div>
    <div class="stat"><b><span data-count="3">3</span></b><span>Sizes</span><small>8, 10 and 12 ft long</small></div>
  </div>
</div></section>'''


def cards():
    c = [('Everyone can see each other', 'The boat shape gives every seat a clear line of sight.'),
         ('Cables stay out of sight', 'The cube base and grommets keep power and data cables tidy.'),
         ('Built to last', 'Tough laminate with DuraEdge detailing on every exposed edge.')]
    h = ''.join(f'<div><h3>{t}</h3><p>{p}</p></div>' for t, p in c)
    return f'<section class="pad"><div class="wrap"><h2 class="big-head wide">Why it works for meetings.</h2><div class="cards3">{h}</div></div></section>'


def compare():
    rows = [('Price', [f'<span class="p">${p}</span>' for _, p, _ in SIZES]),
            ('Size', [f'{s} ft x 4 ft' for s, _, _ in SIZES]),
            ('Seats about', [n for _, _, n in SIZES]),
            ('Top', ['Laminate, 1.5 in thick'] * 3),
            ('Base', ['Two cube bases'] * 3),
            ('Finishes', ['7 combinations'] * 3),
            ('Power and data', ['Built-in module'] * 3),
            ('Condition', ['New'] * 3)]
    head = ''.join(f'<th scope="col"><b>{s} ft</b><small>${p}</small></th>' for s, p, _ in SIZES)
    body = ''.join(f'<tr><th scope="row">{lab}</th>' + ''.join(f'<td>{v}</td>' for v in vals) + '</tr>' for lab, vals in rows)
    return f'''<section class="cmp-sec grey-band" id="compare"><div class="wrap">
  <h2 class="big-head wide">Pick your size.</h2>
  <p class="big-sub">All tables are 4 ft wide.</p>
  <div class="cmp" tabindex="0" aria-label="Compare conference table sizes"><table><thead><tr><th scope="col"></th>{head}</tr></thead><tbody>{body}</tbody></table></div>
</div></section>'''


def specs():
    rows = [('Shape', 'Boat'), ('Sizes', '8, 10 and 12 ft long, 4 ft wide'), ('Finishes', 'Aspen, White, Grey and Espresso. 7 top and base combinations'), ('Top', 'High-density laminate, 1.5 in thick'), ('Edges', 'DuraEdge on all exposed edges'), ('Base', 'Two cube bases'), ('Cable management', 'Grommets and cube base'), ('Power module', '2 power outlets, 2 USB charging ports, 1 USB 3.0 data port, 1 HDMI 2.0 port, 1 RJ45 Cat 6 data port, 1 RJ11 phone port'), ('Condition', 'New'), ('Chairs', 'Not included')]
    dl = ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in rows)
    return f'<section class="specs-sec pad"><div class="wrap"><h2 class="big-head wide">The details.</h2><dl class="spec-list">{dl}</dl></div></section>'


def faq():
    d = ''.join(f'<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q, a in FAQ)
    return f'<section class="faq-sec"><div class="wrap"><h2 class="big-head wide">Questions we get.</h2><div class="faq">{d}</div></div></section>'


def jsonld():
    o1 = {'@context': 'https://schema.org', '@type': 'Product', 'name': 'Boat Cube Base Table', 'brand': {'@type': 'Brand', 'name': 'Startup Furniture NYC'},
          'description': 'New boat-shape conference table on two cube bases with built-in power and data module. 7 finishes. 8, 10 and 12 ft long, 4 ft wide.',
          'offers': {'@type': 'AggregateOffer', 'priceCurrency': 'USD', 'lowPrice': '950', 'highPrice': '1595', 'offerCount': '3', 'itemCondition': 'https://schema.org/NewCondition', 'seller': {'@type': 'Organization', 'name': 'Startup Furniture NYC'}}}
    o2 = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ]}
    return ''.join(f'<script type="application/ld+json">{json.dumps(o)}</script>\n' for o in (o1, o2))


def page():
    nav = make_nav(FILE)
    pbar = '<div class="pbar" id="pbar"><div class="wrap"><div><b>Boat Cube Base Table</b><span>From $950</span></div><a class="btn btn-signal" href="#quote">Request quote</a></div></div>'
    body = f'''<body data-mode="table-new">
{nav}
{pbar}
<main id="top">
  <section class="pg-head">
    <div class="wrap">
      <h1>Boat Cube Base Table.</h1>
      <p class="sub">Conference table. 7 finishes. Built-in power. From $950.</p>
    </div>
  </section>
  <section class="pdp"><div class="wrap">{gallery()}{panel()}</div></section>
  {stats()}
  {cards()}
  {room()}
  {compare()}
  {specs()}
  {faq()}
  {QUOTE.replace('__PAGE__', 'Boat Cube Base Table')}
</main>
{FOOT}
<script src="js/nav.js"></script>
<script src="js/product.js"></script>
</body>'''
    head = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(TITLE)}</title>
<meta name="description" content="{html.escape(DESC)}">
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
{jsonld()}</head>
'''
    return head + body + '\n</html>\n'


if __name__ == '__main__':
    open(FILE, 'w').write(page())
    print('wrote', FILE)
