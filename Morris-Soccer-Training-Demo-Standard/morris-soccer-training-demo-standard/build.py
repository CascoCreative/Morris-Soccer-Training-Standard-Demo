"""Builds the 4 pages from shared header/footer. Run: python3 build.py
Edit page content below; header, footer and banner are shared."""
import json

BASE = "https://morris-soccer-training-demo-standard.morrissportssites.workers.dev/"
LIVE = "https://morris-soccer-training.morrissportssites.workers.dev/"
PHONE, PHONE_TEL, EMAIL = "(207) 239-4880", "+12072394880", "morris3ryan@gmail.com"

ARR = '<svg class="arr" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><path d="M5 12h14M13 5l7 7-7 7"/></svg>'
STAR = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2l3.1 6.6 7.2.9-5.3 5 1.4 7.1L12 18.1 5.6 21.6 7 14.5 1.7 9.5l7.2-.9z"/></svg>'
I_MAIL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="m22 7-8.991 5.727a2 2 0 0 1-2.009 0L2 7"/><rect x="2" y="4" width="20" height="16" rx="2"/></svg>'
I_PHONE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M13.832 16.568a1 1 0 0 0 1.213-.303l.355-.465A2 2 0 0 1 17 15h3a2 2 0 0 1 2 2v3a2 2 0 0 1-2 2A18 18 0 0 1 2 4a2 2 0 0 1 2-2h3a2 2 0 0 1 2 2v3a2 2 0 0 1-.8 1.6l-.468.351a1 1 0 0 0-.292 1.233 14 14 0 0 0 6.392 6.384"/></svg>'
I_PIN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M20 10c0 4.993-5.539 10.193-7.399 11.799a1 1 0 0 1-1.202 0C9.539 20.193 4 14.993 4 10a8 8 0 0 1 16 0"/><circle cx="12" cy="10" r="3"/></svg>'
I_INFO = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M12 16v-4M12 8h.01"/></svg>'
I_DL = '<svg class="arr" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><path d="M12 3v12M6 11l6 6 6-6M5 21h14"/></svg>'

NAV = [("index.html", "Home"), ("training.html", "Training"), ("about.html", "About"), ("book.html", "Book")]

LD_BUSINESS = {
  "@context": "https://schema.org", "@type": "LocalBusiness",
  "name": "Morris Soccer Training",
  "description": "Private individual and small-group soccer training for ages 8-16 in Portland, Maine and nearby areas.",
  "url": BASE, "image": BASE + "action.jpg",
  "telephone": "+1-207-239-4880", "email": EMAIL,
  "founder": {"@type": "Person", "name": "Ryan Morris"},
  "areaServed": {"@type": "City", "name": "Portland", "containedInPlace": {"@type": "State", "name": "Maine"}},
  "priceRange": "$20-$50", "paymentAccepted": "Cash, Venmo, Zelle",
}


def head(page, title, desc, extra_ld=None, preload=""):
    ld = [LD_BUSINESS] + ([extra_ld] if extra_ld else [])
    lds = "".join(f'<script type="application/ld+json">{json.dumps(x)}</script>\n' for x in ld)
    url = BASE + ("" if page == "index.html" else page)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<!-- Demo site: kept out of search results so it doesn't compete with the live site. -->
<meta name="robots" content="noindex, nofollow">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}action.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta name="theme-color" content="#1a1213">
<link rel="preload" href="fonts/barlow-condensed-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>
{preload}<link rel="stylesheet" href="site.css">
<script>document.documentElement.classList.add("js")</script>
{lds}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="demo-bar">Standard plan demo by <a href="https://cascocreative.com" target="_blank" rel="noopener">Casco Creative</a>. Reviews shown are samples. <a href="{LIVE}">See the live site</a></div>
{header(page)}
<main id="main">
"""


def header(page):
    def links(cls):
        return "\n".join(
            f'<a href="{h}"{" aria-current=\"page\"" if h == page else ""}>{t}</a>' for h, t in NAV)
    return f"""<header class="site-head">
  <div class="wrap bar">
    <a href="index.html" class="brand"><img class="brand-mark" src="favicon.svg" alt="" width="28" height="28">Morris <span>Soccer</span> Training</a>
    <nav class="nav-desk" aria-label="Main">
{links("d")}
    </nav>
    <a href="book.html" class="btn btn-sm">Book<span class="xs-hide">a Session</span></a>
  </div>
  <nav class="nav-mob" aria-label="Pages">
{links("m")}
  </nav>
