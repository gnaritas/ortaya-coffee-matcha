#!/usr/bin/env python3
"""gen_pages.py — build remaining template-v2 pages for Ortaya Coffee & Matcha (t_de42ab8f, 2026-12-02).
Reuses the header/footer blocks lifted verbatim from index.html so the identical-NAP
footer gate passes by construction. Hand-written: index.html, menu.html.
Clone source: pho-mai-mai/gen_pages.py."""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(HERE, "public")
ORIGIN = "https://ortaya-coffee-matcha-demo.up.railway.app"
BUILT = "2026-12-02"

idx = open(os.path.join(PUB, "index.html"), encoding="utf-8").read()
m = re.search(r"(<header class=\"site\">[\s\S]*?</header>)", idx)
header = m.group(1)
m = re.search(r"(<footer class=\"site\">[\s\S]*?</footer>)", idx)
footer = m.group(1)

def head(title, desc, canonical, og_title, og_desc, ld_blocks):
    ld = "".join(f'<script type="application/ld+json">\n{blk}\n</script>\n' for blk in ld_blocks)
    return f'''<!DOCTYPE html>
<!-- BUILT-{BUILT} -->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{ORIGIN}{canonical}">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Ortaya Coffee &amp; Matcha">
<meta property="og:title" content="{og_title}">
<meta property="og:description" content="{og_desc}">
<meta property="og:url" content="{ORIGIN}{canonical}">
<meta property="og:image" content="{ORIGIN}/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/style.css">
{ld}</head>
<body>
<a class="skip" href="#main">Skip to main content</a>
{header}
<main id="main">
{main}
</main>
{footer}
</body>
</html>
'''

MAP_IFRAME = ('<iframe src="https://www.google.com/maps?q=110%20N%20Tennessee%20St%2C%20McKinney%2C%20TX%2075069&amp;output=embed" '
              'title="Map showing Ortaya Coffee and Matcha at 110 N Tennessee St in McKinney, Texas"></iframe>')

def crumb(b):
    return f'<p class="crumbs"><a href="/">Home</a> · {b}</p>'

def bld(name, pos2):
    return json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"Home","item":f"{ORIGIN}/"},
        {"@type":"ListItem","position":2,"name":name,"item":f"{ORIGIN}/{pos2}"}]}, ensure_ascii=False)

PROVIDER = {"@type":"CafeOrCoffeeShop","name":"Ortaya Coffee & Matcha","telephone":"+1-83****8712",
            "address":{"@type":"PostalAddress","streetAddress":"110 N Tennessee St","addressLocality":"McKinney","addressRegion":"TX","postalCode":"75069","addressCountry":"US"}}

pages = {}

# ---- detail 1: hot & iced coffee ----
main = '''
<section class="pagehero">
  <div class="wrap">
    ''' + crumb("Coffee") + '''
    <p class="kicker">Coffee</p>
    <h1>Hot, iced, and sometimes on tap.</h1>
    <p class="lead">Brewed coffee and espresso drinks on the old bank floor — lattes hot or iced, shaken espresso, and whatever's pouring off the tap today.</p>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="spread">
      <div class="prose">
        <p>Ortaya's coffee program is a simple one worth chasing: brewed coffee you can keep sipping on, espresso drinks built proper, and iced versions of both for a Texas afternoon.</p>
        <div class="pull">Ask what's on the tap — the latte flavors come and go in limited runs, and half the fun is catching one before it's gone.</div>
        <p>Lattes are the line-out-front order — named specials and classics both, hot or over ice. The bar will dial any of them to your taste: stronger, lighter, sweeter, oat.</p>
        <p>If the early shift is your whole point: the doors open at 7 a.m., seven days a week.</p>
        <p class="ctas">
          <a class="btn" href="tel:+183****8712">Call (832) 807-8712</a>
          <a class="btn-ghost" href="/menu">See the menu</a>
        </p>
      </div>
      <div class="sidecard">
        <h3>Order this</h3>
        <p>The quickest way in is the phone.</p>
        <a class="btn" href="tel:+183****8712">Call the bar</a>
        <a class="btn-ghost" href="/menu">See the full menu</a>
        <p style="margin-top:18px">Or get yourself to Tennessee Street — two floors of seats are waiting.</p>
        <p style="margin-bottom:0"><a href="/contact">Hours &amp; directions →</a></p>
      </div>
    </div>
  </div>
</section>

<section class="band dark">
  <div class="wrap">
    <div class="mapgrid">
      <div class="mapframe">''' + MAP_IFRAME + '''</div>
      <div class="infocard">
        <h3>Find the coffee bar</h3>
        <dl>
          <dt>Address</dt><dd>110 N Tennessee St<br>McKinney, TX 75069</dd>
          <dt>Phone</dt><dd><a href="tel:+183****8712">(832) 807-8712</a></dd>
          <dt>Email</dt><dd><a href="mailto:ortayacoffeematcha@gmail.com">ortayacoffeematcha@gmail.com</a></dd>
          <dt>Hours</dt><dd>7 a.m.–7 p.m., daily</dd>
        </dl>
      </div>
    </div>
  </div>
</section>
'''
pages["coffee-mckinney.html"] = head(
    "Hot &amp; Iced Coffee — Ortaya Coffee &amp; Matcha, McKinney TX",
    "Brewed coffee, espresso drinks, lattes, and shaken espresso at Ortaya Coffee &amp; Matcha in downtown McKinney, TX — hot or iced, plus whatever's on tap today. Open daily 7–7. Call (832) 807-8712.",
    "/coffee-mckinney",
    "Hot &amp; iced coffee — Ortaya, downtown McKinney",
    "Brewed coffee, espresso drinks, lattes hot or iced — and the tap lattes, when they're pouring. Inside the 1915 First National Bank building.",
    [json.dumps({"@context":"https://schema.org","@type":"Service","name":"Hot & Iced Coffee","serviceType":"Coffee · Espresso · Lattes · Shaken espresso",
                 "description":"Brewed coffee, espresso drinks, lattes hot or iced, and shaken espresso at Ortaya Coffee & Matcha in downtown McKinney, Texas — including rotating lattes poured from the tap.",
                 "provider":PROVIDER,
                 "areaServed":{"@type":"City","name":"McKinney","address":{"@type":"PostalAddress","addressLocality":"McKinney","addressRegion":"TX","postalCode":"75069","addressCountry":"US"}},
                 "url":f"{ORIGIN}/coffee-mckinney"}, ensure_ascii=False), bld("Coffee","coffee-mckinney")])

