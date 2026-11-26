#!/usr/bin/env python3
"""Generates the Herman Miller Mirra 2 chair pages (pre-owned and rental)."""
import json, html
from build import NAV, make_nav, FOOT, QUOTE, FAVICON

PAGES = {
    'used': dict(
        file='used-office-chairs.html',
        title='Used Herman Miller Mirra 2 Chair NYC | Pre-Owned Office Chairs | Startup Furniture NYC',
        desc='Pre-owned Herman Miller Mirra 2 office chair for NYC startups and growing teams. TriFlex back, mesh seat, adjustable arms. $450 per chair. Delivered by our team.',
        h1='Pre-owned Herman Miller Mirra 2 chairs.',
        sub='TriFlex back. Adjustable arms. $450 per chair.',
    ),
    'rent': dict(
        file='office-chair-rental.html',
        title='Herman Miller Mirra 2 Chair Rental NYC | Rent Office Chairs | Startup Furniture NYC',
        desc='Rent a Herman Miller Mirra 2 office chair for your NYC startup. From $28 per chair per month. TriFlex back, mesh seat, adjustable arms. Delivered by our team.',
        h1='Herman Miller Mirra 2 chair rental.',
        sub='By the chair, by the month. From $28 per chair.',
    ),
}
ORDER = ['used', 'rent']
NAMES = {'used': 'Pre-owned', 'rent': 'Rent'}
COND = 'Pre-owned. Minor scratches on the frame, barely noticeable.'

FAQ = {
    'used': [
        ('What is the Herman Miller Mirra 2?', 'It is a task chair with a flexible back, a mesh seat and adjustable arms. It moves with you as you lean, twist and reach.'),
        ('Is it new?', 'No. These chairs are pre-owned. You can expect minor scratches on the frame that are barely noticeable. Ask us for more photos any time.'),
        ('What is the TriFlex back?', 'TriFlex is a one-piece polymer back with zones of support. It flexes with your body and is easy to clean.'),
        ('Are the arms adjustable?', 'Yes. All our Mirra 2 chairs have adjustable arms.'),
        ('How much weight does it hold?', 'Up to 350 lb.'),
        ('Can I add chairs to my desk or bench quote?', 'Yes. Add the chairs to your quote with the desks or benches. One request covers everything.'),
        ('Do you deliver?', 'Yes. Our team delivers across New York City and the tristate area. Delivery is quoted separately.'),
        ('Can I rent the chair instead?', 'Yes. See the Mirra 2 chair rental page.'),
    ],
    'rent': [
        ('How does chair rental work?', 'Send a quote request with the number of chairs. We confirm availability and the monthly price the same business day.'),
        ('What does it cost?', 'Rental starts at $28 per chair per month. Delivery is quoted separately.'),
        ('What condition are the chairs in?', 'They are pre-owned. You can expect minor scratches on the frame that are barely noticeable.'),
        ('Can I rent chairs with desks or benching?', 'Yes. Add the chairs to your quote with the desks or benches. One request covers everything.'),
        ('Can I buy instead?', 'Yes. See the pre-owned Mirra 2 page and the comparison above.'),
        ('Can I rent some chairs and buy others?', 'Yes. Many teams buy the chairs they will keep and rent the rest.'),
        ('Do you deliver?', 'Yes. Our team delivers across New York City and the tristate area.'),
    ],
}


def gallery(mode):
    imgs = [('chair-1.jpg', 'Herman Miller Mirra 2 office chair in graphite with TriFlex back and adjustable arms'),
            ('chair-bench.jpg', 'Two Mirra 2 chairs at an office bench'),
            ('mirra-1.jpg', 'Close view of the adjustable arm and TriFlex back on a Mirra 2 chair'),
            ('mirra-2.jpg', 'Back view of a Mirra 2 chair showing the TriFlex back'),
            ('mirra-3.jpg', 'Three-quarter view of a Mirra 2 chair with open TriFlex back and mesh seat')]
    sl = ''.join(f'<img src="img/{f}" alt="{a}" width="1600" height="1280"{" fetchpriority=\"high\"" if i == 0 else ""}>' for i, (f, a) in enumerate(imgs))
    th = ''.join(f'<button type="button" aria-label="Photo {i+1}"><img src="img/{f}" alt=""></button>' for i, (f, a) in enumerate(imgs))
    return f'<div class="gal"><div class="gal-main">{sl}</div><div class="thumbs" role="group" aria-label="Photos">{th}</div></div>'