</header>"""


FOOT = f"""</main>
<footer class="foot">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <p class="foot-name">Morris <span>Soccer</span> Training</p>
        <p style="margin-top:.6rem;max-width:22rem">Private soccer training for ages 8-16. Portland, Maine and vicinity.</p>
      </div>
      <div>
        <h4>Pages</h4>
        <ul>{"".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)}</ul>
      </div>
      <div>
        <h4>Contact</h4>
        <ul>
          <li><a href="tel:{PHONE_TEL}">{PHONE}</a></li>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li><a href="price-sheet.pdf" download>Price sheet (PDF)</a></li>
        </ul>
      </div>
    </div>
    <div class="foot-base">
      <span>&copy; <span id="year">2026</span> Morris Soccer Training</span>
      <span>Site by <a href="https://cascocreative.com" target="_blank" rel="noopener">Casco Creative</a></span>
    </div>
  </div>
</footer>
<script src="site.js" defer></script>
</body>
</html>
"""


def cta(title="Ready to train?", text="Tell me about your player and what you want to work on. I'll get back to you to set up a time."):
    return f"""
<section class="cta">
  <div class="stripes" aria-hidden="true"></div>
  <div class="wrap">
    <div class="rv">
      <h2 class="display">{title}</h2>
      <p style="margin-top:1rem">{text}</p>
    </div>
    <div class="rv" style="--d:.15s"><a href="book.html" class="btn btn-lg">Book a Session {ARR}</a></div>
  </div>
</section>"""


def page_hero(num, eyebrow, h1, lead, img=None):
    ph = (f'<div class="ph-img"><img src="{img[0]}" alt="{img[1]}" width="{img[2]}" height="{img[3]}" '
          f'style="object-position:{img[4]}" fetchpriority="high"></div>') if img else ""
    return f"""
<section class="page-hero{' has-img' if img else ''}">{ph}
  <div class="stripes" aria-hidden="true"></div>
  <span class="big-num" aria-hidden="true">{num}</span>
  <div class="wrap">
    <p class="eyebrow load">{eyebrow}</p>
    <h1 class="display load" style="--d:.1s">{h1}</h1>
    <p class="lead load" style="--d:.25s">{lead}</p>
  </div>
</section>"""


# ---------------- HOME ----------------
REVIEWS = [
    ("My son went from nervous on the ball to asking for it every game. Ryan keeps sessions focused and fun, and he explains the why behind every drill.",
     "Sample parent", "Parent of a 12-year-old"),
    ("The 1v1 defending work was exactly what I needed before high school tryouts. He's played at a high level, and it shows in how he coaches.",
     "Sample player", "High school player, 15"),
    ("Small group sessions are a great value. My daughter trains with a few teammates and gets real touches the whole time, not standing in lines.",
     "Sample parent", "Parent of a 10-year-old"),
]


def reviews_html():
    cards = ""
    for i, (q, who, role) in enumerate(REVIEWS):
        cards += f"""
      <figure class="review rv" style="--d:{i*0.12:.2f}s">
        <span class="q" aria-hidden="true">&ldquo;</span>
        <div class="stars" role="img" aria-label="5 out of 5 stars (sample)">{STAR*5}</div>
        <blockquote><p>{q}</p></blockquote>
        <figcaption><span class="who">{who}<small>{role}</small></span><span class="tag">Sample</span></figcaption>
      </figure>"""
    return f"""
<section class="sec sec-alt" aria-labelledby="rev-h">
  <div class="wrap">
    <div class="sec-head">
      <div><p class="eyebrow rv">Reviews</p><h2 id="rev-h" class="display rv" style="--d:.08s">What families <span class="accent">say</span></h2></div>
    </div>
    <p class="sample-note rv">{I_INFO}<span><strong>Sample reviews.</strong> This is a demo of the Standard plan. These reviews are placeholders written for the demo, not real clients. On a client's site, this section shows their real reviews.</span></p>
    <div class="reviews">{cards}
    </div>
  </div>
