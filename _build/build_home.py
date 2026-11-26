import re
from build import make_nav, FOOT
old = open('/home/claude/render/index.old.html').read()

def sec(pat):
    m = re.search(pat, old, re.S)
    return m.group(0)

head = old[:old.index('<header class="nav">')]
head = re.sub(r'<link rel="icon"[^>]*>', '<link rel="icon" type="image/png" href="img/favicon-64.png">\n<link rel="apple-touch-icon" href="img/apple-touch-icon.png">\n<meta property="og:image" content="https://startupfurniturenyc.com/img/og.png">\n<meta name="theme-color" content="#F5B800">', head, count=1)
head = head.replace('<title>Startup Furniture NYC</title>', '<title>Startup Furniture NYC | Office furniture for NYC startups</title>')
stage = sec(r'<section class="stage".*?</section>')
teams = sec(r'<section class="section band-grey" id="teams">.*?</section>').replace('href="#quote"', 'href="contact.html#form"')
plan = sec(r'<section class="section band-dark" id="plan">.*?</section>').replace('href="#quote"', 'href="contact.html#form"')
plan = plan.replace('\n        <li><b>1</b> credenza</li>', '')
plan = plan.replace('href="contact.html#form" data-need="Free space plan"', 'href="contact.html?need=Free%20space%20plan#form"').replace('href="contact.html#form" data-need="Measure my space"', 'href="contact.html?need=Measure%20my%20space#form"')
import urllib.parse
teams = re.sub(r'href="contact.html#form" data-audience="([^"]+)"', lambda m: 'href="contact.html?need=Free%20space%20plan&amp;audience=' + urllib.parse.quote(m.group(1)) + '#form"', teams)
ways = sec(r'<section class="section" id="ways">.*?</section>')
ways = re.sub(r'href="#quote" data-interest="(\w[\w-]*)"', lambda m: 'href="contact.html?interest=%s#form"' % m.group(1), ways)
ways = re.sub(r'(<img src="img/tile[^>]*>)', lambda m: '<div class="wimg">' + m.group(1) + '</div>', ways)
how = sec(r'<section class="section band-grey" id="how">.*?</section>')

hero = sec(r'<section class="hero">.*?</section>')
m0 = hero.index('<div class="modes">'); m1 = hero.index('<div class="facts">')
modes = hero[m0:m1]
modes = re.sub(r'<a class="mode rv"[^>]*>', '<article class="mode rv"><i class="sheen" aria-hidden="true"></i>', modes)
modes = modes.replace('</a>', '</article>')
modes = re.sub(r'<span class="go">[^<]*</span>', '', modes)
modes = modes + '\n      <div class="mpills" role="tablist" aria-label="Buy new, pre-owned or rent"><button type="button" role="tab" aria-selected="true">New</button><button type="button" role="tab" aria-selected="false">Pre-owned</button><button type="button" role="tab" aria-selected="false">Rental</button></div>\n      '
hero = hero[:m0] + modes + hero[m1:]
hero = hero.replace('Sit-stand desks and open benching. Buy new, buy pre-owned, or rent.', 'Designed for startups.')
hero = hero.replace('href="#quote" data-interest="', 'href="contact.html?interest=').replace('"><span class="mimg">','#form"><span class="mimg">')
hero = hero.replace('href="#quote" data-need="Free space plan"', 'href="contact.html?need=Free%20space%20plan#form"').replace('<a class="link" href="#shop">','<a class="link" href="#shop">')

def tile(img, alt, tag, name, desc, price, href, cta):
    return f'''        <article class="prod">
          <div class="shot"><span class="tag">{tag}</span><img src="img/{img}" alt="{alt}" loading="lazy" width="900" height="900"></div>
          <div class="prod-text"><h3>{name}</h3><p>{desc}</p><span class="price">{price}</span>
          <a class="btn btn-sm" href="{href}">{cta}</a></div>
        </article>'''


def panel(img, alt, chip, word, line):
    return f'''      <article class="stack-panel">
        <img src="img/{img}" alt="{alt}" loading="lazy" width="1600" height="1280">
        <span class="stack-chip">{chip}</span>
        <div class="stack-copy"><h2>{word}</h2><p>{line}</p></div>
      </article>'''

