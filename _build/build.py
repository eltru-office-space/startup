#!/usr/bin/env python3
"""Generates the three standing desk pages from one template."""
import json, html, os

LOGO = '<img class="logo" src="img/logo-96.png" width="30" height="30" alt="">'
FAVICON = "img/favicon-64.png"

PH_SVG = '<svg viewBox="0 0 320 200" aria-hidden="true"><ellipse cx="160" cy="184" rx="110" ry="5" fill="#000" opacity=".1"/><rect x="70" y="176" width="34" height="8" rx="4" fill="#1d1d1f"/><rect x="216" y="176" width="34" height="8" rx="4" fill="#1d1d1f"/><rect x="82" y="72" width="10" height="106" rx="3" fill="#2b2b2e"/><rect x="228" y="72" width="10" height="106" rx="3" fill="#2b2b2e"/><rect x="50" y="56" width="220" height="14" rx="6" fill="#e9d2a6"/><rect x="58" y="70" width="204" height="8" rx="2" fill="#1d1d1f"/></svg>'

PAGES = {
    'new': dict(
        file='standing-desks.html',
        title='Standing Desks for NYC Offices | Startup Furniture NYC',
        desc='New dual-motor standing desks for NYC startups and growing teams. Three sizes, prices from $575. Delivered and installed. Free space plan in 24 hours.',
        h1='Standing desks for NYC startups.',
        sub='Dual motor. Memory handset. From $575.',
    ),
    'used': dict(
        file='used-standing-desks.html',
        title='Used Steelcase Standing Desks NYC | Pre-Owned Series 5 | Startup Furniture NYC',
        desc='Pre-owned Steelcase Series 5 standing desks for NYC startups and teams, from $350. Real photos, condition listed, delivered and installed by our team.',
        h1='Pre-owned Steelcase standing desks for NYC teams.',
        sub='Series 5. From $350. Delivered and installed.',
    ),
    'rent': dict(
        file='standing-desk-rental.html',
        title='Standing Desk Rental NYC | Rent Steelcase Series 5 | Startup Furniture NYC',
        desc='Rent Steelcase Series 5 standing desks for your NYC startup or growing team. Monthly pricing, delivered and installed by our team.',
        h1='Standing desk rental for NYC teams.',
        sub='Steelcase Series 5, by the month. Delivered and installed.',
    ),
}
ORDER = ['new', 'used', 'rent']
NAMES = {'new': 'New', 'used': 'Pre-owned', 'rent': 'Rent'}

FAQ = {
    'new': [
        ('How tall and short does it go?', 'The desk moves from 28.5 to 46.5 in. That suits people about 5 ft 7 in to 6 ft 1 in. Shorter people can add a footrest or keyboard tray. Use the height tool on this page to check your team.'),
        ('How much weight can it hold?', 'The weight rating is 220 lb. That covers monitors, arms, a laptop and everyday items on the desk.'),
        ('What sizes are there?', 'Three sizes: 48, 60 and 72 in wide, all 30 in deep. The top comes in Aspen, white, grey, walnut or espresso, and the legs are silver.'),
        ('Do you deliver and install?', 'Yes. Our team delivers and installs across New York City and the tristate area.'),
        ('Can I mix new desks with rented ones?', 'Yes. Many teams buy the desks they will keep and rent extra seats. Tell us your numbers and we will plan it with you.'),
        ('Can you plan my layout?', 'Yes. Ask for a free space plan and we send one within 24 hours.'),
    ],
    'used': [
        ('How do I know the condition?', 'This page shows real photos of the unit and lists its condition. Ask us for more photos any time.'),
        ('Do you deliver and install?', 'Yes. Our team delivers and installs across New York City and the tristate area.'),
        ('Can I rent this desk instead?', 'Yes. The same unit is available to rent. See the standing desk rental page.'),
        ('Can I get new desks too?', 'Yes. You can add new standing desks to the same quote.'),
    ],
    'rent': [
        ('How do I start renting?', 'Send a quote request with the number of desks you need. We confirm availability and the monthly price the same business day.'),
        ('Do you deliver and install?', 'Yes. Our team delivers and installs across New York City and the tristate area.'),
        ('Can I buy instead?', 'Yes. See the new and pre-owned standing desk pages, and the comparison above.'),
        ('Can I rent some desks and buy others?', 'Yes. Many teams buy the desks they will keep and rent extra seats.'),
    ],
}

