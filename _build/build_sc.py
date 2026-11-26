#!/usr/bin/env python3
"""Generates the Steelcase Avenir benching pages (refurbished and rental)."""
import json, html
from build import NAV, make_nav, FOOT, QUOTE, FAVICON
from build_bench import prod_nav, FILES

PAGES = {
    'used': dict(
        file=FILES[('sc', 'used')],
        title='Refurbished Steelcase Benching NYC | Avenir Office Benching | Startup Furniture NYC',
        desc='Refurbished Steelcase Avenir office benching for NYC startups and growing teams. From $595 per seat with panels and a frosted glass screen. Choose panel and trim colours. Delivered and installed.',
        h1='Refurbished Steelcase benching for NYC teams.',
        sub='Avenir. Four panel colours. From $595 per seat.',
    ),
    'rent': dict(
        file=FILES[('sc', 'rent')],
        title='Steelcase Benching Rental NYC | Rent Avenir Office Benching | Startup Furniture NYC',
        desc='Rent refurbished Steelcase Avenir office benching for your NYC startup. From $65 per seat per month, with panels and a frosted glass screen. Delivered and installed.',
        h1='Steelcase benching rental for NYC teams.',
        sub='Avenir, by the seat, by the month. From $65 per seat.',
    ),
}
ORDER = ['used', 'rent']
NAMES = {'used': 'Pre-owned', 'rent': 'Rent'}

FAQ = {
    'used': [
        ('What is Steelcase Avenir benching?', 'Avenir is a Steelcase workstation system. Worksurfaces sit on fabric-covered panels with a low centre panel and a frosted glass screen on top. Teams sit facing each other with more privacy than open benching.'),
        ('Is it new?', 'No. It is refurbished Steelcase. Ask us for more photos any time.'),
        ('What is included in the price per seat?', 'Each seat includes its worksurface, the end and centre panels and the 14 in frosted glass screen. Outlets, storage units and delivery are extra.'),
        ('Can I choose colours?', 'Yes. Panels come in off white, light grey, dark grey or blue. Trim is white or grey. The worksurface is white.'),
        ('Which centre panel height should I pick?', 'The 30 in panel keeps the room open. The 42 in panel gives more privacy. Both have a 14 in frosted glass screen on top.'),
        ('Is power included?', 'Outlets are an option: 2 outlets per seat for $70. Connecting a bench to your wall or floor box needs an electrical whip. Its price depends on the layout, so we quote it with your plan.'),
        ('Are chairs included?', 'No. The chairs in the photos are for scale. Ask us about chairs and we add them to your quote.'),
        ('Do you deliver and install?', 'Yes. Our team delivers and installs across New York City and the tristate area. Delivery is quoted separately.'),
        ('Can I rent this bench instead?', 'Yes. See the Steelcase benching rental page.'),
    ],
    'rent': [
        ('How does Steelcase benching rental work?', 'Send a quote request with the number of seats and your room size. We confirm availability and the monthly price the same business day.'),
        ('What does it cost?', 'Rental starts at $65 per seat per month. A storage unit is $12 per month. Delivery and the electrical whip are quoted separately.'),
        ('Can I choose colours?', 'Yes. Panels come in off white, light grey, dark grey or blue. Trim is white or grey. The worksurface is white.'),
        ('Can I get power outlets?', 'Yes. Ask for outlets in your quote and we price them with your layout.'),
        ('Do you deliver and install?', 'Yes. Our team delivers and installs across New York City and the tristate area.'),
        ('Can I buy instead?', 'Yes. See the refurbished Steelcase benching page and the comparison above.'),
        ('Can I rent some seats and buy others?', 'Yes. Many teams buy the seats they will keep and rent the rest.'),
    ],
}