</section>"""


home = head("index.html",
            "Morris Soccer Training | Private Soccer Training in Portland, Maine",
            "Private individual and small-group soccer training for ages 8-16 in Portland, Maine. Coached by Union College defender Ryan Morris.",
            preload='<link rel="preload" href="hero-phone.webp" as="image" media="(max-width:639px)">\n') + f"""
<section class="hero">
  <div class="stripes" aria-hidden="true"></div>
  <div class="wrap hero-inner">
    <div class="hero-text">
      <p class="eyebrow load">Ages 8-16 &middot; All skill levels</p>
      <h1 class="display" style="margin-top:1rem">
        <span class="ln"><span style="--d:.05s">Private Soccer</span></span>
        <span class="ln"><span style="--d:.17s">Training in</span></span>
        <span class="ln"><span class="accent" style="--d:.29s">Portland, Maine</span></span>
      </h1>
      <p class="lead load" style="--d:.5s">One-on-one and small-group sessions with Ryan Morris, a college defender at Union College. I come to a field near you.</p>
      <div class="hero-actions load" style="--d:.65s">
        <a href="book.html" class="btn btn-lg">Book a Session {ARR}</a>
        <a href="training.html" class="btn btn-lg btn-ghost">See Training</a>
      </div>
      <ul class="hero-meta load" style="--d:.8s"><li>From $20</li><li>60-90 min</li><li>Groups up to 6</li></ul>
    </div>
  </div>
  <div class="hero-photo">
    <picture>
      <source media="(max-width:639px)" srcset="hero-phone.webp" width="800" height="840">
      <img src="hero.webp" alt="Ryan Morris dribbling the ball in a Union College match" width="1600" height="1066" fetchpriority="high">
    </picture>
  </div>
  <div class="scroll-cue" aria-hidden="true">Scroll<i></i></div>
</section>

<div class="ticker" aria-hidden="true"><div class="ticker-track">
  {"".join(f"<span>{t}</span>" for t in ["Individual training","Small groups","Film review","Recruiting advising","Highlight videos","Ages 8-16","Portland, Maine"]*2)}
</div></div>

<section class="sec" aria-labelledby="cred-h">
  <div class="wrap">
    <div class="sec-head">
      <div><p class="eyebrow rv">The coach</p><h2 id="cred-h" class="display rv" style="--d:.08s">Learn from a <span class="accent">college</span> player</h2></div>
      <p class="lead rv" style="--d:.16s">7+ years of ECNL and MLS Next, and now starting on Union College's back line. Your player trains with someone who has done it recently.</p>
    </div>
    <dl class="stat-strip rv">
      <div><dt>College games played</dt><dd><span data-count="29">29</span></dd></div>
      <div><dt>College starts</dt><dd><span data-count="24">24</span></dd></div>
      <div><dt>College minutes</dt><dd><span data-count="2000">2,000</span><em>+</em></dd></div>
      <div><dt>Years in ECNL &amp; MLS Next</dt><dd><span data-count="7">7</span><em>+</em></dd></div>
    </dl>
    <a href="about.html" class="text-link rv">More about Ryan {ARR}</a>
  </div>
</section>

<section class="sec sec-alt" aria-labelledby="svc-h">
  <div class="wrap">
    <div class="sec-head">
      <div><p class="eyebrow rv">Training</p><h2 id="svc-h" class="display rv" style="--d:.08s">Pick your <span class="accent">session</span></h2></div>
      <p class="lead rv" style="--d:.16s">Every session is 60 to 90 minutes. Bring cleats and water. I bring the rest.</p>
    </div>
    <ul class="cards">
      <li class="card rv"><span class="num">01</span><h3>Individual Training</h3><p class="price">$40</p><p class="detail">One-on-one sessions built around your game.</p></li>
      <li class="card rv" style="--d:.1s"><span class="num">02</span><h3>Small Group Training</h3><p class="price">$20<small>per person</small></p><p class="detail">Up to 6 players. Train alongside teammates or friends.</p></li>
      <li class="card rv" style="--d:.2s"><span class="num">03</span><h3>Highlight Video Making</h3><p class="price">$50</p><p class="detail">An edited highlight video for players building a recruiting profile.</p></li>
    </ul>
    <a href="training.html" class="text-link rv">All services and add-ons {ARR}</a>
  </div>