MENU = [
    ('Standing desks', 'standing-desks.html', [('New standing desks', 'standing-desks.html'), ('Pre-owned standing desks', 'used-standing-desks.html'), ('Standing desk rental', 'standing-desk-rental.html')]),
    ('Benching', 'used-office-benching.html', [('ROW, pre-owned', 'used-office-benching.html'), ('ROW, rental', 'office-benching-rental.html'), ('Steelcase Avenir, refurbished', 'used-steelcase-benching.html'), ('Steelcase Avenir, rental', 'steelcase-benching-rental.html')]),
    ('Chairs', 'chairs.html', [('All chairs', 'chairs.html'), ('Task chairs, new', 'task-chairs.html'), ('Executive chairs, new', 'executive-chairs.html'), ('Pre-owned and rental', 'preowned-chairs.html')]),
    ('Meeting tables', 'conference-tables.html', None),
]
EMAIL = 'hello@startupfurniturenyc.com'


def make_nav(cur=None, home=False):
    """Main nav. cur = file name of the current page. home=True on the homepage."""
    cp = lambda f: ' aria-current="page"' if f == cur else ''
    pre = '' if home else 'index.html'
    items = ''
    for name, href, subs in MENU:
        if subs:
            files = [f for _, f in subs]
            top = ' aria-current="page"' if cur in files else ''
            menu = ''.join(f'<a href="{f}"{cp(f)}>{t}</a>' for t, f in subs)
            items += f'<div class="dd"><a class="dd-top" href="{href}"{top}>{name}</a><div class="dd-menu" aria-label="{name}">{menu}</div></div>\n      '
        else:
            items += f'<a href="{href}"{cp(href)}>{name}</a>\n      '
    items += f'<a href="contact.html"{cp("contact.html")}>Contact</a>'
    mark = '#top' if home else 'index.html'
    return f'''<header class="nav">
  <div class="wrap nav-in">
    <a class="mark" href="{mark}" aria-label="Startup Furniture NYC, home">{LOGO}<span>Startup Furniture<span class="nyc"> NYC</span></span></a>
    <nav class="links" id="mainLinks" aria-label="Main">
      {items}
    </nav>
    <div class="nav-cta">
      <a class="btn btn-signal btn-sm" href="{'contact.html#form' if (home or cur == 'contact.html') else '#quote'}"><span class="bl">Get a quote</span><span class="bs">Quote</span></a>
      <button type="button" class="menu-btn" id="menuBtn" aria-expanded="false" aria-controls="mainLinks" aria-label="Open menu"><span></span><span></span></button>
    </div>
  </div>
</header>'''


NAV = make_nav()
FOOT = '''<footer>
  <div class="wrap foot">
    <span>Startup Furniture NYC. Serving New York City and the tristate area.</span>
    <span class="foot-links"><a href="mailto:hello@startupfurniturenyc.com">hello@startupfurniturenyc.com</a><a href="contact.html">Contact</a><a href="privacy.html">Privacy</a></span>
  </div>
</footer>'''