# ---- detail 2: matcha, hot or iced ----
main = '''
<section class="pagehero">
  <div class="wrap">
    ''' + crumb("Matcha") + '''
    <p class="kicker">Matcha</p>
    <h1>Whisked, hot or iced.</h1>
    <p class="lead">Finely ground green tea whisked into water — the plain way and the sweet way, built to your order at the bar.</p>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="spread">
      <div class="prose">
        <p>Matcha is green tea leaves ground to a fine powder and whisked into water — the shop's own description of the practice. Served that way, hot or over ice, it's clean and bright.</p>
        <div class="pull">Curious about matcha? It's finely ground green tea leaves whisked into water. Try it hot or iced.</div>
        <p>The sweet builds ride on the same base: fruit, foam, and a little sugar have all passed the counter — strawberry and mango-pomegranate among the recent ones. Sweet, grassy, strong, light: tell the bar which way you like it and they'll build to it.</p>
        <p>First cup or hundredth, nobody at Ortaya blinks at \"I'm new to matcha.\" A fair place to start: any matcha latte, sweetened halfway, iced.</p>
        <p class="ctas">
          <a class="btn" href="tel:+183****8712">Call (832) 807-8712</a>
          <a class="btn-ghost" href="/menu">See the menu</a>
        </p>
      </div>
      <div class="sidecard">
        <h3>New to matcha?</h3>
        <p>Say how you like it — sweet or bright, strong or light — and the bar will point you at the right cup.</p>
        <a class="btn" href="tel:+183****8712">Call the bar</a>
        <a class="btn-ghost" href="/contact">Get directions</a>
        <p style="margin-top:18px;margin-bottom:0"><a href="/coffee-mckinney\">Not a matcha person? The coffee page →</a></p>
      </div>
    </div>
  </div>
</section>

<section class="band dark">
  <div class="wrap">
    <div class="mapgrid">
      <div class="mapframe">''' + MAP_IFRAME + '''</div>
      <div class="infocard">
        <h3>Find the matcha bar</h3>
        <dl>
          <dt>Address</dt><dd>110 N Tennessee St<br>McKinney, TX 75069</dd>
          <dt>Phone</dt><dd><a href="tel:+183****8712\">(832) 807-8712</a></dd>
          <dt>Email</dt><dd><a href="mailto:ortayacoffeematcha@gmail.com">ortayacoffeematcha@gmail.com</a></dd>
          <dt>Hours</dt><dd>7 a.m.–7 p.m., daily</dd>
        </dl>
      </div>
    </div>
  </div>
</section>
'''
pages["matcha-mckinney.html"] = head(
    "Matcha, Hot or Iced — Ortaya Coffee &amp; Matcha, McKinney TX",
    "Whisked matcha and sweet matcha builds at Ortaya Coffee &amp; Matcha in downtown McKinney, TX — hot or iced, plain or sweet, made to your taste. Open daily 7–7. Call (832) 807-8712.",
    "/matcha-mckinney",
    "Matcha, hot or iced — Ortaya, downtown McKinney",
    "Finely ground green tea whisked into water — hot or iced, plain or sweet builds. Inside the 1915 First National Bank building.",
    [json.dumps({"@context":"https://schema.org","@type":"Service","name":"Matcha — Hot or Iced","serviceType":"Matcha · Matcha lattes · Sweet matcha builds",
                 "description":"Whisked matcha the plain way and sweet matcha builds, hot or iced, at Ortaya Coffee & Matcha in downtown McKinney, Texas.",
                 "provider":PROVIDER,
                 "areaServed":{"@type":"City","name":"McKinney","address":{"@type":"PostalAddress","addressLocality":"McKinney","addressRegion":"TX","postalCode":"75069","addressCountry":"US"}},
                 "url":f"{ORIGIN}/matcha-mckinney"}, ensure_ascii=False), bld("Matcha","matcha-mckinney")])