stack = '''<section class="stack" aria-label="New, pre-owned or rental">
    <div class="wrap">
''' + '\n'.join([
 panel('tileRental.jpg','Four matching sit-stand desks with grey task chairs in an open office','Just starting','Rental.','Rent it, and add seats as you hire.'),
 panel('tilePre.jpg','L-shaped workstation with fabric panels, oak surface and a pedestal drawer unit','Settling in','Pre-owned.','Real office brands, checked and ready. Refurbished options too.'),
 panel('tileNew.jpg','New white sit-stand desk with an oak top and a black ergonomic chair in a bright office','Making it home','New.','Straight from the box, in the finishes you choose.'),
]) + '''
    </div>
  </section>'''

def tile2(img, alt, name, desc, href, cta):
    return f'''        <article class="prod">
          <div class="shot"><img src="img/{img}" alt="{alt}" loading="lazy" width="900" height="900"></div>
          <div class="prod-text"><h3>{name}</h3><p>{desc}</p>
          <a class="btn btn-sm" href="{href}">{cta}</a></div>
        </article>'''

tiles = '\n'.join([
 tile2('cat-desk.jpg','Sit-stand desk with oak top and grey frame','Standing desks','Height-adjustable desks with a memory handset. New, pre-owned or rental.','standing-desks.html','See desks'),
 tile2('cat-bench.jpg','Open bench with divider screens and task chairs','Benching','Shared benches with divider screens, by the seat.','used-office-benching.html','See benching'),
 tile2('cat-chair.jpg','Herman Miller Mirra 2 office chair','Office chairs','Task and executive chairs. Buy new, buy pre-owned, or rent.','chairs.html','See chairs'),
 tile2('cat-table.jpg','Boat Cube Base meeting table','Meeting tables','The Boat Cube Base table, in seven finishes.','conference-tables.html','See tables'),
])
shop = f'''<section class="section band-grey" id="shop">
    <div class="wrap">
      <h2 class="big-head">Shop the floor.</h2>
      <p class="big-sub">Desks, benching, chairs and tables. Pick a category and see every option.</p>
      <div class="rail four">
{tiles}
      </div>
    </div>
  </section>'''

pricing = sec(r'<section class="section band-dark" id="pricing">.*?</section>')

cta = '''<section class="section cta-end" id="start">
    <div class="wrap">
      <h2 class="big-head">Let's plan your office.</h2>
      <p class="big-sub">Send a floor plan, or we stop by and measure. You get a layout and an itemized quote within 24 hours.</p>
      <div class="actions"><a class="btn btn-signal" href="contact.html#form">Get my free space plan</a></div>
      <p class="mailto">Or email <a href="mailto:hello@startupfurniturenyc.com">hello@startupfurniturenyc.com</a></p>
    </div>
  </section>'''