def gallery(mode):
    if mode == 'new':
        imgs = [
            ('desk-a.jpg', 'PLEAT standing desk with an Aspen top and silver legs at sitting height'),
            ('desk-b.jpg', 'PLEAT standing desk with an Aspen top and silver legs raised to standing height'),
            ('desk-side.jpg', 'Side view of the standing desk showing the two-stage leg'),
            ('desk-detail.jpg', 'Close-up of the Aspen top edge and the memory handset'),
        ]
        if os.path.exists('img/pleat-room.jpg'):
            imgs.append(('pleat-room.jpg', 'Person working standing at the PLEAT desk with a laptop and monitor'))
        if os.path.exists('img/pleat-room2.jpg'):
            imgs.append(('pleat-room2.jpg', 'Person working seated at the PLEAT desk with a mesh task chair'))
        sl = ''.join(f'<img src="img/{f}" alt="{a}" width="1600" height="1280"{" fetchpriority=\"high\"" if i == 0 else ""}>' for i, (f, a) in enumerate(imgs))
        th = ''.join(f'<button type="button" aria-label="Photo {i+1}"><img src="img/{f}" alt=""></button>' for i, (f, a) in enumerate(imgs))
        tools = '<div class="gal-tools"><div class="seg" id="posSeg" role="group" aria-label="Desk height"><span class="seg-ind"></span><button type="button" data-i="0" aria-pressed="true">Sit</button><button type="button" data-i="1" aria-pressed="false">Stand</button></div></div>'
        cap = ''
        return f'<div class="gal"><div class="gal-main">{sl}{tools}</div><div class="thumbs" role="group" aria-label="Photos">{th}</div>{cap}</div>'
    imgs = [
        ('steelcase-sit.jpg', 'Steelcase Series 5 standing desk at sitting height'),
        ('steelcase-stand.jpg', 'Steelcase Series 5 standing desk raised to standing height'),
        ('steelcase-34.jpg', 'Three-quarter view of the Steelcase Series 5 desk with white top and silver frame'),
        ('steelcase-leg.jpg', 'Close-up of the silver leg and foot'),
        ('steelcase-handset.jpg', 'Up and down handset under the desk top'),
    ]
    sl = ''.join(f'<img src="img/{f}" alt="{a}" width="1600" height="1280"{" fetchpriority=\"high\"" if i == 0 else ""}>' for i, (f, a) in enumerate(imgs))
    th = ''.join(f'<button type="button" aria-label="Photo {i+1}"><img src="img/{f}" alt=""></button>' for i, (f, a) in enumerate(imgs))
    tools = '<div class="gal-tools"><div class="seg" id="posSeg" role="group" aria-label="Desk height"><span class="seg-ind"></span><button type="button" data-i="0" aria-pressed="true">Sit</button><button type="button" data-i="1" aria-pressed="false">Stand</button></div></div>'
    cap = ''
    return f'<div class="gal"><div class="gal-main">{sl}{tools}</div><div class="thumbs" role="group" aria-label="Photos">{th}</div>{cap}</div>'