# ---- contact ----
main = '''
<section class="pagehero">
  <div class="wrap">
    ''' + crumb("Visit &amp; contact") + '''
    <p class="kicker">Visit &amp; contact</p>
    <h1>Come find us in the bank.</h1>
    <p class="lead">Two floors of seating — the bank floor, upstairs, and out front — open 7 a.m. to 7 p.m., every day. The quickest line to the bar is the phone; for anything else, the form below lands at the shop.</p>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="spread">
      <div>
        <h2>Send a note</h2>
        <hr class="goldrule">
        <form class="cform" method="post" action="/contact">
          <div class="field"><label for="f-name">Your name</label><input id="f-name" name="name" required autocomplete="name"></div>
          <div class="field"><label for="f-phone">Phone (optional)</label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>
          <div class="field"><label for="f-email">Email (optional)</label><input id="f-email" name="email" type="email" autocomplete="email"></div>
          <div class="field"><label for="f-message">Message</label><textarea id="f-message" name="message" required></textarea></div>
          <p style="margin:0"><button class="btn" type="submit">Send it</button></p>
          <p class="fine">Your note goes straight to the shop and nothing else. No newsletters, no spam, no lists.</p>
        </form>
      </div>
      <div class="sidecard">
        <h3>The shop</h3>
        <dl style="margin:0;font-size:15px;color:#525a46">
          <dt style="font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:#7d6a37;margin-top:14px">Address</dt>
          <dd style="margin:4px 0 0">110 N Tennessee St<br>McKinney, TX 75069 — inside the historic 1915 First National Bank building</dd>
          <dt style="font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:#7d6a37;margin-top:14px">Phone</dt>
          <dd style="margin:4px 0 0"><a href="tel:+183****8712">(832) 807-8712</a></dd>
          <dt style="font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:#7d6a37;margin-top:14px">Email</dt>
          <dd style="margin:4px 0 0"><a href="mailto:ortayacoffeematcha@gmail.com">ortayacoffeematcha@gmail.com</a></dd>
          <dt style="font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:#7d6a37;margin-top:14px">Find online</dt>
          <dd style="margin:4px 0 0"><a href="https://www.instagram.com/ortayacoffee/" rel="noopener">Instagram</a></dd>
          <dt style="font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:#7d6a37;margin-top:14px">Hours</dt>
          <dd style="margin:4px 0 0">7:00 a.m. – 7:00 p.m.<br>seven days a week</dd>
        </dl>
      </div>
    </div>
  </div>
</section>

<section class="band dark">
  <div class="wrap">
    <div class="mapframe" style="min-height:420px">''' + MAP_IFRAME + '''</div>
  </div>
</section>
'''
pages["contact.html"] = head(
    "Visit &amp; Contact — Ortaya Coffee &amp; Matcha, McKinney TX",
    "Visit Ortaya Coffee &amp; Matcha at 110 N Tennessee St, McKinney, TX 75069 — call (832) 807-8712, email ortayacoffeematcha@gmail.com, or send a note with the contact form. Open daily 7–7.",
    "/contact",
    "Visit &amp; contact — Ortaya, downtown McKinney",
    "110 N Tennessee St, inside the 1915 First National Bank building — call (832) 807-8712 or send the shop a note. Directions, phone, email, and a map.",
    [json.dumps({"@context":"https://schema.org","@type":"ContactPage","name":"Visit & Contact — Ortaya Coffee & Matcha","url":f"{ORIGIN}/contact",
                 "about":PROVIDER}, ensure_ascii=False), bld("Visit & Contact","contact")])