def panel(mode):
    used = mode == 'used'
    brand = 'Pre-owned. Herman Miller' if used else 'Rent. Herman Miller'
    lede = 'Graphite TriFlex back, mesh seat and adjustable arms.'
    price = '$450<small>per chair. Delivery quoted separately.</small>' if used else 'From $28<small>per chair, per month. Delivery quoted separately.</small>'
    return f'''<div class="panel" id="panel">
  <div><p class="brand">{brand}</p><h2>Mirra 2 Chair</h2><p class="lede">{lede}</p></div>
  <p class="price" id="price">{price}</p>
  <div class="buyrow">
    <div class="qtyrow"><div><p class="mini">Chairs</p><div class="qty"><button type="button" id="qMinus" aria-label="Fewer chairs">&minus;</button><output id="qOut" aria-live="polite">4</output><button type="button" id="qPlus" aria-label="More chairs">+</button></div></div><p class="total" id="total"></p></div>
    <div class="cta"><button type="button" class="btn btn-signal" id="addBtn" aria-pressed="false">Add to quote</button><a class="btn btn-line" id="reqBtn" href="#quote">Request quote</a></div>
  </div>
  <ul class="facts-list"><li>{COND}</li><li>Delivered by our team</li><li>Add them to a desk or bench quote</li></ul>
  <div id="panelEnd"></div>
</div>'''


def stats():
    return '''<section class="statband"><div class="wrap">
  <h2 class="big-head wide">A chair that moves with you.</h2>
  <p class="big-sub">Made by Herman Miller. Built for long days.</p>
  <div class="stats">
    <div class="stat"><b><span data-count="350">350</span><i>lb</i></b><span>Weight capacity</span><small>Up to 350 lb</small></div>
    <div class="stat"><b><span data-count="16">16</span><i>in</i></b><span>Lowest seat height</span><small>From the floor</small></div>
    <div class="stat"><b><span data-count="20.5">20.5</span><i>in</i></b><span>Highest seat height</span><small>From the floor</small></div>
    <div class="stat"><b><span data-count="11.5">11.5</span><i>in</i></b><span>Highest arm height</span><small>Lowest is 6 in</small></div>
  </div>
</div></section>'''


def cards(mode):
    c = [('Flexes with you', 'The loop spine twists, so you can stretch and reach without getting up.'),
         ('Supports your back', 'The TriFlex back has zones of support and moves as you lean.'),
         ('Stays cool', 'An open back and a mesh seat let air through all day.')]
    h = ''.join(f'<div><h3>{t}</h3><p>{p}</p></div>' for t, p in c)
    return f'<section class="pad"><div class="wrap"><h2 class="big-head wide">Why people like it.</h2><div class="cards3">{h}</div></div></section>'


def room():
    return '<section class="wide"><div class="wrap"><h2 class="big-head wide">Ready for a real office.</h2><p class="big-sub">Illustration of Mirra 2 chairs at office benching in a bright workspace.</p><div class="wide-frame"><img src="img/chair-room.jpg" alt="Illustration of two people working at an office bench in Mirra 2 chairs" width="2400" height="1340" loading="lazy"></div></div></section>'


def compare(mode):
    rows = [
        ('Price', ['<span class="p">$450 per chair</span>', '<span class="p">From $28 per chair per month</span>']),
        ('How you pay', ['One payment', 'Monthly']),
        ('Condition', ['Pre-owned. Minor scratches on the frame', 'Pre-owned. Minor scratches on the frame']),
        ('Back', ['TriFlex', 'TriFlex']),
        ('Arms', ['Adjustable', 'Adjustable']),
        ('Best for', ['Chairs you will keep', 'Seats that may change']),
        ('Delivery', ['By our team. Quoted separately.', 'By our team. Quoted separately.']),
    ]
    head = ''
    for m in ORDER:
        here = ' class="here"' if m == mode else ''
        sub = '<small>You are here</small>' if m == mode else '<small>See this option</small>'
        head += f'<th scope="col"{here}><a href="{PAGES[m]["file"]}">{NAMES[m]}</a>{sub}</th>'
    body = ''
    for lab, vals in rows:
        cells = ''.join(f'<td{" class=\"here\"" if ORDER[i] == mode else ""}>{v}</td>' for i, v in enumerate(vals))
        body += f'<tr><th scope="row">{lab}</th>{cells}</tr>'
    return f'''<section class="cmp-sec grey-band" id="compare"><div class="wrap">
  <h2 class="big-head wide">Compare pre-owned and rental.</h2>
  <p class="big-sub">See how price and flexibility differ for the Mirra 2.</p>
  <div class="cmp two" tabindex="0" aria-label="Compare pre-owned and rental Mirra 2 chairs"><table><thead><tr><th scope="col"></th>{head}</tr></thead><tbody>{body}</tbody></table></div>
</div></section>'''