def gallery(mode):
    imgs = [('bench-sc-hero.jpg', 'Steelcase Avenir bench with white tops, grey fabric panels and frosted glass screens'),
            ('bench-sc-storage.jpg', 'Steelcase Avenir bench with two white rolling storage units'),
            ('bench-sc-side.jpg', 'End view of a Steelcase Avenir bench showing the fabric panels'),
            ('bench-sc-clamp.jpg', 'Close-up of the frosted glass screen clamp and white trim on grey fabric panels'),
            ('bench-sc-1.jpg', 'Row of Steelcase Avenir benches installed in an office'),
            ('bench-sc-2.jpg', 'Steelcase Avenir benches installed in an open office')]
    sl = ''.join(f'<img src="img/{f}" alt="{a}" width="1600" height="1280"{" fetchpriority=\"high\"" if i == 0 else ""}>' for i, (f, a) in enumerate(imgs))
    th = ''.join(f'<button type="button" aria-label="Photo {i+1}"><img src="img/{f}" alt=""></button>' for i, (f, a) in enumerate(imgs))
    tools = '<div class="gal-tools"><div class="seg" id="posSeg" role="group" aria-label="Storage"><span class="seg-ind"></span><button type="button" data-i="0" aria-pressed="true">Bare</button><button type="button" data-i="1" aria-pressed="false">With storage</button></div></div>'
    return f'<div class="gal"><div class="gal-main">{sl}{tools}</div><div class="thumbs" role="group" aria-label="Photos">{th}</div></div>'


def swatches(gid, label, items, default):
    b = ''.join(f'<button type="button" class="sw {c}" role="radio" aria-checked="{"true" if v == default else "false"}" data-v="{v}" aria-label="{v}"></button>' for v, c in items)
    return f'<div class="sws" id="{gid}" role="radiogroup" aria-label="{label}">{b}</div>'


def panel(mode):
    used = mode == 'used'
    brand = 'Refurbished. Steelcase Avenir' if used else 'Rent. Steelcase Avenir'
    lede = 'Fabric panels, a white worksurface and a frosted glass screen. Choose your colours.'
    if used:
        price = '$625<small>per seat. Delivery and electrical whip quoted separately.</small>'
        tiles = [('42', '595'), ('48', '625'), ('60', '675')]
        sub = lambda p: f'${p}'
        dp = lambda p: p
        pedp, extra_out = '$110 each', '<button type="button" class="addon" id="outBtn" aria-pressed="false"><span class="addon-t"><b>Power outlets</b><small>2 outlets per seat. $70 per seat.</small></span><span class="sw-ind" aria-hidden="true"></span></button>'
    else:
        price = 'From $65<small>per seat, per month. Delivery and electrical whip quoted separately.</small>'
        tiles = [('42', ''), ('48', ''), ('60', '')]
        sub = lambda p: ''
        dp = lambda p: ''
        pedp, extra_out = '$12 per month each', ''
    opts = ''.join(f'<button type="button" class="opt" role="radio" aria-checked="{"true" if s == "48" else "false"}" data-v="{s}" data-price="{dp(p)}"><b>{s} in</b><span>{sub(p)}</span></button>' for s, p in tiles)
    pan = swatches('panels', 'Panel colour', [('Off white', 'offwhite'), ('Light grey', 'lightgrey'), ('Dark grey', 'darkgrey'), ('Blue', 'blue')], 'Light grey')
    trim = swatches('trims', 'Trim colour', [('White', 'white'), ('Grey', 'silver')], 'White')
    pedc = swatches('pedcols', 'Storage unit colour', [('White', 'white'), ('Grey', 'silver')], 'White')
    return f'''<div class="panel" id="panel">
  <div><p class="brand">{brand}</p><h2>Avenir Office Bench</h2><p class="lede">{lede}</p></div>
  <p class="price" id="price">{price}</p>
  <div class="grp"><div class="lab">Size per seat <span id="sizeLab">48 x 30 in</span></div>
    <div class="opts" id="sizes" role="radiogroup" aria-label="Size per seat">{opts}</div></div>
  <div class="grp"><div class="lab">Panel colour <span id="panLab">Light grey</span></div>{pan}</div>
  <div class="grp"><div class="lab">Trim colour <span id="trimLab">White</span></div>{trim}</div>
  <div class="grp"><div class="lab">Centre panel <span id="midLab">30 in panel + 14 in glass</span></div>
    <div class="opts two" id="mids" role="radiogroup" aria-label="Centre panel height">
      <button type="button" class="opt" role="radio" aria-checked="true" data-v="30"><b>30 in panel</b><span>Open feel</span></button>
      <button type="button" class="opt" role="radio" aria-checked="false" data-v="42"><b>42 in panel</b><span>More privacy</span></button>
    </div></div>
  <button type="button" class="addon" id="ped" aria-pressed="false"><span class="addon-t"><b>Rolling storage unit</b><small>Two drawers, one for every seat. {pedp}.</small></span><span class="sw-ind" aria-hidden="true"></span></button>
  <div class="grp" id="pedcolGrp" hidden><div class="lab">Storage unit colour <span id="pedLab">White</span></div>{pedc}</div>
  {extra_out}
  <div class="grp"><div class="lab">Your bench <span id="fpLab"></span></div><div class="fp" id="fp" aria-live="polite"></div></div>
  <div class="buyrow">
    <div class="qtyrow"><div><p class="mini">Seats</p><div class="qty"><button type="button" id="qMinus" aria-label="Fewer seats">&minus;</button><output id="qOut" aria-live="polite">4</output><button type="button" id="qPlus" aria-label="More seats">+</button></div></div><p class="total" id="total"></p></div>
    <div class="cta"><button type="button" class="btn btn-signal" id="addBtn" aria-pressed="false">Add to quote</button><a class="btn btn-line" id="reqBtn" href="#quote">Request quote</a></div>
  </div>
  <ul class="facts-list"><li>Refurbished Steelcase</li><li>Delivered and installed by our team</li><li>Free space plan in 24 hours</li></ul>
  <div id="panelEnd"></div>
</div>'''