def panel(mode):
    if mode == 'new':
        return '''<div class="panel" id="panel">
  <div><p class="brand">PLEAT</p><h2>Standing Desk</h2><p class="lede">Two motors, a memory handset and three sizes.</p></div>
  <p class="price" id="price">$600<small>per desk. Delivery quoted separately.</small></p>
  <div class="grp"><div class="lab">Size <span id="sizeLab">60 x 30 in</span></div>
    <div class="opts" id="sizes" role="radiogroup" aria-label="Size">
      <button type="button" class="opt" role="radio" aria-checked="false" data-v="48" data-price="575"><b>48 in</b><span>$575</span></button>
      <button type="button" class="opt" role="radio" aria-checked="true" data-v="60" data-price="600"><b>60 in</b><span>$600</span></button>
      <button type="button" class="opt" role="radio" aria-checked="false" data-v="72" data-price="625"><b>72 in</b><span>$625</span></button>
    </div></div>
  <div class="grp"><div class="lab">Top <span id="topLab">Aspen</span></div>
    <div class="sws" id="tops" role="radiogroup" aria-label="Top color">
      <button type="button" class="sw" role="radio" aria-checked="true" aria-label="Aspen" title="Aspen" data-v="Aspen" data-img="img/desk-a.jpg" style="background:linear-gradient(135deg,#dcb987,#c49a63)"></button>
      <button type="button" class="sw" role="radio" aria-checked="false" aria-label="White" title="White" data-v="White" data-img="img/desk-white.jpg" style="background:#f0eee8"></button>
      <button type="button" class="sw" role="radio" aria-checked="false" aria-label="Grey" title="Grey" data-v="Grey" data-img="img/desk-grey.jpg" style="background:#8b8986"></button>
      <button type="button" class="sw" role="radio" aria-checked="false" aria-label="Walnut" title="Walnut" data-v="Walnut" data-img="img/desk-walnut.jpg" style="background:linear-gradient(135deg,#9a6a45,#7d5232)"></button>
      <button type="button" class="sw" role="radio" aria-checked="false" aria-label="Espresso" title="Espresso" data-v="Espresso" data-img="img/desk-espresso.jpg" style="background:linear-gradient(135deg,#55392f,#3d2822)"></button>
    </div></div>
  <div class="buyrow">
    <div class="qtyrow"><div class="qty"><button type="button" id="qMinus" aria-label="Fewer desks">&minus;</button><output id="qOut" aria-live="polite">1</output><button type="button" id="qPlus" aria-label="More desks">+</button></div><p class="total" id="total"></p></div>
    <div class="cta"><button type="button" class="btn btn-signal" id="addBtn" aria-pressed="false">Add to quote</button><a class="btn btn-line" id="reqBtn" href="#quote">Request quote</a></div>
  </div>
  <ul class="facts-list"><li>Delivered and installed by our team</li><li>Free space plan in 24 hours</li><li>We reply the same business day</li></ul>
  <div id="panelEnd"></div>
</div>'''
    brand = 'Pre-owned. Steelcase' if mode == 'used' else 'Rent. Steelcase'
    lede = 'Like new, in white with a silver frame. Real photos of the actual desk.' if mode == 'used' else 'The same like-new Series 5 desk, rented by the month. White top, silver frame.'
    if mode == 'used':
        price = '$375<small>per desk. Delivery quoted separately.</small>'
        tiles = [('48', '350'), ('60', '375'), ('72', '395')]
        sub = lambda p: f'${p}'
        dp = lambda p: p
    else:
        price = 'From $30<small>per month. Conditions apply. Delivery quoted separately.</small>'
        tiles = [('48', ''), ('60', ''), ('72', '')]
        sub = lambda p: ''
        dp = lambda p: ''
    opts = ''.join(f'<button type="button" class="opt" role="radio" aria-checked="{"true" if s == "60" else "false"}" data-v="{s}" data-price="{dp(p)}"><b>{s} in</b><span>{sub(p)}</span></button>' for s, p in tiles)
    total = '<p class="total" id="total"></p>' if mode == 'used' else ''
    return f'''<div class="panel" id="panel">
  <div><p class="brand">{brand}</p><h2>Series 5 Standing Desk</h2><p class="lede">{lede}</p></div>
  <p class="price" id="price">{price}</p>
  <div class="grp"><div class="lab">Size <span id="sizeLab">60 x 30 in</span></div>
    <div class="opts" id="sizes" role="radiogroup" aria-label="Size">{opts}</div></div>
  <div class="grp"><div class="lab">Finish <span>White top, silver frame</span></div></div>
  <ul class="facts-list"><li>Height range 25.5 to 52 in</li><li>Condition: Like new</li></ul>
  <div class="buyrow">
    <div class="qtyrow"><div class="qty"><button type="button" id="qMinus" aria-label="Fewer desks">&minus;</button><output id="qOut" aria-live="polite">1</output><button type="button" id="qPlus" aria-label="More desks">+</button></div>{total}</div>
    <div class="cta"><button type="button" class="btn btn-signal" id="addBtn" aria-pressed="false">Add to quote</button><a class="btn btn-line" id="reqBtn" href="#quote">Request quote</a></div>
  </div>
  <ul class="facts-list"><li>Delivered and installed by our team</li><li>Free space plan in 24 hours</li><li>We reply the same business day</li></ul>
  <div id="panelEnd"></div>
</div>'''