</section>

<section class="sec" aria-labelledby="near-h">
  <div class="wrap split">
    <figure class="map rv-img"><svg viewBox="0 0 600 498" role="img" aria-label="Map of the Portland, Maine area, including South Portland, Westbrook, Falmouth, Cape Elizabeth, Scarborough, Gorham and Yarmouth">
<defs><pattern id="g" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" class="m-grid"/></pattern>
<radialGradient id="glow"><stop offset="0" stop-color="#e0566b" stop-opacity=".32"/><stop offset="1" stop-color="#e0566b" stop-opacity="0"/></radialGradient></defs>
<rect width="600" height="498" class="m-sea"/>
<path d="M510.4,25.9 L494.4,31.4 L481.3,33.3 L469.4,38.6 L406.9,105.3 L380.9,121.1 L349.6,190.4 L313.0,215.7 L313.8,237.3 L319.5,260.6 L321.3,275.3 L308.5,292.3 L292.0,298.6 L255.8,298.0 L255.8,310.3 L290.7,314.6 L322.1,312.8 L346.9,323.6 L362.3,365.9 L362.1,384.0 L356.6,435.6 L354.1,446.3 L335.7,449.7 L305.0,465.1 L287.8,469.0 L296.7,446.3 L274.2,453.3 L248.9,490.5 L237.8,498.0 L230.0,498.0 L227.4,467.5 L209.5,465.6 L187.5,482.2 L176.0,498.0 L0.0,498.0 L0.0,0.0 L552.4,0.0 L540.0,10.0 L510.4,25.9ZM588.6,104.8 L600.0,86.6 L600.0,137.2 L589.3,147.3 L567.1,149.5 L588.6,104.8ZM579.2,0.0 L598.1,0.0 L592.3,4.8 L576.0,2.3 L579.2,0.0Z" class="m-land"/><rect width="600" height="498" fill="url(#g)"/><path d="M510.4,25.9 L494.4,31.4 L481.3,33.3 L469.4,38.6 L406.9,105.3 L380.9,121.1 L349.6,190.4 L313.0,215.7 L313.8,237.3 L319.5,260.6 L321.3,275.3 L308.5,292.3 L292.0,298.6 L255.8,298.0 L255.8,310.3 L290.7,314.6 L322.1,312.8 L346.9,323.6 L362.3,365.9 L362.1,384.0 L356.6,435.6 L354.1,446.3 L335.7,449.7 L305.0,465.1 L287.8,469.0 L296.7,446.3 L274.2,453.3 L248.9,490.5 L237.9,498.0M230.0,498.0 L227.4,467.5 L209.5,465.6 L187.5,482.2 L176.0,498.0M552.4,0.0 L540.0,10.0 L510.4,25.9M588.6,104.8 L600.0,86.6M600.0,137.2 L589.3,147.3 L567.1,149.5 L588.6,104.8M598.1,0.0 L592.3,4.8 L576.0,2.3 L579.2,0.0" class="m-coast"/>
<circle cx="291.8" cy="283.7" r="190" fill="url(#glow)"/>
<circle cx="291.8" cy="283.7" r="120" class="m-ring"/><circle cx="291.8" cy="283.7" r="240" class="m-ring"/>
<text x="455" y="300" class="m-sea-lbl">Casco Bay</text>
<circle cx="310.9" cy="312.9" r="2.5" class="m-dot"/><text x="303.9" y="326.9" text-anchor="end">South Portland</text><circle cx="154.8" cy="254.0" r="2.5" class="m-dot"/><text x="154.8" y="242" text-anchor="middle">Westbrook</text><circle cx="309.6" cy="166.8" r="2.5" class="m-dot"/><text x="316.6" y="170.8" text-anchor="start">Falmouth</text><circle cx="360.0" cy="442.1" r="2.5" class="m-dot"/><text x="367.0" y="446.1" text-anchor="start">Cape Elizabeth</text><circle cx="214.0" cy="418.2" r="2.5" class="m-dot"/><text x="221.0" y="422.2" text-anchor="start">Scarborough</text><circle cx="67.0" cy="249.8" r="2.5" class="m-dot"/><text x="74.0" y="253.8" text-anchor="start">Gorham</text><circle cx="376.0" cy="48.8" r="2.5" class="m-dot"/><text x="383.0" y="52.8" text-anchor="start">Yarmouth</text>
<circle cx="291.8" cy="283.7" r="9" class="m-pulse"/><circle cx="291.8" cy="283.7" r="6" class="m-pin"/>
<text x="279.8" y="273.7" text-anchor="end" class="m-main">Portland</text>
</svg><figcaption>Portland and nearby towns</figcaption></figure>
    <div>
      <p class="eyebrow rv">Where we train</p>
      <h2 id="near-h" class="display rv" style="--d:.08s">I come to <span class="accent">you</span></h2>
      <p class="lead rv" style="--d:.16s;margin-top:1.25rem">Based in Portland, Maine. I'm flexible on location and happy to meet at a field near you.</p>
      <p class="area rv" style="--d:.24s">{I_PIN}<span>Portland, ME and vicinity</span></p>
    </div>
  </div>