def stats():
    return '''<section class="statband"><div class="wrap">
  <h2 class="big-head wide">Privacy without the cubicle.</h2>
  <p class="big-sub">Fabric panels and a frosted glass screen. Choose your colours.</p>
  <div class="stats">
    <div class="stat"><b><span data-count="30">30</span><i>in</i></b><span>Desk height</span><small>Standard from the floor</small></div>
    <div class="stat"><b><span data-count="14">14</span><i>in</i></b><span>Frosted glass screen</span><small>On top of the centre panel</small></div>
    <div class="stat"><b><span data-count="4">4</span></b><span>Panel colours</span><small>Off white, light grey, dark grey, blue</small></div>
    <div class="stat"><b><span data-count="3">3</span></b><span>Sizes</span><small>42, 48 and 60 in wide</small></div>
  </div>
</div></section>'''


def cards(mode):
    c = {
        'used': [('Add seats as you grow', 'Benches extend. Order more later and they match.'), ('Plan your layout free', 'Send your room size and headcount. We reply with a space plan in 24 hours.'), ('Delivered and installed', 'Our team brings it and sets it up.')],
        'rent': [('Rent what you need', 'Add the number of seats to your quote.'), ('Mix with seats you own', 'Buy the seats you will keep and rent the rest.'), ('Delivered and installed', 'Our team brings it and sets it up.')],
    }[mode]
    h = ''.join(f'<div><h3>{t}</h3><p>{p}</p></div>' for t, p in c)
    return f'<section class="pad"><div class="wrap"><h2 class="big-head wide">What to expect.</h2><div class="cards3">{h}</div></div></section>'


def room():
    return '<section class="wide"><div class="wrap"><h2 class="big-head wide">Ready for a real office.</h2><p class="big-sub">Illustration of Steelcase Avenir benches in a bright workspace.</p><div class="wide-frame"><img src="img/bench-sc-room.jpg" alt="Illustration of a team working at Steelcase Avenir benches with grey fabric panels and frosted glass screens" width="2400" height="1340" loading="lazy"></div></div></section>'


