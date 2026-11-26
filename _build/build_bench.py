#!/usr/bin/env python3
"""Generates the office benching pages (pre-owned and rental) from one template."""
import json, html
from build import NAV, make_nav, FOOT, QUOTE, FAVICON

NAME = 'ROW'
PAGES = {
    'used': dict(
        file='used-office-benching.html',
        title='Used Office Benching NYC | Pre-Owned Benching Desks | Startup Furniture NYC',
        desc='Pre-owned office benching for NYC startups and growing teams. Two-sided or one-sided benches from $395 per seat, built-in power, frosted glass screens. Delivered and installed.',
        h1='Pre-owned office benching for NYC teams.',
        sub='Built-in power. Frosted glass screens. From $395 per seat.',
    ),
    'rent': dict(
        file='office-benching-rental.html',
        title='Office Benching Rental NYC | Rent Benching Desks | Startup Furniture NYC',
        desc='Rent office benching furniture for your NYC startup or growing team. From $35 per seat per month, with built-in power. Delivered and installed by our team.',
        h1='Office benching rental for NYC teams.',
        sub='Rent by the seat, by the month. From $35 per seat.',
    ),
}
ORDER = ['used', 'rent']
NAMES = {'used': 'Pre-owned', 'rent': 'Rent'}

FAQ = {
    'used': [
        ('What is office benching?', 'Benching is a row of desks that share a frame, with no tall partitions. People sit side by side or face each other. It fits more seats in a room than cubicles and is easy to add to.'),
        ('Can I get one-sided or two-sided benches?', 'Yes. Two-sided benches seat people facing each other. One-sided benches put everyone in a row. Tell us your room and headcount and we plan the layout.'),
        ('Is power included?', 'Each desk has a built-in power strip with 2 outlets under the desk. Connecting a bench to your wall or floor box needs an electrical whip. Its price depends on the layout, so we quote it with your plan.'),
        ('What about privacy and storage?', 'A frosted glass screen, 15 in high, sits between the facing desks. A two-drawer rolling storage unit is $110 per seat.'),
        ('Do you deliver and install?', 'Yes. Our team delivers and installs across New York City and the tristate area. Delivery is quoted separately.'),
        ('Can I rent this bench instead?', 'Yes. The same bench is available to rent by the seat. See the office benching rental page.'),
    ],
    'rent': [
        ('How does benching rental work?', 'Send a quote request with the number of seats and your room size. We confirm availability and the monthly price the same business day.'),
        ('What does it cost?', 'Rental starts at $35 per seat per month. A two-drawer rolling storage unit is $12 per month. Delivery and the electrical whip are quoted separately.'),
        ('Is power included?', 'Each desk has a built-in power strip with 2 outlets under the desk. Connecting a bench to your wall or floor box needs an electrical whip, quoted with your layout.'),
        ('Do you deliver and install?', 'Yes. Our team delivers and installs across New York City and the tristate area.'),
        ('Can I buy instead?', 'Yes. See the pre-owned benching page and the comparison above.'),
        ('Can I rent some seats and buy others?', 'Yes. Many teams buy the seats they will keep and rent the rest.'),
    ],
}


FILES = {('row', 'used'): 'used-office-benching.html', ('row', 'rent'): 'office-benching-rental.html',
         ('sc', 'used'): 'used-steelcase-benching.html', ('sc', 'rent'): 'steelcase-benching-rental.html'}
FROM = {('row', 'used'): 'from $395', ('row', 'rent'): 'from $35/mo', ('sc', 'used'): 'from $595', ('sc', 'rent'): 'from $65/mo'}


def prod_nav(cur, mode):
    names = {'row': 'ROW', 'sc': 'Steelcase Avenir'}
    a = ''.join(f'<a href="{FILES[(p, mode)]}"{" aria-current=\"page\"" if p == cur else ""}>{names[p]}<small>{FROM[(p, mode)]}</small></a>' for p in ('row', 'sc'))
    return f'<div class="prod-nav" aria-label="Choose a bench"><span>Choose a bench</span>{a}</div>'


def gallery(mode):
    imgs = [('bench-storage.jpg', 'ROW office bench with white top, frosted glass screens and two white rolling storage units'),
            ('bench-bare.jpg', 'ROW two-person office bench with white top, frosted glass screens and grey steel legs')]
    sl = ''.join(f'<img src="img/{f}" alt="{a}" width="1600" height="1280"{" fetchpriority=\"high\"" if i == 0 else ""}>' for i, (f, a) in enumerate(imgs))
    th = ''.join(f'<button type="button" aria-label="Photo {i+1}"><img src="img/{f}" alt=""></button>' for i, (f, a) in enumerate(imgs))
    tools = '<div class="gal-tools"><div class="seg" id="posSeg" role="group" aria-label="Storage"><span class="seg-ind"></span><button type="button" data-i="0" aria-pressed="true">With storage</button><button type="button" data-i="1" aria-pressed="false">Bare</button></div></div>'
    cap = ''
    return f'<div class="gal"><div class="gal-main">{sl}{tools}</div><div class="thumbs" role="group" aria-label="Photos">{th}</div>{cap}</div>'