js = r'''<script>
(function () {
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* Audience tabs */
  var tabs = Array.prototype.slice.call(document.querySelectorAll('.tab'));
  tabs.forEach(function (t) {
    t.addEventListener('click', function () {
      tabs.forEach(function (o) {
        var on = o === t;
        o.setAttribute('aria-selected', on ? 'true' : 'false');
        document.getElementById(o.getAttribute('aria-controls')).hidden = !on;
      });
    });
  });

  /* Motion: reveals, count-up, scroll-linked photo and parallax */
  function tag(sel, cls) { document.querySelectorAll(sel).forEach(function (el) { el.classList.add(cls); }); }
  tag('.big-head, .big-sub, .tabs, .tab-panel:not([hidden]), .legend, .path, .way, .prod, .price-row, .pay, .cta-end .actions', 'rv');
  tag('.plan-wrap, .steps li', 'io');
  document.querySelectorAll('.way, .prod, .path, .price-row').forEach(function (el) {
    var n = 0, p = el.previousElementSibling;
    while (p && n < 5) { n++; p = p.previousElementSibling; }
    el.style.setProperty('--i', n);
  });
  var anim = document.querySelectorAll('.rv, .io, .fact');
  function countUp(el) {
    var end = +el.getAttribute('data-count'), t0 = null;
    function step(t) { if (!t0) t0 = t; var k = Math.min(1, (t - t0) / 1300); el.textContent = Math.round(end * (1 - Math.pow(1 - k, 3))); if (k < 1) requestAnimationFrame(step); }
    el.textContent = '0'; requestAnimationFrame(step);
  }
  function show(el) {
    el.classList.add('in');
    var c = el.querySelector('[data-count]'); if (c && !reduce) countUp(c);
    setTimeout(function () { el.style.setProperty('--i', 0); }, 1800);
  }
  if (reduce || !('IntersectionObserver' in window)) {
    anim.forEach(function (el) { el.classList.add('in'); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { if (e.isIntersecting) { show(e.target); io.unobserve(e.target); } });
    }, { threshold: 0.12, rootMargin: '0px 0px -5% 0px' });
    anim.forEach(function (el) { io.observe(el); });
    setTimeout(function () { anim.forEach(function (el) { if (!el.classList.contains('in')) el.classList.add('in'); }); }, 6000);
  }

  var fine = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
    /* mobile hero card cycle */
  (function () {
    var wrap = document.querySelector('.modes'); if (!wrap) return;
    var cards = wrap.querySelectorAll('.mode'), pills = document.querySelectorAll('.mpills button'), box = document.querySelector('.mpills');
    var mq = window.matchMedia('(max-width: 760px)'), cur = 0, t, still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var prevT;
    function show(i) {
      var old = cur;
      cur = (i + cards.length) % cards.length;
      if (old !== cur) {
        cards.forEach(function (c) { c.classList.remove('prev'); });
        cards[old].classList.add('prev');
        clearTimeout(prevT); prevT = setTimeout(function () { cards[old].classList.remove('prev'); }, 1400);
      }
      cards.forEach(function (c, n) { c.classList.toggle('on', n === cur); });
      pills.forEach(function (p, n) { p.setAttribute('aria-selected', n === cur ? 'true' : 'false'); });
      box.style.setProperty('--i', cur);
      void box.offsetWidth; clearTimeout(t);
      if (mq.matches && !still) t = setTimeout(function () { show(cur + 1); }, 5400);
    }
    pills.forEach(function (p, n) { p.addEventListener('click', function () { show(n); }); });
    var x0 = null;
    wrap.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true });
    wrap.addEventListener('touchend', function (e) { if (x0 === null) return; var d = e.changedTouches[0].clientX - x0; if (Math.abs(d) > 40) show(cur + (d < 0 ? 1 : -1)); x0 = null; });
    if (still) box.classList.add('still');
    show(0);
  })();
  document.querySelectorAll('.mode').forEach(function (m) {
    if (reduce) return;
    m.addEventListener('pointermove', function (e) {
      if (e.pointerType === 'touch') return;
      var b = m.getBoundingClientRect(), x = e.clientX - b.left, y = e.clientY - b.top;
      m.style.setProperty('--mx', x + 'px');
      m.style.setProperty('--my', y + 'px');
      m.style.setProperty('--ry', ((x / b.width - 0.5) * 9).toFixed(2) + 'deg');
      m.style.setProperty('--rx', ((0.5 - y / b.height) * 9).toFixed(2) + 'deg');
      m.style.setProperty('--tx', ((0.5 - x / b.width) * 16).toFixed(1) + 'px');
      m.style.setProperty('--ty', ((0.5 - y / b.height) * 12).toFixed(1) + 'px');
    });
    m.addEventListener('pointerleave', function () {
      ['--rx', '--ry', '--tx', '--ty'].forEach(function (k) { m.style.removeProperty(k); });
    });
  });
  var stage = document.querySelector('.stage');
  var pars = Array.prototype.slice.call(document.querySelectorAll('.way img, .prod img'));
  var ticking = false;
  function frame() {
    ticking = false;
    var vh = window.innerHeight;
    if (stage) {
      var r = stage.getBoundingClientRect();
      var span = (r.height - vh) * 0.75;
      var p = Math.min(1, Math.max(0, (vh * 0.35 - r.top) / (span + vh * 0.35)));
      stage.style.setProperty('--p', p.toFixed(3));
    }
    pars.forEach(function (img) {
      var r2 = img.parentElement.getBoundingClientRect();
      if (r2.bottom < -100 || r2.top > vh + 100) return;
      var c = (r2.top + r2.height / 2 - vh / 2) / vh;
      img.style.setProperty('--py', (c * -26).toFixed(1) + 'px');
    });
  }
  function onScroll() { if (!ticking) { ticking = true; requestAnimationFrame(frame); } }
  if (!reduce) {
    window.addEventListener('scroll', onScroll, { passive: true });
    window.addEventListener('resize', onScroll);
    frame();
  }
})();
</script>
<script src="js/nav.js"></script>'''

out = head + '<header class="nav"></header>\n\n<main id="top">\n  ' + '\n\n  '.join([hero, stage, shop, teams, plan, pricing, how, cta]) + '\n</main>\n\n<footer></footer>\n\n' + js + '\n</body>\n</html>\n'
out = re.sub(r'<header class="nav"></header>', lambda m: make_nav(None, home=True), out, count=1)
out = re.sub(r'<footer></footer>', lambda m: FOOT, out, count=1)
open('index.html', 'w').write(out)
print('wrote index.html', len(out))