</section>
{reviews_html()}
{cta()}
""" + FOOT


# ---------------- TRAINING ----------------
SERVICES = [
    ("Individual Training", "$40", "per session", "One-on-one sessions built around your game. We focus on what you need most, whether that's first touch, 1v1 moves, finishing or defending."),
    ("Small Group Training", "$20", "per person", "Up to 6 players per group. A good fit for teammates or friends who want to train together and split the cost."),
    ("Highlight Video Making", "$50", "per video", "For players building a recruiting profile. I edit your game film into a highlight video you can send to college coaches."),
    ("Film Review", "Add-on", "price varies", "Usually added to a session. We go through your game film together and turn what we see into things to work on. Ask about price when you book."),
    ("College Recruiting Advising", "Add-on", "price varies", "Usually added to a session. Guidance on the recruiting process from someone who just went through it. Ask about price when you book."),
]
svc_html = "".join(f"""
      <li class="svc rv" style="--d:{min(i,3)*0.06:.2f}s">
        <span class="idx" aria-hidden="true">0{i+1}</span>
        <div><h3>{n}</h3><p>{d}</p></div>
        <p class="price">{p}<small>{u}</small></p>
      </li>""" for i, (n, p, u, d) in enumerate(SERVICES))

training = head("training.html",
                "Training and Prices | Morris Soccer Training, Portland, Maine",
                "Individual soccer training $40, small groups $20 per person, highlight videos $50, plus film review and recruiting advising. Portland, Maine.") + page_hero(
    "01", "Training", 'Sessions <span class="accent">&amp;</span> prices',
    "Individual and small-group training for ages 8-16 and every skill level, plus film and recruiting help for older players.",
    ("union-26.webp", "Ryan Morris on the field for Union College", 1206, 800, "62% 40%")) + f"""

<section class="sec" aria-labelledby="list-h">
  <div class="wrap">
    <h2 id="list-h" class="display rv" style="font-size:clamp(2.25rem,6vw,3.25rem);margin:0 0 2rem">Services</h2>
    <ul class="svc-list">{svc_html}
    </ul>
    <dl class="stat-strip rv" style="margin-top:2.5rem">
      <div><dt>Session length</dt><dd>60-90<em> min</em></dd></div>
      <div><dt>Max group size</dt><dd><span data-count="6">6</span></dd></div>
      <div><dt>Ages</dt><dd>8-16</dd></div>
      <div><dt>What to bring</dt><dd style="font-size:clamp(1.75rem,5vw,2.25rem);line-height:1.05">Cleats + water</dd></div>
    </dl>
  </div>
