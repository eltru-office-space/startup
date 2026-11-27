(function () {
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var MODE = document.body.getAttribute('data-mode');
  var BENCH = MODE.indexOf('bench') === 0, SC = MODE.indexOf('bench-sc') === 0, RENT = MODE === 'bench-rent' || MODE === 'bench-sc-rent';
  var TABLE = MODE === 'table-new', CHAIR = MODE.indexOf('chair') === 0, CRENT = MODE === 'chair-rent', PRE = MODE === 'chair-pre';

  /* ---------- Gallery ---------- */
  var slides = $$('.gal-main > img, .gal-main > .ph');
  var thumbs = $$('.thumbs button');
  var posSeg = $('#posSeg'), idx = 0;
  function place(seg) {
    var ind = $('.seg-ind', seg), on = $('[aria-pressed="true"]', seg);
    if (!ind || !on) return;
    ind.style.width = on.offsetWidth + 'px';
    ind.style.transform = 'translateX(' + on.offsetLeft + 'px)';
  }
  function show(i) {
    idx = i;
    slides.forEach(function (s, k) { s.classList.toggle('on', k === i); });
    thumbs.forEach(function (t, k) { t.setAttribute('aria-current', k === i ? 'true' : 'false'); });
    if (posSeg) {
      $$('button', posSeg).forEach(function (b) { b.setAttribute('aria-pressed', (+b.dataset.i === i) ? 'true' : 'false'); });
      var any = $('[aria-pressed="true"]', posSeg);
      $('.seg-ind', posSeg).style.opacity = any ? 1 : 0;
      if (any) place(posSeg);
    }
  }
  thumbs.forEach(function (t, k) { t.addEventListener('click', function () { show(k); var f = $$('#fins [role="radio"]')[k]; if (f) f.click(); }); });
  if (posSeg) $$('button', posSeg).forEach(function (b) { b.addEventListener('click', function () { show(+b.dataset.i); }); });
  if (slides.length) show(0);
  window.addEventListener('resize', function () { if (posSeg) place(posSeg); });
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { if (posSeg) place(posSeg); });

  /* ---------- Config + quote list ---------- */
  var panel = $('#panel');
  var sel = { plan: document.body.getAttribute('data-plan') || 'buy', fin: null, size: null, leg: null, top: null, layout: 'Two-sided', ped: false, panel: 'Light grey', trim: 'White', mid: '30', out: false, pedc: 'White' };
  var items = {};   // key -> {label, qty}
  var qty = (SC || CHAIR) ? 4 : (BENCH ? 2 : 1), shown = 0, raf = 0;
  var priceEl = $('#price'), totalEl = $('#total'), addBtn = $('#addBtn'), qOut = $('#qOut');
  var money = function (n) { return '$' + n.toLocaleString('en-US'); };

  function radios(group, key, cb) {
    var els = $$('[role="radio"]', group);
    els.forEach(function (el) {
      el.addEventListener('click', function () {
        els.forEach(function (o) { o.setAttribute('aria-checked', o === el ? 'true' : 'false'); });
        sel[key] = el.dataset.v; if (cb) cb(el); refresh();
      });
      if (el.getAttribute('aria-checked') === 'true') sel[key] = el.dataset.v;
    });
  }
  function unit() {
    if (PRE) return sel.plan === 'rent' ? 0 : (parseInt(document.body.getAttribute('data-price'), 10) || 0);
    if (CHAIR) return MODE === 'chair-new' ? (parseInt(document.body.getAttribute('data-price'), 10) || 0) : (CRENT ? 0 : 450);
    var on = $('#sizes [aria-checked="true"]');
    return on ? +on.dataset.price : 0;
  }
  function tween(to) {
    if (!priceEl) return;
    cancelAnimationFrame(raf);
    if (reduce) { shown = to; priceEl.firstChild.nodeValue = money(to); return; }
    var from = shown || to, t0 = null;
    (function step(ts) {
      if (!t0) t0 = ts;
      var k = Math.min(1, (ts - t0) / 450), e = 1 - Math.pow(1 - k, 3);
      shown = Math.round(from + (to - from) * e);
      priceEl.firstChild.nodeValue = money(shown);
      if (k < 1) raf = requestAnimationFrame(step);
    })(performance.now());
  }
  function key() { if (PRE) return MODE + '|' + sel.plan; if (CHAIR) return MODE; if (TABLE) return [MODE, sel.size, sel.fin].join('|'); if (SC) return [MODE, sel.size, sel.panel, sel.trim, sel.mid, sel.out, sel.ped, sel.pedc].join('|'); if (BENCH) return [MODE, sel.size, sel.layout, sel.ped].join('|'); return MODE === 'new' ? ['new', sel.size, sel.leg, sel.top].join('|') : [MODE, sel.size].join('|'); }
  function label() {
    if (TABLE) return 'Boat Cube Base Table ' + sel.size + ' ft x 4 ft, ' + sel.fin + ', new';
    if (PRE) return document.body.getAttribute('data-name') + ', ' + document.body.getAttribute('data-color') + ', pre-owned, ' + (sel.plan === 'rent' ? 'rental' : 'buy');
    if (MODE === 'chair-new') return document.body.getAttribute('data-name') + ', ' + document.body.getAttribute('data-color') + ', new';
    if (CHAIR) return 'Herman Miller Mirra 2 chair, graphite, TriFlex back, adjustable arms' + (CRENT ? ', rental' : ', pre-owned');
    if (SC) return 'Steelcase Avenir bench seat ' + sel.size + ' x 30 in, ' + sel.panel.toLowerCase() + ' panels, ' + sel.trim.toLowerCase() + ' trim, ' + sel.mid + ' in middle panel with 14 in glass' + (sel.out ? ', 2 outlets' : '') + (sel.ped ? ', ' + sel.pedc.toLowerCase() + ' storage unit' : '') + (RENT ? ', refurbished, rental' : ', refurbished');
    if (BENCH) return 'ROW office bench seat ' + sel.size + ' x 30 in, ' + sel.layout.toLowerCase() + (sel.ped ? ', with storage unit' : '') + (RENT ? ', rental' : ', pre-owned');
    if (MODE === 'new') return 'PLEAT standing desk ' + sel.size + ' x 30 in, ' + sel.leg + ' legs, ' + sel.top + ' top';
    return (MODE === 'used' ? 'Steelcase Series 5 pre-owned standing desk ' : 'Steelcase Series 5 standing desk rental ') + sel.size + ' x 30 in';
  }
  function fpDraw() {
    var fp = $('#fp'); if (!fp) return;
    var size = +sel.size || 60, two = sel.layout === 'Two-sided', rows = two ? 2 : 1, cols = Math.ceil(qty / rows);
    var W = cols * size, H = rows * 30, sc = Math.min(300 / W, 120 / H, 3), cw = size * sc, ch = 30 * sc, ox = (320 - W * sc) / 2, oy = 14;
    var svg = '<svg viewBox="0 0 320 ' + (H * sc + 28) + '" role="img" aria-label="Bench plan">', n = 0;
    for (var r = 0; r < rows; r++) for (var c = 0; c < cols; c++) {
      if (n >= qty) break; n++;
      svg += '<rect x="' + (ox + c * cw + 1) + '" y="' + (oy + r * ch + 1) + '" width="' + (cw - 2) + '" height="' + (ch - 2) + '" rx="3" fill="#e8e8ed" stroke="#c7c7cc"/>';
      svg += '<circle cx="' + (ox + c * cw + cw / 2) + '" cy="' + (oy + r * ch + (two ? (r ? ch * .3 : ch * .7) : ch * .5)) + '" r="3.2" fill="#F5B800"/>';
    }
    if (two) svg += '<line x1="' + ox + '" x2="' + (ox + W * sc) + '" y1="' + (oy + ch) + '" y2="' + (oy + ch) + '" stroke="#8e8e93" stroke-width="2" stroke-dasharray="4 3"/>';
    fp.innerHTML = svg + '</svg>';
    var inch = function (n) { var f = Math.floor(n / 12), i = n % 12; return f + ' ft' + (i ? ' ' + i + ' in' : ''); };
    $('#fpLab').textContent = inch(W) + ' x ' + inch(H);
  }
  function benchUi(u) {
    var ll = $('#layLab'); if (ll) ll.textContent = sel.layout;
    var ped = sel.ped ? (RENT ? 12 : 110) : 0, out = (SC && sel.out && !RENT) ? 70 : 0;
    [['panLab', sel.panel], ['trimLab', sel.trim], ['midLab', sel.mid + ' in panel + 14 in glass'], ['pedLab', sel.pedc]].forEach(function (p) { var e = $('#' + p[0]); if (e) e.textContent = p[1]; });
    var pg = $('#pedcolGrp'); if (pg) pg.hidden = !sel.ped;
    if (totalEl) {
      if (RENT) totalEl.innerHTML = 'From <b>' + money(((SC ? 65 : 35) + ped) * qty) + '</b> per month';
      else if (u) totalEl.innerHTML = 'Total <b>' + money((u + ped + out) * qty) + '</b>';
    }
    fpDraw();
  }
  function refresh() {
    var u = unit();
    var rentOn = PRE && sel.plan === 'rent', rate = PRE ? (parseInt(document.body.getAttribute('data-rent'), 10) || 0) : 28;
    if (u && !PRE) tween(u);
    if (PRE && priceEl) priceEl.innerHTML = rentOn ? money(rate) + '<small>per chair, per month</small>' : money(u) + '<small>per chair. Delivery quoted separately.</small>';
    if (BENCH) { benchUi(u); }
    else if (rentOn && totalEl) totalEl.innerHTML = '<b>' + money(rate * qty) + '</b> per month';
    else if (CRENT && totalEl) totalEl.innerHTML = 'From <b>' + money(28 * qty) + '</b> per month';
    else if (totalEl && u) totalEl.innerHTML = 'Total <b>' + money(u * qty) + '</b>';
    var sz = $('#sizeLab'), lg = $('#legLab'), tp = $('#topLab');
    if (sz && sel.size) sz.textContent = TABLE ? sel.size + ' ft x 4 ft' : sel.size + ' x 30 in';
    var fl = $('#finLab'); if (fl && sel.fin) fl.textContent = sel.fin;
    var sn = $('#seatNote'); if (sn && sel.size) sn.textContent = 'Seats about ' + ({ '8': '6 to 8', '10': '8 to 10', '12': '10 to 12' })[sel.size] + ' people.';
    if (lg) lg.textContent = sel.leg;
    if (tp) tp.textContent = sel.top;
    if (window.plan) window.plan();
    var has = !!items[key()];
    if (addBtn) { addBtn.setAttribute('aria-pressed', has ? 'true' : 'false'); addBtn.textContent = has ? 'Added to quote' : 'Add to quote'; }
  }
  if ($('#sizes')) radios($('#sizes'), 'size');
  if ($('#plans')) radios($('#plans'), 'plan');
  var finEls = $('#fins') ? $$('[role="radio"]', $('#fins')) : [];
  if (finEls.length) radios($('#fins'), 'fin', function (el) { show(+el.dataset.i); });
  [['#panels', 'panel'], ['#trims', 'trim'], ['#mids', 'mid'], ['#pedcols', 'pedc']].forEach(function (g) { if ($(g[0])) radios($(g[0]), g[1]); });
  var outBtn = $('#outBtn');
  if (outBtn) outBtn.addEventListener('click', function () { sel.out = !sel.out; outBtn.setAttribute('aria-pressed', sel.out ? 'true' : 'false'); refresh(); });
  if ($('#layout')) radios($('#layout'), 'layout');
  var pedBtn = $('#ped');
  if (pedBtn) pedBtn.addEventListener('click', function () {
    sel.ped = !sel.ped; pedBtn.setAttribute('aria-pressed', sel.ped ? 'true' : 'false');
    if (slides.length > 1 && $('#posSeg')) show(SC ? (sel.ped ? 1 : 0) : (sel.ped ? 0 : 1)); refresh();
  });
  if ($('#legs')) { radios($('#legs'), 'leg'); radios($('#tops'), 'top'); } else if (MODE === 'new') {
    sel.leg = 'Silver'; sel.top = 'Aspen';
    var tg = $('#tops');
    if (tg) {
      $$('[data-img]', tg).forEach(function (el) { var im = new Image(); im.src = el.dataset.img; });
      radios(tg, 'top', function (el) {
        if (slides[0]) slides[0].src = el.dataset.img;
        if (thumbs[0]) { var ti = thumbs[0].querySelector('img'); if (ti) ti.src = el.dataset.img; }
        show(0);
      });
    }
  }
  shown = unit(); if (qOut) qOut.textContent = qty;
  if ($('#qMinus')) {
    $('#qMinus').addEventListener('click', function () { qty = Math.max(1, qty - 1); qOut.textContent = qty; upd(); });
    $('#qPlus').addEventListener('click', function () { qty = Math.min(500, qty + 1); qOut.textContent = qty; upd(); });
  }
  function upd() { var k = key(); if (items[k]) { items[k].qty = qty; render(); } refresh(); }

  var list = $('#items'), empty = $('#itemsEmpty'), field = $('#itemsField'), reqBtn = $('#reqBtn');
  function render() {
    list.textContent = '';
    var ks = Object.keys(items), total = 0;
    ks.forEach(function (k) {
      var it = items[k]; total += it.qty;
      var li = document.createElement('li'), s = document.createElement('span'), b = document.createElement('button');
      s.textContent = it.label + ' x ' + it.qty; b.type = 'button'; b.textContent = 'Remove';
      b.addEventListener('click', function () { delete items[k]; render(); refresh(); });
      li.appendChild(s); li.appendChild(b); list.appendChild(li);
    });
    empty.style.display = ks.length ? 'none' : '';
    field.value = ks.map(function (k) { return items[k].label + ' x ' + items[k].qty; }).join('; ');
    if (reqBtn) reqBtn.textContent = total ? 'Request quote (' + total + ')' : 'Request quote';
  }
  if (addBtn) addBtn.addEventListener('click', function () {
    var k = key();
    if (items[k]) delete items[k]; else items[k] = { label: label(), qty: qty };
    render(); refresh();
  });
  refresh(); render();

  /* ---------- Sticky product bar ---------- */
  var pbar = $('#pbar'), anchor = $('#panelEnd');
  if (pbar && anchor && 'IntersectionObserver' in window) {
    var qEl = $('#quote'), gone = false;
    function sync() { pbar.classList.toggle('on', gone && qEl.getBoundingClientRect().top > window.innerHeight * .6); }
    new IntersectionObserver(function (es) { es.forEach(function (e) { gone = !e.isIntersecting && e.boundingClientRect.top < 0; sync(); }); }).observe(anchor);
    window.addEventListener('scroll', sync, { passive: true });
  }

  /* ---------- Desk planner (new desk) ---------- */
  var planEl = $('#planner');
  if (planEl) {
    var pD = $('#pDesks'), pF = $('#pFlex'), buyNew = 0;
    window.plan = function () {
      var n = +pD.value;
      pF.max = n; if (+pF.value > n) pF.value = n;
      var flex = +pF.value; buyNew = n - flex;
      $('#pDesksOut').textContent = n; $('#pFlexOut').textContent = flex;
      $('#rTotal').textContent = n;
      var u = unit(), size = sel.size;
      var add = $('#rAdd');
      if (buyNew > 0) {
        $('#rCost').innerHTML = '<b>' + buyNew + ' new ' + size + ' in desk' + (buyNew === 1 ? '' : 's') + ': ' + money(u * buyNew) + '</b> at ' + money(u) + ' each.';
        add.hidden = false; add.textContent = 'Add ' + buyNew + ' new desk' + (buyNew === 1 ? '' : 's') + ' to quote';
      } else { $('#rCost').textContent = ''; add.hidden = true; }
      $('#rFlex').innerHTML = flex ? 'For the other <b>' + flex + '</b>, see <a href="used-standing-desks.html">pre-owned</a> or <a href="standing-desk-rental.html">rental</a> desks.' : '';
    };
    [pD, pF].forEach(function (r) { r.addEventListener('input', window.plan); });
    $('#rAdd').addEventListener('click', function () {
      qty = buyNew; qOut.textContent = qty;
      items[key()] = { label: label(), qty: qty };
      render(); refresh();
      $('#quote').scrollIntoView({ behavior: reduce ? 'auto' : 'smooth' });
    });
    window.plan();
  }

  /* ---------- Form ---------- */
  var form = $('#quoteForm'), status = $('#status');
  form.addEventListener('submit', function (e) {
    e.preventDefault(); status.textContent = 'Sending...';
    fetch('/', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams(new FormData(form)).toString() })
      .then(function (r) { if (!r.ok) throw 0; status.textContent = 'Got it. We will reply the same business day.'; form.reset(); items = {}; render(); refresh(); })
      .catch(function () { status.textContent = 'This preview cannot send the form. It will work once the site is live on Netlify.'; });
  });

  /* ---------- Reveals + count-up ---------- */
  $$('.big-head, .big-sub, .stat, .cards3 > div, .cmp, .helper, .faq details, .wide-frame, .spec-list, #quoteForm, .box').forEach(function (el) { el.classList.add('rv'); });
  $$('.stat, .cards3 > div').forEach(function (el, i) { el.style.setProperty('--i', i % 4); });
  function countUp(el) {
    var end = parseFloat(el.dataset.count), dec = (el.dataset.count.split('.')[1] || '').length, t0 = null;
    (function step(t) { if (!t0) t0 = t; var k = Math.min(1, (t - t0) / 1300); el.textContent = (end * (1 - Math.pow(1 - k, 3))).toFixed(dec); if (k < 1) requestAnimationFrame(step); })(performance.now());
  }
  var anim = $$('.rv');
  function reveal(el) { el.classList.add('in'); $$('[data-count]', el).forEach(function (c) { if (!reduce) countUp(c); }); setTimeout(function () { el.style.setProperty('--i', 0); }, 1800); }
  if (reduce || !('IntersectionObserver' in window)) anim.forEach(function (el) { el.classList.add('in'); });
  else {
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { reveal(e.target); io.unobserve(e.target); } }); }, { threshold: .12, rootMargin: '0px 0px -5% 0px' });
    anim.forEach(function (el) { io.observe(el); });
    setTimeout(function () { anim.forEach(function (el) { el.classList.add('in'); }); }, 6000);
  }
})();