def panel(mode):
    used = mode == 'used'
    brand = 'Pre-owned. ' + NAME if used else 'Rent. ' + NAME
    lede = 'A two-person bench with built-in power, a frosted glass screen and optional storage.' if used else 'The same bench, rented by the seat. Built-in power, frosted glass screen, optional storage.'
    if used:
        price = '$445<small>per seat. Delivery and electrical whip quoted separately.</small>'
        tiles = [('48', '395'), ('60', '445'), ('72', '495')]
        sub = lambda p: f'${p}'
        dp = lambda p: p
        pedp = '$110 each'
    else:
        price = 'From $35<small>per seat, per month. Delivery and electrical whip quoted separately.</small>'
        tiles = [('48', ''), ('60', ''), ('72', '')]
        sub = lambda p: ''
        dp = lambda p: ''
        pedp = '$12 per month each'
    opts = ''.join(f'<button type="button" class="opt" role="radio" aria-checked="{"true" if s == "60" else "false"}" data-v="{s}" data-price="{dp(p)}"><b>{s} in</b><span>{sub(p)}</span></button>' for s, p in tiles)
    return f'''<div class="panel" id="panel">
  <div><p class="brand">{brand}</p><h2>Office Bench</h2><p class="lede">{lede}</p></div>
  <p class="price" id="price">{price}</p>
  <div class="grp"><div class="lab">Size per seat <span id="sizeLab">60 x 30 in</span></div>
    <div class="opts" id="sizes" role="radiogroup" aria-label="Size per seat">{opts}</div></div>
  <div class="grp"><div class="lab">Layout <span id="layLab">Two-sided</span></div>
    <div class="opts two" id="layout" role="radiogroup" aria-label="Layout">
      <button type="button" class="opt" role="radio" aria-checked="true" data-v="Two-sided"><b>Two-sided</b><span>Facing each other</span></button>
      <button type="button" class="opt" role="radio" aria-checked="false" data-v="One-sided"><b>One-sided</b><span>In a row</span></button>
    </div></div>
  <button type="button" class="addon" id="ped" aria-pressed="false"><span class="addon-t"><b>Rolling storage unit</b><small>Two drawers, one for every seat. {pedp}.</small></span><span class="sw-ind" aria-hidden="true"></span></button>
  <div class="grp"><div class="lab">Your bench <span id="fpLab"></span></div><div class="fp" id="fp" aria-live="polite"></div></div>
  <div class="buyrow">
    <div class="qtyrow"><div><p class="mini">Seats</p><div class="qty"><button type="button" id="qMinus" aria-label="Fewer seats">&minus;</button><output id="qOut" aria-live="polite">2</output><button type="button" id="qPlus" aria-label="More seats">+</button></div></div><p class="total" id="total"></p></div>
    <div class="cta"><button type="button" class="btn btn-signal" id="addBtn" aria-pressed="false">Add to quote</button><a class="btn btn-line" id="reqBtn" href="#quote">Request quote</a></div>
  </div>
  <ul class="facts-list"><li>Condition: pre-owned, minor scratches</li><li>2 outlets under every desk</li><li>Delivered and installed by our team</li><li>Free space plan in 24 hours</li></ul>
  <div id="panelEnd"></div>
</div>'''


def stats():
    return '''<section class="statband"><div class="wrap">
  <h2 class="big-head wide">Built for a shared room.</h2>
  <p class="big-sub">People face each other across a frosted glass screen. Power is already there.</p>
  <div class="stats">
    <div class="stat"><b><span data-count="30">30</span><i>in</i></b><span>Desk height</span><small>Standard from the floor</small></div>
    <div class="stat"><b><span data-count="15">15</span><i>in</i></b><span>Frosted glass screen</span><small>Privacy without walls</small></div>
    <div class="stat"><b><span data-count="2">2</span></b><span>Outlets per desk</span><small>Built in, under the desk</small></div>
    <div class="stat"><b><span data-count="3">3</span></b><span>Sizes</span><small>48, 60 and 72 in wide</small></div>
  </div>
</div></section>'''


def cards(mode):
    c = {
        'used': [('Add seats as you grow', 'Benches extend in pairs. Order more later and they match.'), ('Plan your layout free', 'Send your room size and headcount. We reply with a space plan in 24 hours.'), ('Delivered and installed', 'Our team brings it and sets it up.')],
        'rent': [('Rent what you need', 'Add the number of seats to your quote.'), ('Mix with seats you own', 'Buy the seats you will keep and rent the rest.'), ('Delivered and installed', 'Our team brings it and sets it up.')],
    }[mode]
    h = ''.join(f'<div><h3>{t}</h3><p>{p}</p></div>' for t, p in c)
    return f'<section class="pad"><div class="wrap"><h2 class="big-head wide">What to expect.</h2><div class="cards3">{h}</div></div></section>'