</section>

<section class="sec sec-alt" aria-labelledby="vid-h">
  <div class="wrap video-block">
    <div>
      <p class="eyebrow rv">Highlight videos</p>
      <h2 id="vid-h" class="display rv" style="--d:.08s">See one I <span class="accent">made</span></h2>
      <p class="lead rv" style="--d:.16s;margin-top:1.25rem">I made and edited this one for myself during my own recruiting process. Yours gets the same treatment for $50.</p>
    </div>
    <div class="video-frame rv" style="--d:.1s">
      <iframe src="https://www.youtube-nocookie.com/embed/LEbZ-WEw_Oo" title="Ryan Morris season highlights, edited by Ryan Morris" loading="lazy" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
    </div>
  </div>
</section>

<section class="sec" aria-label="Price sheet">
  <div class="wrap">
    <div class="pdf-card rv">
      <div><h3>Price sheet</h3><p>Every service and price on one page. Save it or send it to another parent.</p></div>
      <a href="price-sheet.pdf" class="btn btn-lg" download>Download PDF {I_DL}</a>
    </div>
    <p class="area rv">{I_PIN}<span>Portland, Maine area. I'm flexible on location and happy to meet near you.</span></p>
  </div>
</section>
{cta()}
""" + FOOT


# ---------------- ABOUT ----------------
about = head("about.html",
             "About Ryan Morris | Morris Soccer Training, Portland, Maine",
             "Ryan Morris is a defender at Union College with five years of ECNL and two years of MLS Next. He trains players ages 8-16 in Portland, Maine.") + page_hero(
    "02", "About the coach", 'Ryan <span class="accent">Morris</span>',
    "Defender, No. 4, Union College men's soccer. I train young players in the Portland, Maine area.",
    ("rising.webp", "Ryan Morris on the ball for Phoenix Rising", 800, 1000, "50% 15%")) + f"""

<section class="sec" aria-labelledby="col-h">
  <div class="wrap split">
    <div class="frame rv-img"><img src="media-day.webp" alt="Ryan Morris holding a ball in his Union College No. 4 jersey" width="800" height="1000" loading="lazy"></div>
    <div>
      <p class="eyebrow rv">College soccer</p>
      <h2 id="col-h" class="display rv" style="--d:.08s">Union <span class="accent">College</span></h2>
      <p class="lead rv" style="--d:.16s;margin-top:1.25rem">Defender, No. 4. Sophomore on the Union College men's soccer team.</p>
      <dl class="stat-strip rv" style="margin-top:2rem;--d:.2s">
        <div><dt>Games played</dt><dd><span data-count="29">29</span></dd></div>
        <div><dt>Games started</dt><dd><span data-count="24">24</span></dd></div>
        <div><dt>Minutes</dt><dd><span data-count="2000">2,000</span><em>+</em></dd></div>
        <div><dt>Goal</dt><dd><span data-count="1">1</span></dd></div>
      </dl>
      <a class="roster rv" href="https://unionathletics.com/sports/mens-soccer/roster/ryan-morris/39022" target="_blank" rel="noopener noreferrer">View my college roster profile {ARR}</a>
    </div>
  </div>
</section>

<section class="sec sec-alt" aria-labelledby="hist-h">
  <div class="wrap split">
    <div>
      <p class="eyebrow rv">Playing history</p>
      <h2 id="hist-h" class="display rv" style="--d:.08s">Before <span class="accent">college</span></h2>
      <p class="lead rv" style="--d:.16s;margin-top:1.25rem">7+ years of ECNL and MLS Next with Phoenix Rising, plus high school soccer.</p>
    </div>
    <ol class="timeline">
      <span class="fill" aria-hidden="true"></span>
      <li class="rv-l"><p class="when">High school</p><h3>Team captain</h3><p>Two years with the Eagles at Sandra Day O'Connor High School.</p></li>
      <li class="rv-l" style="--d:.1s"><p class="when">ECNL &middot; 5 years</p><h3>All-Conference first team</h3><p>Five years of ECNL at Phoenix Rising.</p></li>
      <li class="rv-l" style="--d:.2s"><p class="when">MLS Next &middot; 2 years</p><h3>Phoenix Rising</h3><p>Two years with Phoenix Rising MLS Next.</p></li>
      <li class="rv-l" style="--d:.3s"><p class="when">Now</p><h3>Union College</h3><p>Defender on the men's soccer team.</p></li>
    </ol>
  </div>