def compare(mode):
    rows = [
        ('Price', ['<span class="p">$575 to $625 per desk</span>', '<span class="p">$350 to $395 per desk</span>', '<span class="p">From $30 per month. Conditions apply.</span>']),
        ('How you pay', ['One payment', 'One payment', 'Monthly']),
        ('Condition', ['Brand new', 'Steelcase Series 5, like new', 'Steelcase Series 5, like new']),
        ('Height range', ['28.5 to 46.5 in', '25.5 to 52 in', '25.5 to 52 in']),
        ('Handset', ['Programmable memory', 'Up and down buttons', 'Up and down buttons']),
        ('Weight rating', ['220 lb', '195 lb, including the top', '195 lb, including the top']),
        ('Choice', ['3 sizes, 5 top colors, silver legs', '3 sizes, white top, silver frame', '3 sizes, white top, silver frame']),
        ('Best for', ['Desks you will keep for years', 'Stretching the budget', 'Seats that may change']),
        ('Delivery and install', ['By our team', 'By our team', 'By our team']),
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
  <h2 class="big-head wide">Compare new, pre-owned and rental.</h2>
  <p class="big-sub">See how price, condition and flexibility differ.</p>
  <div class="cmp" tabindex="0" aria-label="Compare new, pre-owned and rental standing desks"><table><thead><tr><th scope="col"></th>{head}</tr></thead><tbody>{body}</tbody></table></div>
</div></section>'''


def stats_or_cards(mode):
    if mode == 'new':
        return '''<section class="statband"><div class="wrap">
  <h2 class="big-head wide">Built to move all day.</h2>
  <p class="big-sub">Two motors lift it smoothly. A memory handset returns you to your heights in one press.</p>
  <div class="stats">
    <div class="stat"><b><span data-count="2">2</span></b><span>Motors</span><small>Two-stage legs</small></div>
    <div class="stat"><b><span data-count="28.5">28.5</span><i>in</i></b><span>Lowest</span><small>For sitting</small></div>
    <div class="stat"><b><span data-count="46.5">46.5</span><i>in</i></b><span>Highest</span><small>For standing</small></div>
    <div class="stat"><b><span data-count="220">220</span><i>lb</i></b><span>Weight rating</span><small>Monitors, laptop and more</small></div>
  </div>
</div></section>'''+('''
<section class="wide"><div class="wrap">
  <h2 class="big-head wide">The same desk across the whole room.</h2>
  <p class="big-sub">Order one or fifty. Your team looks and works as one.</p>
  <div class="wide-frame"><img src="img/pleat-team.jpg" alt="Three PLEAT desks in a bright open office, two raised and one lowered" width="2400" height="1340" loading="lazy"></div>
</div></section>''' if os.path.exists('img/pleat-team.jpg') else '')
    band = f'''<section class="statband"><div class="wrap">
  <h2 class="big-head wide">Built to move all day.</h2>
  <p class="big-sub">{"Like new and ready for work. Lifts smoothly from sitting to standing." if mode == "used" else "The same like-new desk, rented by the month. Lifts smoothly from sitting to standing."}</p>
  <div class="stats">
    <div class="stat"><b><span data-count="25.5">25.5</span><i>in</i></b><span>Lowest</span><small>For sitting</small></div>
    <div class="stat"><b><span data-count="52">52</span><i>in</i></b><span>Highest</span><small>For standing</small></div>
    <div class="stat"><b><span data-count="26.5">26.5</span><i>in</i></b><span>Of travel</span><small>Fits short and tall users</small></div>
    <div class="stat"><b><span data-count="195">195</span><i>lb</i></b><span>Weight rating</span><small>Including the top</small></div>
  </div>
</div></section>'''
    room = '<section class="wide"><div class="wrap"><h2 class="big-head wide">Ready for a real office.</h2><p class="big-sub">Illustration of Series 5 desks in a bright workspace.</p><div class="wide-frame"><img src="img/steelcase-room.jpg" alt="Illustration of a bright office with white-top standing desks" width="2400" height="1340" loading="lazy"></div></div></section>'
    cards = {
        'used': [('See the real desk', 'Photos on this page show the actual desk. Condition: like new.'), ('Quick reply', 'Send a quote request and we reply the same business day.'), ('Delivered and installed', 'Our team brings it and sets it up.')],
        'rent': [('Rent what you need', 'Add the number of desks you need to your quote.'), ('Mix with desks you own', 'Buy the desks you will keep and rent the rest.'), ('Delivered and installed', 'Our team brings it and sets it up.')],
    }[mode]
    c = ''.join(f'<div><h3>{t}</h3><p>{p}</p></div>' for t, p in cards)
    return band + f'<section class="pad"><div class="wrap"><h2 class="big-head wide">What to expect.</h2><div class="cards3">{c}</div></div></section>' + room


def fit_section():
    return '''<section class="fit-sec grey-band"><div class="wrap"><div class="helper" id="planner">
  <div><h2>How many desks do you need?</h2><p>Pick a number. We show what new desks cost, and how to cover seats that might change.</p></div>
  <div class="hgt">
    <div class="ctl"><label for="pDesks">Desks you need <b id="pDesksOut">12</b></label><input id="pDesks" type="range" min="1" max="100" value="12"></div>
    <div class="ctl"><label for="pFlex">Seats that might change <b id="pFlexOut">0</b></label><input id="pFlex" type="range" min="0" max="12" value="0"><p class="hint">New hires, moves or a project that ends. Pre-owned or rental suits these.</p></div>
    <div class="result" aria-live="polite"><p class="big"><span id="rTotal">12</span><small>desks</small></p><p id="rCost"></p><p id="rFlex"></p><button type="button" class="btn btn-signal" id="rAdd">Add desks to quote</button></div>
  </div>
</div></div></section>'''


def specs(mode):
    if mode == 'new':
        rows = [('Frame', 'Two-stage legs, two motors'), ('Height range', '28.5 to 46.5 in, with top'), ('Weight rating', '220 lb'), ('Handset', 'Programmable memory'), ('Widths', '48, 60 and 72 in'), ('Depth', '30 in'), ('Top and legs', 'Aspen, white, grey, walnut or espresso top, silver legs'), ('Feet', 'Adjustable glides')]
    else:
        rows = [('Model', 'Steelcase Series 5, electric height-adjustable'), ('Height range', '25.5 to 52 in'), ('Weight rating', '195 lb, including the top'), ('Widths', '48, 60 and 72 in'), ('Depth', '30 in'), ('Handset', 'Up and down buttons'), ('Finish', 'White top, silver frame'), ('Condition', 'Like new')]
    dl = ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in rows)
    return f'<section class="specs-sec pad"><div class="wrap"><h2 class="big-head wide">The details.</h2><dl class="spec-list">{dl}</dl></div></section>'


def faq(mode):
    d = ''.join(f'<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q, a in FAQ[mode])
    return f'<section class="faq-sec"><div class="wrap"><h2 class="big-head wide">Questions we get.</h2><div class="faq">{d}</div></div></section>'


QUOTE = '''<section class="section grey-band" id="quote"><div class="wrap">
  <h2 class="big-head">Get your desk quote.</h2>
  <p class="big-sub">We reply the same business day.</p>
  <div class="quote-grid">
    <div class="side">
      <div class="box list"><h3>Your quote list</h3><ul id="items"></ul><p class="empty" id="itemsEmpty">Nothing added yet. Add desks above, or just tell us what you need.</p></div>
      <div class="box"><h3>Prefer email?</h3><ul class="reach"><li><a href="mailto:hello@startupfurniturenyc.com">Email <span>hello@startupfurniturenyc.com</span></a></li><li><a href="contact.html">Contact page <span>Free space plan</span></a></li></ul></div>
    </div>
    <form id="quoteForm" name="standing-desk-quote" method="POST" data-netlify="true" netlify-honeypot="bot-field">
      <input type="hidden" name="form-name" value="standing-desk-quote">
      <p class="sr"><label>Leave this empty <input name="bot-field"></label></p>
      <div class="row2"><div class="f"><label for="company">Company</label><input id="company" name="company" type="text" autocomplete="organization" required></div><div class="f"><label for="name">Your name</label><input id="name" name="name" type="text" autocomplete="name" required></div></div>
      <div class="row2"><div class="f"><label for="email">Work email</label><input id="email" name="email" type="email" autocomplete="email" required></div><div class="f"><label for="phone">Phone</label><input id="phone" name="phone" type="tel" autocomplete="tel"></div></div>
      <div class="row2"><div class="f"><label for="headcount">Team size</label><input id="headcount" name="headcount" type="number" min="1" inputmode="numeric" placeholder="25"></div><div class="f"><label for="needed">Needed by</label><input id="needed" name="needed_by" type="date"></div></div>
      <div class="f"><label for="notes">Anything else</label><textarea id="notes" name="notes" placeholder="Address, floor, how many people, tallest and shortest height, special requests"></textarea></div>
      <input type="hidden" name="items" id="itemsField">
      <input type="hidden" name="page" value="__PAGE__">
      <input type="hidden" name="lead_source" value="Startup Furniture NYC">
      <button class="btn btn-signal" type="submit">Send my quote request</button>
      <p class="status" id="status" role="status"></p>
    </form>
  </div>
</div></section>'''


def jsonld(mode):
    out = []
    if mode == 'new':
        out.append({'@context': 'https://schema.org', '@type': 'Product', 'name': 'PLEAT Standing Desk', 'brand': {'@type': 'Brand', 'name': 'PLEAT'},
                    'description': 'Dual-motor sit-stand desk. Height range 28.5 to 46.5 in, 220 lb weight rating, programmable memory handset. 48, 60 and 72 in wide, 30 in deep.',
                    'offers': {'@type': 'AggregateOffer', 'priceCurrency': 'USD', 'lowPrice': '575', 'highPrice': '625', 'offerCount': '3', 'seller': {'@type': 'Organization', 'name': 'Startup Furniture NYC'}}})
    if mode == 'used':
        out.append({'@context': 'https://schema.org', '@type': 'Product', 'name': 'Steelcase Series 5 Standing Desk (pre-owned)', 'brand': {'@type': 'Brand', 'name': 'Steelcase'},
                    'description': 'Pre-owned Steelcase Series 5 electric height-adjustable desk. Height range 25.5 to 52 in. 48, 60 and 72 in wide, 30 in deep.',
                    'offers': {'@type': 'AggregateOffer', 'priceCurrency': 'USD', 'lowPrice': '350', 'highPrice': '395', 'offerCount': '3', 'itemCondition': 'https://schema.org/UsedCondition', 'seller': {'@type': 'Organization', 'name': 'Startup Furniture NYC'}}})
    out.append({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ[mode]]})
    return ''.join(f'<script type="application/ld+json">{json.dumps(o)}</script>\n' for o in out)


def page(mode):
    p = PAGES[mode]
    modes_nav = ''.join(f'<a href="{PAGES[m]["file"]}"{" aria-current=\"page\"" if m == mode else ""}>{NAMES[m]}</a>' for m in ORDER)
    price_from = {'new': '$575', 'used': '$350', 'rent': '$30/mo'}.get(mode, '')
    pbar = f'<div class="pbar" id="pbar"><div class="wrap"><div><b>{"PLEAT Standing Desk" if mode == "new" else ("Steelcase Series 5, pre-owned" if mode == "used" else "Steelcase Series 5 rental")}</b><span>{"From " + price_from if price_from else ""}</span></div><a class="btn btn-signal" href="#quote">Request quote</a></div></div>'
    nav = make_nav(p['file'])
    body = f'''<body data-mode="{mode}">
{nav}
{pbar}
<main id="top">
  <section class="pg-head">
    <div class="wrap">
      <h1>{p["h1"]}</h1>
      <p class="sub">{p["sub"]}</p>
      <nav class="modes-nav" aria-label="Choose New, Pre-owned or Rent">{modes_nav}</nav>
    </div>
  </section>
  <section class="pdp"><div class="wrap">{gallery(mode)}{panel(mode)}</div></section>
  {stats_or_cards(mode)}
  {compare(mode)}
  {fit_section() if mode == 'new' else ''}
  {specs(mode)}
  {faq(mode)}
  {QUOTE.replace('__PAGE__', 'Standing desks: ' + NAMES[mode])}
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


def patch_index():
    """Keep the homepage nav in step with the shared menu."""
    import re
    s = open('index.html').read()
    s = re.sub(r'<header class="nav">.*?</header>', lambda m: make_nav(None, home=True), s, count=1, flags=re.S)
    s = re.sub(r'<footer>.*?</footer>', lambda m: FOOT, s, count=1, flags=re.S)
    open('index.html', 'w').write(s)
    print('patched index.html nav')


if __name__ == '__main__':
    for m in ORDER:
        open(PAGES[m]['file'], 'w').write(page(m))
        print('wrote', PAGES[m]['file'])
    patch_index()