# ---- privacy ----
main = '''
<section class="pagehero">
  <div class="wrap">
    ''' + crumb("Privacy") + '''
    <p class="kicker">Privacy</p>
    <h1>Plain-words privacy.</h1>
    <p class="lead">This site belongs to Ortaya Coffee &amp; Matcha, a coffee and matcha shop in McKinney, Texas. It collects as little as it can — here's all of it.</p>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="spread">
      <div class="prose">
        <h2>What the form collects</h2>
        <hr class="goldrule">
        <p>The contact form takes your name and message, plus an optional phone number and email — nothing else. It sends that to the shop so the shop can answer you. The note is kept only as long as it takes to reply and settle the matter, and it isn't added to any list.</p>
        <h2>No trackers</h2>
        <hr class="goldrule">
        <p>No analytics scripts, no advertising pixels, no third-party cookies. The site runs on one stylesheet and nothing that watches you. Nothing is sold, shared, or traded.</p>
        <h2>Questions</h2>
        <hr class="goldrule">
        <p>Write to <a href="mailto:ortayacoffeematcha@gmail.com">ortayacoffeematcha@gmail.com</a> or call <a href="tel:+183****8712">(832) 807-8712</a> — a person reads it. If anything here changes, this page and its date change with it.</p>
        <p class="fine">Effective {BUILT}.</p>
      </div>
      <div class="sidecard">
        <h3>The short version</h3>
        <p>Name + message (phone/email optional) → sent to the shop → kept until answered → gone. No trackers, no cookies, no lists, nothing sold.</p>
        <a class="btn-ghost" href="/contact">Send a note</a>
      </div>
    </div>
  </div>
</section>
'''.replace("{BUILT}", BUILT)
pages["privacy.html"] = head(
    "Privacy Policy — Ortaya Coffee &amp; Matcha, McKinney TX",
    "Plain-words privacy for the Ortaya Coffee &amp; Matcha website — what the contact form collects, and the fact that no trackers or cookies are set. Ortaya Coffee &amp; Matcha, McKinney, Texas.",
    "/privacy",
    "Privacy Policy — Ortaya Coffee &amp; Matcha",
    "Name + message go to the shop and nowhere else. No trackers, no cookies, nothing sold.",
    [json.dumps({"@context":"https://schema.org","@type":"WebPage","name":"Privacy Policy — Ortaya Coffee & Matcha","url":f"{ORIGIN}/privacy"}, ensure_ascii=False), bld("Privacy","privacy")])

# ---- 404 ----
main = '''
<section class="utilband">
  <div class="wrap">
    <h1>That page isn't here.</h1>
    <p>Head back to the home page, look at the menu, or call the shop — (832) 807-8712.</p>
    <p style="margin-top:30px">
      <a class="btn" href="/">Home</a>&nbsp;&nbsp;
      <a class="btn-ghost" href="/menu">Menu</a>&nbsp;&nbsp;
      <a class="btn-ghost" href="/contact">Contact</a>
    </p>
  </div>
</section>
'''
pages["404.html"] = head(
    "Page not found — Ortaya Coffee &amp; Matcha, McKinney TX",
    "That page isn't here — head back to the Ortaya Coffee & Matcha home page or the menu. Coffee, matcha, and pastries in McKinney, Texas.",
    "/404",
    "Page not found — Ortaya Coffee &amp; Matcha",
    "That page isn't here — head back to the home page or the menu, or call the shop.",
    [])

# ---- thanks ----
main = '''
<section class="utilband">
  <div class="wrap">
    <h1>Message sent — thank you.</h1>
    <p>Your note is on its way to the shop. We'll get back to you as soon as we can — or call (832) 807-8712 and skip the wait.</p>
    <p style="margin-top:30px">
      <a class="btn" href="/">Back to the home page</a>&nbsp;&nbsp;
      <a class="btn-ghost" href="/menu">See the menu</a>
    </p>
  </div>
</section>
'''
pages["thanks.html"] = head(
    "Message sent — Ortaya Coffee &amp; Matcha, McKinney TX",
    "Your message is on its way to Ortaya Coffee & Matcha in McKinney, Texas. Coffee, matcha, and pastries at 110 N Tennessee St — call (832) 807-8712.",
    "/thanks",
    "Message sent — Ortaya Coffee &amp; Matcha",
    "Thanks for writing — the shop will get back to you as soon as it can.",
    [])

for fname, html in pages.items():
    out = os.path.join(PUB, fname)
    open(out, "w", encoding="utf-8").write(html)
    print("wrote", fname, os.path.getsize(out), "B")

# ---- sitemap + robots ----
loc_paths = ["/", "/menu", "/coffee-mckinney", "/matcha-mckinney", "/contact", "/privacy", "/thanks"]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for p in loc_paths:
    sm += f'  <url><loc>{ORIGIN}{p}</loc><lastmod>{BUILT}</lastmod></url>\n'
sm += "</urlset>\n"
open(os.path.join(PUB, "sitemap.xml"), "w").write(sm)
open(os.path.join(PUB, "robots.txt"), "w").write(
    f"User-agent: *\nDisallow: /open\nDisallow: /pixel.gif\nSitemap: {ORIGIN}/sitemap.xml\n")
print("wrote sitemap.xml + robots.txt")