</section>

<section class="sec" aria-labelledby="potg-h">
  <div class="wrap split flip">
    <figure class="frame potg rv-img"><img src="potg.webp" alt="Union College men's soccer graphic: Player of the Game vs. St. Lawrence, Ryan Morris, defender" width="700" height="875" loading="lazy"></figure>
    <div>
      <p class="eyebrow rv">Recognition</p>
      <h2 id="potg-h" class="display rv" style="--d:.08s">Player of <span class="accent">the game</span></h2>
      <p class="lead rv" style="--d:.16s;margin-top:1.25rem">Named Player of the Game by Union College men's soccer against St. Lawrence.</p>
    </div>
  </div>
</section>
{cta("Train with Ryan", "Individual and small-group sessions in the Portland area for ages 8-16.")}
""" + FOOT


# ---------------- BOOK ----------------
FAQ = [
    ("What ages and skill levels do you train?", "Players ages 8 to 16, at any skill level of youth soccer, from new players to competitive club players."),
    ("How long is a session?", "60 to 90 minutes."),
    ("What should my player bring?", "Just cleats and water. I bring all the other equipment."),
    ("Where do sessions happen?", "Around Portland, Maine. I'm flexible on location and happy to meet at a field near you."),
    ("How big are the small groups?", "Up to 6 players. Small group training is $20 per person."),
    ("How much does training cost?", "Individual training is $40. Small group training is $20 per person. Highlight videos are $50. Film review and college recruiting advising are add-ons, and the price varies, so ask when you book."),
    ("How do I pay?", "Cash, Venmo or Zelle."),
    ("What's your cancellation policy?", "Please cancel at least 24 hours ahead. Sessions can also be cancelled because of bad weather."),
    ("Can you help with college recruiting?", "Yes. Recruiting advising and film review can be added to a session, and I make highlight videos for $50. I went through the recruiting process myself."),
]
faq_html = "".join(f"""
      <details class="rv" style="--d:{min(i,4)*0.05:.2f}s"><summary>{q}<span class="pm" aria-hidden="true"></span></summary><div class="ans"><p>{a}</p></div></details>""" for i, (q, a) in enumerate(FAQ))
FAQ_LD = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}

cal_days = "".join(
    f'<i class="{"pad" if d < 2 else ("sel" if d == 18 else ("on" if d in (5, 9, 11, 16, 23, 25, 30) else ""))}">{"" if d < 2 else d - 1}</i>'
    for d in range(33))

book = head("book.html",
            "Book a Session | Morris Soccer Training, Portland, Maine",
            "Book private or small-group soccer training in Portland, Maine. Send an inquiry, call (207) 239-4880, or read the FAQ.",
            extra_ld=FAQ_LD) + page_hero(
    "03", "Book", 'Book a <span class="accent">session</span>',
    "Pick a time online, or send an inquiry and I'll get back to you.") + f"""

