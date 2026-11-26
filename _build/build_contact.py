import re, json
from build import make_nav, FOOT, EMAIL
idx = open('index.html').read()
fav = '<link rel="icon" type="image/png" href="img/favicon-64.png">\n<link rel="apple-touch-icon" href="img/apple-touch-icon.png">\n<meta property="og:image" content="https://startupfurniturenyc.com/img/og.png">\n<meta name="theme-color" content="#F5B800">'

def head(title, desc, extra=''):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
{fav}
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<script>document.documentElement.className+=" js"</script>
<link rel="stylesheet" href="css/site.css">
{extra}</head>
<body>
'''

FAQ = [
 ('Do you charge for the space plan?', 'No. The layout and the itemized quote are free, with no commitment.'),
 ('What if I do not have a floor plan?', 'We stop by, measure the space and plan it with you. That visit is free too.'),
 ('Where do you deliver?', 'New York City, New Jersey and Connecticut. Delivery and setup are quoted as their own line.'),
 ('How fast can I get furniture?', 'About a week from order to delivered and set up. Tell us your move-in date and we plan backwards from it.'),
 ('Can I mix new, pre-owned and rented pieces?', 'Yes. Many teams buy the desks they keep and rent extra seats as they hire.'),
]
faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ)
ld = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ]}

contact = head('Contact | Startup Furniture NYC', 'Get a free space plan and an itemized furniture quote within 24 hours. New York, New Jersey and Connecticut.',
               f'<script type="application/ld+json">{json.dumps(ld)}</script>\n') + make_nav('contact.html') + f'''

<main id="top">
  <section class="contact-head">
    <div class="wrap">
      <h1>Let's plan your office.</h1>
      <p>Tell us about your team. You get a layout and an itemized quote within 24 hours.</p>
    </div>
  </section>

  <section class="contact-main" id="form">
    <div class="wrap">
      <div class="quote-grid">
        <div class="side">
          <div class="box">
            <h3>What happens next</h3>
            <ol class="nexts">
              <li><div><b>We reply the same business day.</b><span>A real person reads every request.</span></div></li>
              <li><div><b>You get your plan and quote.</b><span>A layout of your space and an itemized quote, within 24 hours.</span></div></li>
              <li><div><b>You approve and pay.</b><span>Card, ACH, or a deposit with the balance at delivery.</span></div></li>
              <li><div><b>We deliver and set it up.</b><span>About a week from order.</span></div></li>
            </ol>
          </div>
          <div class="box">
            <h3>Email us</h3>
            <ul class="reach"><li><a href="mailto:{EMAIL}">Email <span>{EMAIL}</span></a></li></ul>
            <p class="small">Serving New York City, New Jersey and Connecticut.</p>
          </div>
        </div>
        <form id="quoteForm" name="contact" method="POST" enctype="multipart/form-data" data-netlify="true" netlify-honeypot="bot-field" action="/thanks.html">
          <input type="hidden" name="form-name" value="contact">
          <p class="sr"><label>Leave this empty <input name="bot-field"></label></p>
          <fieldset>
            <legend>What do you need?</legend>
            <div class="checks three" id="need">
              <label><input type="radio" name="need" value="Free space plan" checked><span>Free space plan</span></label>
              <label><input type="radio" name="need" value="Furniture quote"><span>Furniture quote</span></label>
              <label><input type="radio" name="need" value="Measure my space"><span>Measure my space</span></label>
            </div>
          </fieldset>
          <div class="row2">
            <div class="f"><label for="company">Company</label><input id="company" name="company" type="text" autocomplete="organization" required></div>
            <div class="f"><label for="name">Your name</label><input id="name" name="name" type="text" autocomplete="name" required></div>
          </div>
          <div class="row2">
            <div class="f"><label for="email">Work email</label><input id="email" name="email" type="email" autocomplete="email" required></div>
            <div class="f"><label for="phone">Phone (optional)</label><input id="phone" name="phone" type="tel" autocomplete="tel"></div>
          </div>
          <div class="row2">
            <div class="f"><label for="headcount">Team size</label><input id="headcount" name="headcount" type="number" min="1" inputmode="numeric" placeholder="25"></div>
            <div class="f"><label for="movein">Move-in date</label><input id="movein" name="move_in" type="date"></div>
          </div>
          <fieldset>
            <legend>Interested in</legend>
            <div class="checks" id="interest">
              <label><input type="checkbox" name="interest" value="New"><span>New</span></label>
              <label><input type="checkbox" name="interest" value="Pre-owned"><span>Pre-owned</span></label>
              <label><input type="checkbox" name="interest" value="Refurbished"><span>Refurbished</span></label>
              <label><input type="checkbox" name="interest" value="Rental"><span>Rental</span></label>
            </div>
          </fieldset>
          <div class="f"><label for="plan">Floor plan (optional, up to 8 MB)</label><input id="plan" name="floorplan" type="file" accept=".pdf,.dwg,.dxf,.png,.jpg,.jpeg"></div>
          <div class="f"><label for="notes">Anything else</label><textarea id="notes" name="notes" placeholder="Address, floor, deadlines, sit-stand desks, benching, special requests"></textarea></div>
          <input type="hidden" name="audience" id="audienceField">
          <input type="hidden" name="lead_source" value="Startup Furniture NYC">
          <button class="btn btn-signal" type="submit">Send</button>
          <p class="status" id="status" role="status"></p>
          <p class="note">We reply the same business day. We use your details only to answer this request. <a href="privacy.html">Privacy</a></p>
        </form>
      </div>
      <div class="faq-mini"><h2>Quick answers</h2>{faq}</div>
    </div>
  </section>