def compare(mode):
    rows = [
        ('Price', ['<span class="p">$595 to $675 per seat</span>', '<span class="p">From $65 per seat per month</span>']),
        ('How you pay', ['One payment', 'Monthly']),
        ('Condition', ['Refurbished Steelcase', 'Refurbished Steelcase']),
        ('Sizes', ['42, 48 and 60 in wide, 30 in deep', '42, 48 and 60 in wide, 30 in deep']),
        ('Panels', ['Off white, light grey, dark grey or blue', 'Off white, light grey, dark grey or blue']),
        ('Centre panel', ['30 in or 42 in, plus 14 in frosted glass', '30 in or 42 in, plus 14 in frosted glass']),
        ('Power', ['2 outlets per seat, $70', 'Quoted with your layout']),
        ('Storage unit', ['$110 each', '$12 per month each']),
        ('Best for', ['Seats you will keep', 'Seats that may change']),
        ('Delivery and install', ['By our team. Quoted separately.', 'By our team. Quoted separately.']),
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
  <p class="big-sub">See how price and flexibility differ for Steelcase Avenir benching.</p>
  <div class="cmp two" tabindex="0" aria-label="Compare pre-owned and rental Steelcase benching"><table><thead><tr><th scope="col"></th>{head}</tr></thead><tbody>{body}</tbody></table></div>
</div></section>'''


def specs():
    rows = [('Brand', 'Steelcase Avenir, refurbished'), ('Widths', '42, 48 and 60 in per seat'), ('Depth', '30 in per seat'), ('Desk height', '30 in from the floor'), ('Worksurface', 'White'), ('Panels', 'Fabric. Off white, light grey, dark grey or blue'), ('Trim', 'White or grey'), ('Centre panel', '30 in or 42 in, plus 14 in frosted glass screen'), ('Power', 'Optional: 2 outlets per seat'), ('Electrical whip', 'Wall or floor box to bench. Priced by layout'), ('Storage', 'Rolling storage unit, two drawers. White or grey'), ('Chairs', 'Not included. Shown for scale')]
    dl = ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in rows)
    return f'<section class="specs-sec pad"><div class="wrap"><h2 class="big-head wide">The details.</h2><dl class="spec-list">{dl}</dl></div></section>'


def faq(mode):
    d = ''.join(f'<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q, a in FAQ[mode])
    return f'<section class="faq-sec"><div class="wrap"><h2 class="big-head wide">Questions we get.</h2><div class="faq">{d}</div></div></section>'


def jsonld(mode):
    out = []
    if mode == 'used':
        out.append({'@context': 'https://schema.org', '@type': 'Product', 'name': 'Steelcase Avenir Office Bench (refurbished)', 'brand': {'@type': 'Brand', 'name': 'Steelcase'},
                    'description': 'Refurbished Steelcase Avenir office benching. White worksurface, fabric panels in off white, light grey, dark grey or blue, 14 in frosted glass screen. 42, 48 and 60 in wide, 30 in deep.',
                    'offers': {'@type': 'AggregateOffer', 'priceCurrency': 'USD', 'lowPrice': '595', 'highPrice': '675', 'offerCount': '3', 'itemCondition': 'https://schema.org/RefurbishedCondition', 'seller': {'@type': 'Organization', 'name': 'Startup Furniture NYC'}}})
    out.append({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ[mode]]})
    return ''.join(f'<script type="application/ld+json">{json.dumps(o)}</script>\n' for o in out)


def page(mode):
    p = PAGES[mode]
    nav = make_nav(PAGES[mode]['file'])
    modes_nav = ''.join(f'<a href="{PAGES[m]["file"]}"{" aria-current=\"page\"" if m == mode else ""}>{NAMES[m]}</a>' for m in ORDER)
    from_p = '$595' if mode == 'used' else '$65/mo'
    pbar = f'<div class="pbar" id="pbar"><div class="wrap"><div><b>{"Steelcase Avenir bench, refurbished" if mode == "used" else "Steelcase Avenir bench rental"}</b><span>From {from_p} per seat</span></div><a class="btn btn-signal" href="#quote">Request quote</a></div></div>'
    body = f'''<body data-mode="bench-sc-{mode}">
{nav}
{pbar}
<main id="top">
  <section class="pg-head">
    <div class="wrap">
      <h1>{p["h1"]}</h1>
      <p class="sub">{p["sub"]}</p>
      <nav class="modes-nav" aria-label="Choose Pre-owned or Rent">{modes_nav}</nav>
      {prod_nav('sc', mode)}
    </div>
  </section>
  <section class="pdp"><div class="wrap">{gallery(mode)}{panel(mode)}</div></section>
  {stats()}
  {cards(mode)}
  {room()}
  {compare(mode)}
  {specs()}
  {faq(mode)}
  {QUOTE.replace('__PAGE__', 'Steelcase benching: ' + NAMES[mode])}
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