def room():
    return '<section class="wide"><div class="wrap"><h2 class="big-head wide">Ready for a real office.</h2><p class="big-sub">Illustration of ROW benches in a bright workspace.</p><div class="wide-frame"><img src="img/bench-room.jpg" alt="Illustration of a team working at white office benches with frosted glass screens" width="2400" height="1340" loading="lazy"></div></div></section>'


def compare(mode):
    rows = [
        ('Price', ['<span class="p">$395 to $495 per seat</span>', '<span class="p">From $35 per seat per month</span>']),
        ('How you pay', ['One payment', 'Monthly']),
        ('Condition', ['Pre-owned. Minor scratches, barely noticeable.', 'Pre-owned. Minor scratches, barely noticeable.']),
        ('Sizes', ['48, 60 and 72 in wide, 30 in deep', '48, 60 and 72 in wide, 30 in deep']),
        ('Layout', ['One-sided or two-sided', 'One-sided or two-sided']),
        ('Screen', ['Frosted glass, 15 in high', 'Frosted glass, 15 in high']),
        ('Power', ['2 outlets under each desk', '2 outlets under each desk']),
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
  <h2 class="big-head wide">Compare pre-owned and rental benching.</h2>
  <p class="big-sub">See how price and flexibility differ. New benching is coming soon.</p>
  <div class="cmp two" tabindex="0" aria-label="Compare pre-owned and rental office benching"><table><thead><tr><th scope="col"></th>{head}</tr></thead><tbody>{body}</tbody></table></div>
</div></section>'''


def specs():
    rows = [('Type', 'Two-person bench, one-sided or two-sided'), ('Widths', '48, 60 and 72 in per seat'), ('Depth', '30 in per seat'), ('Desk height', '30 in from the floor'), ('Top', 'White'), ('Condition', 'Pre-owned. Minor scratches, barely noticeable'), ('Frame', 'Grey steel legs'), ('Screen', 'Frosted glass, 15 in high'), ('Power', '2 outlets under each desk'), ('Electrical whip', 'Wall or floor box to bench. Priced by layout'), ('Storage', 'Rolling storage unit, two drawers, no handles, with a lock. One per seat')]
    dl = ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in rows)
    return f'<section class="specs-sec pad"><div class="wrap"><h2 class="big-head wide">The details.</h2><dl class="spec-list">{dl}</dl></div></section>'


def faq(mode):
    d = ''.join(f'<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q, a in FAQ[mode])
    return f'<section class="faq-sec"><div class="wrap"><h2 class="big-head wide">Questions we get.</h2><div class="faq">{d}</div></div></section>'


def jsonld(mode):
    out = []
    if mode == 'used':
        out.append({'@context': 'https://schema.org', '@type': 'Product', 'name': 'ROW Office Bench (pre-owned)',
                    'description': 'Pre-owned two-person office benching. White top, grey steel legs, 15 in frosted glass screen, 2 built-in outlets under each desk. 48, 60 and 72 in wide, 30 in deep.',
                    'offers': {'@type': 'AggregateOffer', 'priceCurrency': 'USD', 'lowPrice': '395', 'highPrice': '495', 'offerCount': '3', 'itemCondition': 'https://schema.org/UsedCondition', 'seller': {'@type': 'Organization', 'name': 'Startup Furniture NYC'}}})
    out.append({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ[mode]]})
    return ''.join(f'<script type="application/ld+json">{json.dumps(o)}</script>\n' for o in out)


def page(mode):
    p = PAGES[mode]
    nav = make_nav(PAGES[mode]['file'])
    modes_nav = ''.join(f'<a href="{PAGES[m]["file"]}"{" aria-current=\"page\"" if m == mode else ""}>{NAMES[m]}</a>' for m in ORDER)
    from_p = '$395' if mode == 'used' else '$35/mo'
    pbar = f'<div class="pbar" id="pbar"><div class="wrap"><div><b>{"ROW office bench, pre-owned" if mode == "used" else "ROW office bench rental"}</b><span>From {from_p} per seat</span></div><a class="btn btn-signal" href="#quote">Request quote</a></div></div>'
    body = f'''<body data-mode="bench-{mode}">
{nav}
{pbar}
<main id="top">
  <section class="pg-head">
    <div class="wrap">
      <h1>{p["h1"]}</h1>
      <p class="sub">{p["sub"]}</p>
      <nav class="modes-nav" aria-label="Choose Pre-owned or Rent">{modes_nav}</nav>
      {prod_nav('row', mode)}
    </div>
  </section>
  <section class="pdp"><div class="wrap">{gallery(mode)}{panel(mode)}</div></section>
  {stats()}
  {cards(mode)}
  {room()}
  {compare(mode)}
  {specs()}
  {faq(mode)}
  {QUOTE.replace('__PAGE__', 'Office benching: ' + NAMES[mode])}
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