</main>

{FOOT}

<script>
(function () {{
  var q = new URLSearchParams(location.search);
  function check(sel, vals) {{ document.querySelectorAll(sel).forEach(function (i) {{ i.checked = vals.indexOf(i.value) !== -1; }}); }}
  if (q.get('need')) check('#need input', [q.get('need')]);
  if (q.get('interest')) {{ check('#interest input', q.get('interest').split(',')); if (!q.get('need')) check('#need input', ['Furniture quote']); }}
  if (q.get('team')) document.getElementById('headcount').value = q.get('team');
  if (q.get('notes')) document.getElementById('notes').value = q.get('notes');
  if (q.get('audience')) document.getElementById('audienceField').value = q.get('audience');

  var form = document.getElementById('quoteForm'), status = document.getElementById('status'), btn = form.querySelector('button[type=submit]');
  form.addEventListener('submit', function (e) {{
    e.preventDefault();
    btn.disabled = true; status.textContent = 'Sending...';
    fetch('/', {{ method: 'POST', body: new FormData(form) }})
      .then(function (r) {{
        if (!r.ok) throw new Error('bad status');
        location.href = 'thanks.html';
      }})
      .catch(function () {{
        btn.disabled = false;
        status.textContent = 'This did not send. Try again, or email {EMAIL}.';
      }});
  }});
}})();
</script>
<script src="js/nav.js"></script>
</body>
</html>
'''
open('contact.html', 'w').write(contact)

thanks = head('Thanks | Startup Furniture NYC', 'We got your request.', '<meta name="robots" content="noindex">\n') + make_nav() + f'''
<main id="top"><div class="nf"><h1 style="font-size:clamp(3rem,9vw,6.5rem)">Got it.</h1><p>We reply the same business day. Need us sooner? Email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p><a class="btn btn-signal" href="index.html">Back to the site</a></div></main>
{FOOT}
<script src="js/nav.js"></script>
</body>
</html>
'''
open('thanks.html', 'w').write(thanks)

nf = head('Page not found | Startup Furniture NYC', 'This page does not exist.', '<meta name="robots" content="noindex">\n') + make_nav() + '''
<main id="top"><div class="nf"><h1>404</h1><p>That page is not here. Try the menu, or start with a free space plan.</p><a class="btn btn-signal" href="/contact.html#form">Get a free space plan</a></div></main>
''' + FOOT + '''
<script src="js/nav.js"></script>
</body>
</html>
'''
# 404 is served from any path, so asset and link paths must be absolute
nf = re.sub(r'(href|src)="(?!https?:|mailto:|#|/|data:)([^"]+)"', r'\1="/\2"', nf)
open('404.html', 'w').write(nf)

priv = head('Privacy | Startup Furniture NYC', 'How Startup Furniture NYC handles the information you send us.') + make_nav() + f'''
<main id="top"><article class="doc">
<h1>Privacy</h1>
<p class="updated">Last updated November 2026</p>
<p>Startup Furniture NYC is operated by RJV Office Furnishing LLC. This page explains, in plain language, what we do with the information you send us.</p>
<h2>What we collect</h2>
<p>Only what you type into our contact form: your company, name, work email, optional phone number, team size, move-in date, the kind of furniture you want, notes, and an optional floor plan file.</p>
<h2>How we use it</h2>
<ul><li>To reply to your request and prepare your space plan and quote.</li><li>To follow up about that request.</li></ul>
<p>We do not sell your information. We do not run ads and we do not use advertising trackers.</p>
<h2>Who handles it</h2>
<p>Our site and contact form are hosted by Netlify, which stores form submissions for us. We read them in our email and in our sales system. Fonts load from Google Fonts, which means your browser contacts Google when a page loads.</p>
<h2>How long we keep it</h2>
<p>We keep your request while we work with you, and for a reasonable time afterwards so we can answer questions about your order.</p>
<h2>Your choices</h2>
<p>Email <a href="mailto:{EMAIL}">{EMAIL}</a> to see, correct or delete what we hold about you.</p>
</article></main>
{FOOT}
<script src="js/nav.js"></script>
</body>
</html>
'''
open('privacy.html', 'w').write(priv)
print('ok')