<section class="sec" aria-labelledby="bk-h">
  <div class="wrap book-grid">
    <div>
      <h2 id="bk-h" class="display rv" style="font-size:clamp(2.25rem,6vw,3.25rem);margin:0 0 1.5rem">Pick a time</h2>
      <!-- BOOKING CALENDAR: demo preview.
           On a client site, replace this whole <div class="cal"> block with their
           Cal.com or Calendly embed code (or a "Pick a time" button linking to it). -->
      <div class="cal rv">
        <p class="cal-demo"><span class="pulse" aria-hidden="true"></span><span><strong>Booking system preview.</strong> On a live site, your Cal.com or Calendly calendar is embedded right here, so clients pick a time and book in a few taps. Booking is turned off on this demo.</span></p>
        <div class="cal-body" aria-hidden="true">
          <div class="cal-head"><b>Pick a day</b><span class="cal-nav"><i>&lsaquo;</i><i>&rsaquo;</i></span></div>
          <div class="cal-week">{"".join(f"<span>{d}</span>" for d in "SMTWTFS")}</div>
          <div class="cal-grid">{cal_days}</div>
          <div class="cal-times"><b>Available times</b><div>{"".join(f'<span class="slot{" sel" if i == 1 else ""}">{s}</span>' for i, s in enumerate(["3:30 PM", "4:30 PM", "5:30 PM", "6:30 PM"]))}</div></div>
          <span class="cal-btn">Confirm booking</span>
        </div>
      </div>
      <ul class="rows">
        <li class="row rv"><span class="ic">{I_MAIL}</span><span><span class="lbl">Email</span><span class="val"><a href="mailto:{EMAIL}">{EMAIL}</a></span></span></li>
        <li class="row rv" style="--d:.08s"><span class="ic">{I_PHONE}</span><span><span class="lbl">Phone</span><span class="val"><a href="tel:{PHONE_TEL}">{PHONE}</a></span></span></li>
        <li class="row rv" style="--d:.16s"><span class="ic">{I_PIN}</span><span><span class="lbl">Service area</span><span class="val">Portland, ME and vicinity</span></span></li>
      </ul>
    </div>

    <div>
      <h2 class="display rv" style="font-size:clamp(2.25rem,6vw,3.25rem);margin:0 0 1.5rem">Send an inquiry</h2>
      <form id="inquiry-form" class="rv" novalidate>
        <div class="field"><label for="f-name">Name</label><input type="text" id="f-name" name="name" autocomplete="name" maxlength="100"><p class="err" id="err-name"></p></div>
        <div class="field"><label for="f-email">Email</label><input type="email" id="f-email" name="email" inputmode="email" autocomplete="email" maxlength="255"><p class="err" id="err-email"></p></div>
        <div class="two">
          <div class="field"><label for="f-phone">Phone <span class="opt">(optional)</span></label><input type="tel" id="f-phone" name="phone" inputmode="tel" autocomplete="tel" maxlength="30"></div>
          <div class="field"><label for="f-age">Player age</label><input type="text" id="f-age" name="playerAge" inputmode="numeric" maxlength="2"></div>
        </div>
        <p class="err" id="err-phone" style="margin-top:-.75rem"></p>
        <p class="err" id="err-playerAge" style="margin-top:-.75rem"></p>
        <div class="field"><label for="f-message">Message</label><textarea id="f-message" name="message" rows="5" maxlength="1000" placeholder="Individual or group? What does your player want to work on?"></textarea><p class="err" id="err-message"></p></div>
        <div class="hp" aria-hidden="true"><label for="f-gotcha">Leave this empty</label><input type="text" id="f-gotcha" name="_gotcha" tabindex="-1" autocomplete="off"></div>
        <p class="err" id="form-error" role="alert"></p>
        <button type="submit" class="btn btn-block" id="submit-btn">Send Inquiry {ARR}</button>
      </form>
      <div class="sent" id="sent" role="status">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="m9 12 2 2 4-4"/></svg>
        <h3>Message sent</h3><p>Thanks for reaching out. I'll get back to you soon.</p>
        <button type="button" class="btn btn-sm btn-ghost" id="again-btn">Send another message</button>
      </div>
    </div>
  </div>
</section>

<section class="sec sec-alt" aria-labelledby="faq-h">
  <div class="wrap">
    <div class="sec-head">
      <div><p class="eyebrow rv">FAQ</p><h2 id="faq-h" class="display rv" style="--d:.08s">Good <span class="accent">questions</span></h2></div>
      <p class="lead rv" style="--d:.16s">Don't see yours? Call <a href="tel:{PHONE_TEL}">{PHONE}</a> or send an inquiry above.</p>
    </div>
    <div class="faq">{faq_html}
    </div>
  </div>
</section>
""" + FOOT

for name, html in [("index.html", home), ("training.html", training), ("about.html", about), ("book.html", book)]:
    open(name, "w").write(html)
print("built")