def specs():
    rows = [('Brand', 'Herman Miller Mirra 2, pre-owned'), ('Condition', 'Minor scratches on the frame, barely noticeable'), ('Back', 'TriFlex, one-piece polymer'), ('Seat', 'Mesh'), ('Colour', 'Graphite'), ('Arms', 'Adjustable'), ('Tilt', 'Harmonic 2, moves with you'), ('Seat height', '16 to 20½ in'), ('Weight capacity', '350 lb'), ('Base', 'Graphite five-star base with casters')]
    dl = ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in rows)
    return f'<section class="specs-sec pad"><div class="wrap"><h2 class="big-head wide">The details.</h2><dl class="spec-list">{dl}</dl></div></section>'


def faq(mode):
    d = ''.join(f'<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q, a in FAQ[mode])
    return f'<section class="faq-sec"><div class="wrap"><h2 class="big-head wide">Questions we get.</h2><div class="faq">{d}</div></div></section>'


def jsonld(mode):
    out = []
    if mode == 'used':
        out.append({'@context': 'https://schema.org', '@type': 'Product', 'name': 'Herman Miller Mirra 2 Chair (pre-owned)', 'brand': {'@type': 'Brand', 'name': 'Herman Miller'},
                    'description': 'Pre-owned Herman Miller Mirra 2 office chair in graphite with TriFlex back, mesh seat and adjustable arms. Minor scratches on the frame.',
                    'offers': {'@type': 'Offer', 'priceCurrency': 'USD', 'price': '450', 'itemCondition': 'https://schema.org/UsedCondition', 'availability': 'https://schema.org/InStock', 'seller': {'@type': 'Organization', 'name': 'Startup Furniture NYC'}}})
    out.append({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ[mode]]})
    return ''.join(f'<script type="application/ld+json">{json.dumps(o)}</script>\n' for o in out)


def page(mode):
    p = PAGES[mode]
    nav = make_nav('preowned-chairs.html')
    modes_nav = ''.join(f'<a href="{PAGES[m]["file"]}"{" aria-current=\"page\"" if m == mode else ""}>{NAMES[m]}</a>' for m in ORDER)
    from_p = '$450' if mode == 'used' else '$28/mo'
    pbar = f'<div class="pbar" id="pbar"><div class="wrap"><div><b>{"Mirra 2 chair, pre-owned" if mode == "used" else "Mirra 2 chair rental"}</b><span>From {from_p} per chair</span></div><a class="btn btn-signal" href="#quote">Request quote</a></div></div>'
    body = f'''<body data-mode="chair-{mode}">
{nav}
{pbar}
<main id="top">
  <section class="pg-head">
    <div class="wrap">
      <h1>{p["h1"]}</h1>
      <p class="sub">{p["sub"]}</p>
      <nav class="modes-nav" aria-label="Choose Pre-owned or Rent">{modes_nav}</nav>
    </div>
  </section>
  <section class="pdp"><div class="wrap">{gallery(mode)}{panel(mode)}</div></section>
  {stats()}
  {cards(mode)}
  {room()}
  {compare(mode)}
  {specs()}
  {faq(mode)}
  {QUOTE.replace('__PAGE__', 'Mirra 2 chairs: ' + NAMES[mode])}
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
<title>{html.escape(p["title"])}</title>
<meta name="description" content="{html.escape(p["desc"])}">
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
{jsonld(mode)}</head>
'''
    return head + body + '\n</html>\n'


if __name__ == '__main__':
    for m in ORDER:
        open(PAGES[m]['file'], 'w').write(page(m))
        print('wrote', PAGES[m]['file'])
