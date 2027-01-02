"""Builds the service, market, guide and about pages, sitemap.xml and llms.txt.
Run from anywhere: python3 tools/build.py"""
import html, json, re, sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).parent))
from content import SERVICES, MARKETS, WHATSAPP, EMAIL, MARKETS_LINE
from guides import GUIDES, ABOUT
from guides2 import MORE_GUIDES
GUIDES = GUIDES[:1] + MORE_GUIDES + GUIDES[1:]

SITE = "https://nurexs.com"
V = "5"
UPDATED = "2027-01-02"
ARROW = '<span aria-hidden="true"><svg class="icon" viewBox="0 0 20 20"><path d="M4 16 16 4M6.5 4H16v9.5"/></svg></span>'
TOGGLE = '<button class="motion-toggle" type="button" hidden aria-label="Pause all motion" title="Pause all motion"><span aria-hidden="true"><svg class="icon" viewBox="0 0 20 20"><path class="icon-pause" d="M7 4v12M13 4v12"/><path class="icon-play" d="M6 3.5v13l10.5-6.5z"/></svg></span></button>'
ICON = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Ccircle cx='16' cy='16' r='13' fill='%23FF5A0A'/%3E%3C/svg%3E"
SIZES = {"clips": (900, 600), "product": (900, 600), "landing": (900, 600), "seo": (900, 600), "geo": (900, 600), "auto": (900, 600)}
ALTS = {"clips": "A podcast microphone on a boom arm next to headphones.",
        "product": "A prompt box generating a product scene with a bottle, orange segments and water.",
        "landing": "A laptop showing a product landing page.",
        "seo": "A search results list with a site moving up to first place under a magnifying glass.",
        "geo": "A phone showing an AI answer that recommends a brand.",
        "auto": "A row of black dominoes falling, one of them orange."}
SVC = {s["slug"]: s for s in SERVICES}
e = html.escape
pages = []  # (path, lastmod)


def wa(text):
    return f"https://wa.me/{WHATSAPP}?text={quote(text)}"


def media(key, eager=False):
    w, h = SIZES[key]
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<div class="media page-media"><img src="/assets/motion/{key}.jpg" width="{w}" height="{h}" alt="{e(ALTS[key])}" {load}>'
            f'<video muted loop playsinline preload="none" data-src="/assets/motion/{key}.mp4" aria-hidden="true" tabindex="-1"></video></div>')


def header():
    return ('<a class="skip-link" href="#main">Skip to content</a>\n'
            '<header class="site-header"><div class="container header-inner">'
            '<a class="wordmark" href="/" aria-label="Nurexs home">nurexs<span aria-hidden="true"></span></a>'
            '<nav aria-label="Main navigation"><a href="/#services">Services</a><a class="nav-work" href="/work/nurexs-com/">Work</a><a href="/guides/">Guides</a><a href="#contact">Contact</a></nav>'
            '</div></header>')


def footer():
    svc = "".join(f'<li><a href="/{s["slug"]}/">{e(s["name"])}</a></li>' for s in SERVICES)
    mk = "".join(f'<li><a href="/{m["slug"]}/">{e(m["name"].replace("the ", "").replace("United", "United"))}</a></li>' for m in MARKETS)
    gd = "".join(f'<li><a href="/guides/{g["slug"]}/">{e(short_title(g))}</a></li>' for g in GUIDES)
    return (f'<!--footer--><footer class="site-footer"><div class="container">'
            f'<div class="footer-grid">'
            f'<div class="footer-brand"><a class="wordmark" href="/" aria-label="Nurexs home">nurexs<span aria-hidden="true"></span></a>'
            f'<p>Video, web + automation by J. Working remotely with clients worldwide.</p>'
            f'<p><a href="mailto:{EMAIL}">{EMAIL}</a><br><a href="https://wa.me/{WHATSAPP}">WhatsApp</a></p></div>'
            f'<nav aria-label="Services"><h2>Services</h2><ul>{svc}</ul></nav>'
            f'<nav aria-label="Where we work"><h2>Where we work</h2><ul><li><a href="/worldwide/">Worldwide</a></li>{mk}</ul></nav>'
            f'<nav aria-label="Studio"><h2>Studio</h2><ul><li><a href="/about/">About</a></li><li><a href="/work/nurexs-com/">Work</a></li><li><a href="/worldwide/">Working remotely</a></li><li><a href="/guides/">All guides</a></li>{gd}</ul></nav>'
            f'</div></div></footer><!--/footer-->')


def short_title(g):
    if "short" in g: return g["short"]
    return {"what-is-geo": "What is GEO?", "n8n-vs-zapier-vs-make": "n8n vs Zapier vs Make", "podcast-to-short-clips": "Podcast to short clips", "get-recommended-by-chatgpt": "Get recommended by ChatGPT"}[g["slug"]]


def contact(heading="Start with one project.", topic=None):
    msg = f"Hi J, I would like to ask about {topic}." if topic else "Hi J, I would like to start a project."
    subject = quote(f"Project enquiry: {topic}" if topic else "Project enquiry")
    return (f'<section class="section container" id="contact" aria-labelledby="contact-title"><div class="contact-card cta-card reveal"><div class="contact-copy">'
            f'<p class="kicker">Let\'s work together</p><h2 id="contact-title">{heading}</h2>'
            f'<p class="intro">Tell me what you need and I\'ll send you a quote.</p>'
            f'<a class="email" href="mailto:{EMAIL}?subject={subject}">{EMAIL}</a>'
            f'<div class="contact-bottom"><div class="actions contact-actions">'
            f'<a class="button primary" href="mailto:{EMAIL}?subject={subject}">Email me {ARROW}</a>'
            f'<a class="button" href="{wa(msg)}">Chat on WhatsApp {ARROW}</a></div>'
            f'<p><strong>J from Nurexs</strong></p></div></div></div></section>')


def crumbs(items):
    html_ = '<nav class="crumbs" aria-label="Breadcrumb"><ol>' + "".join(
        (f'<li><a href="{u}">{e(n)}</a></li>' if u else f'<li aria-current="page">{e(n)}</li>') for n, u in items) + '</ol></nav>'
    ld = {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, **({"item": SITE + u} if u else {})} for i, (n, u) in enumerate(items)]}
    return html_, ld


def faq_block(faq):
    items = "".join(f'<details class="faq-item"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in faq)
    ld = {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
    return (f'<section class="section container narrow" aria-labelledby="faq-title"><p class="kicker">Questions</p>'
            f'<h2 id="faq-title">Good to know.</h2><div class="faq">{items}</div></section>'), ld


def related_cards(slugs, title="Works well with."):
    cards = "".join(f'<a class="link-card reveal" href="/{s}/"><h3>{e(SVC[s]["name"])}.</h3><p>{e(SVC[s]["card"])}</p>{ARROW}</a>' for s in slugs)
    return (f'<section class="section band" aria-labelledby="rel-title"><div class="container"><p class="kicker">Related</p>'
            f'<h2 id="rel-title">{title}</h2><div class="link-grid">{cards}</div></div></section>')


ORG = {"@id": SITE + "/#org"}


def page(path, title, desc, body, ld_items, lastmod=UPDATED, og_type="website", og_img=None):
    og_url, og_w, og_h = og_img or (f"{SITE}/og.jpg", 1200, 630)
    url = SITE + path
    ld = {"@context": "https://schema.org", "@graph": ld_items}
    doc = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#FBF9F4">
  <title>{e(title)}</title>
  <meta name="description" content="{e(desc)}">
  <link rel="canonical" href="{url}">
  <meta property="og:type" content="{og_type}">
  <meta property="og:title" content="{e(title)}">
  <meta property="og:description" content="{e(desc)}">
  <meta property="og:url" content="{url}">
  <meta property="og:site_name" content="Nurexs">
  <meta property="og:image" content="{og_url}">
  <meta property="og:image:width" content="{og_w}">
  <meta property="og:image:height" content="{og_h}">
  <link rel="alternate" type="application/rss+xml" title="Nurexs guides" href="/guides/feed.xml">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="{ICON}">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <link rel="preload" href="/assets/fonts/Inter-var.woff" as="font" type="font/woff" crossorigin>
  <link rel="stylesheet" href="/styles.css?v={V}">
  <script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body class="subpage">
  {header()}
  <main id="main">
{body}
  </main>
  {footer()}
  {TOGGLE}
  <script src="/main.js?v={V}"></script>
</body>
</html>
"""
    out = ROOT / path.strip("/") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(doc)
    pages.append((path, lastmod))


def hero(kicker, h1, intro, actions, art, crumb_html):
    return (f'<section class="page-hero container">{crumb_html}<div class="page-hero-grid"><div>'
            f'<p class="kicker">{kicker}</p><h1>{e(h1)}</h1><p class="intro">{e(intro)}</p>'
            f'<div class="actions">{actions}</div></div>{art}</div></section>')


def service_page(s):
    path = f'/{s["slug"]}/'
    ch, cld = crumbs([("Home", "/"), ("Services", "/#services"), (s["name"], None)])
    acts = (f'<a class="button primary" href="{wa("Hi J, I would like to ask about " + s["short"] + ".")}">Ask about {e(s["short"])} {ARROW}</a>'
            f'<a class="button" href="#how">How it works</a>')
    who = "".join(f'<li class="small-card reveal"><h3>{e(h)}.</h3><p>{e(p)}</p></li>' for h, p in s["who"])
    get = "".join(f"<li>{e(x)}</li>" for x in s["get"])
    steps = "".join(f'<li class="small-card reveal"><h3>{e(h)}</h3><p>{e(p)}</p></li>' for h, p in s["steps"])
    faq_html, fld = faq_block(s["faq"])
    mk = " · ".join(f'<a href="/{m["slug"]}/">{e(m["name"].replace("the ", ""))}</a>' for m in MARKETS)
    body = (hero("Service", s["h1"], s["intro"], acts, media(s["media"], True), ch) +
            f'<section class="section container" aria-labelledby="who-title"><p class="kicker">Clients</p><h2 id="who-title">Who it\'s for.</h2><ul class="card-row">{who}</ul></section>'
            f'<section class="section band" aria-labelledby="get-title"><div class="container split"><div><p class="kicker">What you get</p><h2 id="get-title">What\'s included.</h2>'
            f'<p class="intro">Every project is quoted after a short brief. Start small and scale up once it works.</p></div><ul class="checks">{get}</ul></div></section>'
            f'<section class="section container" id="how" aria-labelledby="how-title"><p class="kicker">How it works</p><h2 id="how-title">Three steps.</h2><ol class="work-steps steps-row">{steps}</ol>'
            f'<p class="markets">Working remotely with clients in {mk}.</p></section>'
            + faq_html + guide_links([g for g in GUIDES if s["slug"] in g["related"]]) + related_cards(s["related"]) + contact(topic=s["short"]))
    svc_ld = {"@type": "Service", "@id": SITE + path + "#service", "name": s["name"], "serviceType": s["name"], "description": s["desc"],
              "url": SITE + path, "provider": ORG, "areaServed": [{"@type": "Country", "name": m["name"].replace("the ", "")} for m in MARKETS]}
    web = {"@type": "WebPage", "@id": SITE + path, "url": SITE + path, "name": s["title"], "description": s["desc"], "isPartOf": {"@id": SITE + "/#website"}, "about": {"@id": SITE + path + "#service"}}
    page(path, s["title"], s["desc"], body, [web, svc_ld, cld, fld], og_img=(f'{SITE}/assets/motion/{s["media"]}.jpg', 900, 600))


def market_page(m):
    path = f'/{m["slug"]}/'
    nm = m["name"].replace("the ", "")
    ch, cld = crumbs([("Home", "/"), ("Worldwide", "/worldwide/"), (nm, None)])
    acts = (f'<a class="button primary" href="{wa("Hi J, I am in " + nm + " and would like to start a project.")}">Chat on WhatsApp {ARROW}</a>'
            f'<a class="button" href="#services-list">See services</a>')
    pts = "".join(f'<li class="small-card reveal"><h3>{e(h)}</h3><p>{e(p)}</p></li>' for h, p in m["points"])
    cards = "".join(f'<a class="link-card reveal" href="/{x}/"><h3>{e(SVC[x]["name"])}.</h3><p>{e(SVC[x]["card"])}</p>{ARROW}</a>' for x in m["services"])
    others = " · ".join(f'<a href="/{o["slug"]}/">{e(o["name"].replace("the ", ""))}</a>' for o in MARKETS if o is not m)
    body = (hero(f'Working with {e(nm)}', m["h1"], m["intro"], acts, media(SVC[m["services"][0]]["media"], True), ch) +
            f'<section class="section container" aria-labelledby="how-title"><p class="kicker">How we\'d work</p><h2 id="how-title">Remote, without the friction.</h2><ul class="card-row four">{pts}</ul></section>'
            f'<section class="section band" id="services-list" aria-labelledby="svc-title"><div class="container"><p class="kicker">Services</p><h2 id="svc-title">What I do for {e(m["adj"])} clients.</h2><div class="link-grid">{cards}</div>'
            f'<p class="markets">Also working with clients in {others}, and <a href="/worldwide/">worldwide</a>.</p></div></section>' + contact())
    web = {"@type": "WebPage", "@id": SITE + path, "url": SITE + path, "name": m["title"], "description": m["desc"], "inLanguage": m["lang"],
           "isPartOf": {"@id": SITE + "/#website"}, "about": ORG, "spatialCoverage": {"@type": "Country", "name": nm}}
    page(path, m["title"], m["desc"], body, [web, cld])


def guide_page(g):
    path = f'/guides/{g["slug"]}/'
    ch, cld = crumbs([("Home", "/"), ("Guides", "/guides/"), (short_title(g), None)])
    faq_html, fld = faq_block(g["faq"])
    rel = "".join(f'<a class="button" href="/{r}/">{e(SVC[r]["name"])} {ARROW}</a>' for r in g["related"])
    body = (f'<article class="container article">{ch}<header class="article-head"><p class="kicker">Guide</p><h1>{e(g["h1"])}</h1>'
            f'<p class="intro">{e(g["lede"])}</p><p class="byline">By <a href="/about/">J at Nurexs</a> · <time datetime="{g["published"]}">{fmt(g["published"])}</time></p></header>'
            f'<div class="prose">{g["body"]}<aside class="article-cta"><h2>Want this done for you?</h2><div class="actions">{rel}</div></aside></div></article>'
            + faq_html + guide_links([x for x in GUIDES if x is not g and set(x["related"]) & set(g["related"])][:3], "More guides.") + contact())
    art = {"@type": "Article", "@id": SITE + path + "#article", "headline": g["h1"], "description": g["desc"], "url": SITE + path,
           "datePublished": g["published"], "dateModified": g["published"], "image": SITE + f'/assets/motion/{g["media"]}.jpg',
           "author": {"@type": "Person", "name": "J", "url": SITE + "/about/", "worksFor": ORG}, "publisher": ORG, "mainEntityOfPage": SITE + path, "inLanguage": "en"}
    page(path, g["title"], g["desc"], body, [art, cld, fld], g["published"], "article", (f'{SITE}/assets/motion/{g["media"]}.jpg', 900, 600))


def fmt(d):
    y, mo, da = d.split("-")
    return f'{int(da)} {["January","February","March","April","May","June","July","August","September","October","November","December"][int(mo)-1]} {y}'


def guides_index():
    ch, cld = crumbs([("Home", "/"), ("Guides", None)])
    cards = "".join(f'<a class="link-card guide-card reveal" href="/guides/{g["slug"]}/"><div class="media"><img src="/assets/motion/{g["media"]}.jpg" width="900" height="600" alt="" loading="lazy"></div>'
                    f'<h2>{e(g["h1"])}</h2><p>{e(g["lede"])}</p>{ARROW}</a>' for g in GUIDES)
    body = (f'<section class="page-hero container">{ch}<p class="kicker">Guides</p><h1>Practical guides.</h1>'
            f'<p class="intro">Plain-English notes on short clips, AI search, SEO and automation, written for small businesses.</p></section>'
            f'<section class="container guide-grid" aria-label="All guides">{cards}</section>' + contact())
    items = {"@type": "CollectionPage", "@id": SITE + "/guides/", "url": SITE + "/guides/", "name": "Guides | Nurexs", "isPartOf": {"@id": SITE + "/#website"},
             "hasPart": [{"@id": SITE + f'/guides/{g["slug"]}/#article'} for g in GUIDES]}
    page("/guides/", "Guides on Short Clips, GEO, SEO and n8n Automation | Nurexs",
         "Practical, plain-English guides on short-form clips, generative engine optimization, SEO and n8n automation for small businesses.", body, [items, cld])


def about_page():
    ch, cld = crumbs([("Home", "/"), ("About", None)])
    svc = "".join(f'<li><a href="/{s["slug"]}/">{e(s["name"])}</a>: {e(s["card"])}</li>' for s in SERVICES)
    body = (f'<section class="page-hero container">{ch}<div class="page-hero-grid"><div><p class="kicker">About</p><h1>{e(ABOUT["h1"])}</h1><p class="intro">{e(ABOUT["lede"])}</p></div>'
            f'<div class="media page-media portrait"><img src="/assets/motion/hero.jpg" width="848" height="1060" alt="J from Nurexs, in a dark T-shirt, on a sky blue background." fetchpriority="high"></div></div></section>'
            f'<section class="container article"><div class="prose">'
            f'<h2>What Nurexs does</h2><p>Nurexs is a one-person studio. I make videos and landing pages, help businesses get found on Google and in AI assistants, and automate the repetitive work behind them with n8n. Most projects mix two or three of these: a landing page with lead follow-up, or short clips with the SEO to go with them.</p>'
            f'<ul>{svc}</ul>'
            f'<h2>How I work</h2><p>Everything happens remotely, by email and WhatsApp. I work on GMT+8 with clients in {MARKETS_LINE}, and anywhere else the time difference works. Each project starts with a short brief and a quote, and you can start small: a 10-clip trial, one landing page or a single workflow fix. Payment is by card through Stripe or by bank transfer through Wise.</p>'
            f'<h2>What you can expect</h2><ul><li>A direct line to the person doing the work.</li><li>Plain answers about what will and won\'t work, including when something isn\'t worth paying for.</li><li>No guaranteed rankings, fake reviews or bought links.</li></ul>'
            f'<p>This website was designed, animated and built by Nurexs.</p></div></section>' + contact())
    prof = {"@type": "AboutPage", "@id": SITE + "/about/", "url": SITE + "/about/", "name": ABOUT["title"], "description": ABOUT["desc"], "about": ORG, "isPartOf": {"@id": SITE + "/#website"}}
    person = {"@type": "Person", "@id": SITE + "/about/#j", "name": "J", "jobTitle": "Founder", "worksFor": ORG, "url": SITE + "/about/", "image": SITE + "/assets/motion/hero.jpg",
              "knowsAbout": ["Short-form video editing", "AI-generated video", "Landing page design", "Search engine optimization", "Generative engine optimization", "n8n workflow automation"]}
    page("/about/", ABOUT["title"], ABOUT["desc"], body, [prof, person, cld])


ZONES = [("United States", "12 to 16 hours behind", "Brief in your evening, see progress by your morning."),
         ("Canada", "12 to 16 hours behind", "Same as the US: work moves forward overnight."),
         ("United Kingdom and Ireland", "7 to 8 hours behind", "Your morning overlaps my afternoon."),
         ("Rest of Europe", "6 to 7 hours behind", "Your morning overlaps my afternoon."),
         ("United Arab Emirates", "4 hours behind", "Most of the working day overlaps."),
         ("Singapore, Malaysia, Hong Kong, Perth", "Same time", "The working day lines up exactly."),
         ("Sydney, Melbourne, Brisbane", "2 to 3 hours ahead", "Most of the working day overlaps."),
         ("New Zealand", "4 to 5 hours ahead", "Your late morning and afternoon overlap.")]
WW_FAQ = [("Do you work with clients outside these countries?", "Yes. Nurexs works fully remotely, so any business that can brief and review work in English can work with me, wherever it is."),
          ("What language is the work in?", "English, in the spelling your market expects: American, British, Canadian, Australian or New Zealand English. Other languages are not offered."),
          ("How do we communicate across time zones?", "Mostly in writing, by email and WhatsApp, with short calls when they help. Briefs and feedback are collected in one thread so nothing depends on being online at the same time."),
          ("How do international clients pay?", "By card through Stripe or by bank transfer through Wise. Both handle the major currencies, so you can usually pay in your own.")]


def worldwide_page():
    path = "/worldwide/"
    ch, cld = crumbs([("Home", "/"), ("Worldwide", None)])
    rows = "".join(f"<tr><th>{e(a)}</th><td>{e(b)}</td><td>{e(c)}</td></tr>" for a, b, c in ZONES)
    cards = "".join(f'<a class="link-card reveal" href="/{m["slug"]}/"><h3>{e(m["name"].replace("the ", ""))}.</h3><p>{e(m["points"][0][1])}</p>{ARROW}</a>' for m in MARKETS)
    faq_html, fld = faq_block(WW_FAQ)
    acts = (f'<a class="button primary" href="{wa("Hi J, I would like to start a project.")}">Chat on WhatsApp {ARROW}</a><a class="button" href="#zones">Time zones</a>')
    body = (hero("Worldwide", "Clients anywhere. One studio.", "Nurexs is fully remote, so where you are matters less than how we work together. Here is how briefs, feedback and payments work across time zones.", acts, media("geo", True), ch) +
            f'<section class="section container" aria-labelledby="how-title"><p class="kicker">How it works</p><h2 id="how-title">Remote by design.</h2><ul class="card-row four">'
            f'<li class="small-card reveal"><h3>Written briefs.</h3><p>Send a short brief by email or WhatsApp, with examples and links. Voice notes are fine.</p></li>'
            f'<li class="small-card reveal"><h3>One review thread.</h3><p>Drafts and feedback stay in one place, so nobody has to be online at the same time.</p></li>'
            f'<li class="small-card reveal"><h3>Your market\'s English.</h3><p>Copy uses the spelling and search habits of the country you sell in, not American defaults.</p></li>'
            f'<li class="small-card reveal"><h3>Pay in your currency.</h3><p>Stripe for cards, Wise for bank transfers. Both handle the major currencies.</p></li></ul></section>'
            f'<section class="section band" id="zones" aria-labelledby="zones-title"><div class="container"><p class="kicker">Time zones</p><h2 id="zones-title">Where your day meets mine.</h2>'
            f'<p class="intro">I work on GMT+8. Differences shift by an hour when daylight saving starts or ends.</p>'
            f'<div class="prose" style="max-width:none"><div class="table-wrap"><table class="stack"><thead><tr><th>Where you are</th><th>Time difference</th><th>What it means</th></tr></thead><tbody>{rows}</tbody></table></div></div></div></section>'
            f'<section class="section container" aria-labelledby="c-title"><p class="kicker">Countries</p><h2 id="c-title">Country notes.</h2><div class="link-grid">{cards}</div></section>'
            + faq_html + contact())
    web = {"@type": "WebPage", "@id": SITE + path, "url": SITE + path, "name": "Working with Nurexs from anywhere", "isPartOf": {"@id": SITE + "/#website"}, "about": ORG}
    page(path, "Remote Studio for Clients Worldwide | Nurexs",
         "Nurexs works remotely with businesses worldwide on short clips, AI video, landing pages, SEO, GEO and n8n automation. Time zones, languages and payment explained.",
         body, [web, cld, fld])


def guide_links(gs, title="Guides on this."):
    if not gs: return ""
    cards = "".join(f'<a class="link-card reveal" href="/guides/{g["slug"]}/"><h3>{e(short_title(g))}</h3><p>{e(g["lede"].split(". ")[0].rstrip("."))}.</p>{ARROW}</a>' for g in gs)
    return (f'<section class="section container" aria-labelledby="gl-title"><p class="kicker">Guides</p>'
            f'<h2 id="gl-title">{title}</h2><div class="link-grid">{cards}</div></section>')


def feed():
    from email.utils import format_datetime
    from datetime import datetime, timezone
    items = "".join(f"""<item><title>{e(g["h1"])}</title><link>{SITE}/guides/{g["slug"]}/</link><guid>{SITE}/guides/{g["slug"]}/</guid><pubDate>{format_datetime(datetime.fromisoformat(g["published"]).replace(tzinfo=timezone.utc))}</pubDate><description>{e(g["desc"])}</description></item>""" for g in sorted(GUIDES, key=lambda g: g["published"], reverse=True))
    (ROOT / "guides" / "feed.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>Nurexs guides</title><link>{SITE}/guides/</link><description>Practical guides on short clips, AI video, landing pages, SEO, GEO and n8n automation.</description><language>en</language>{items}</channel></rss>\n')


def work_page():
    path = "/work/nurexs-com/"
    ch, cld = crumbs([("Home", "/"), ("Work", None), ("nurexs.com", None)])
    body = (hero("Case study", "nurexs.com: a studio site that moves and gets found.", "The Nurexs website is our own project, built end to end: design, motion, a multi-page structure for search, and the work to get it indexed by Google and Bing.",
                 f'<a class="button primary" href="/">See the site {ARROW}</a><a class="button" href="#contact">Start a project</a>', media("landing", True), ch) +
            f'<section class="container article"><div class="prose">'
            f'<h2>The brief</h2><p>A simple, confident site for a one-person studio selling six services worldwide: short clips, AI video and images, landing pages, SEO, GEO and n8n automation. It had to feel alive, with motion on every section, without being slow, and it had to be easy for search engines and AI assistants to understand.</p>'
            f'<h2>What we made</h2><ul>'
            f'<li><strong>Design and motion.</strong> A bold, bright layout with a looping animation for every service, a cleaned-up founder portrait as the hero, and a single control that pauses all motion. Visitors who prefer reduced motion get still images.</li>'
            f'<li><strong>More than 25 pages, built from one source.</strong> Six service pages, country pages, practical guides, an about page and this case study, generated from one content file so titles, structured data, the sitemap and internal links stay consistent.</li>'
            f'<li><strong>Search and AI groundwork.</strong> Unique titles and descriptions, Organization, Service, Article, FAQ and breadcrumb structured data, a sitemap, an RSS feed, an llms.txt summary, and explicit access for AI search crawlers.</li>'
            f'<li><strong>Indexing.</strong> The domain was verified in Google Search Console and Bing Webmaster Tools, the sitemap submitted and new pages pushed to Bing through IndexNow. Google started indexing pages within days.</li></ul>'
            f'<h2>Keeping it fast</h2><p>Motion is usually what makes a site slow, so every choice was made with a phone on a slow connection in mind:</p><ul>'
            f'<li>The eight animation loops were re-encoded from about 8 MB to about 3.6 MB in total with no visible loss.</li>'
            f'<li>Videos load only when they come into view, and only after the page itself has loaded.</li>'
            f'<li>The hero photo loads first, with a smaller version for phones.</li></ul>'
            f'<p>In a lab test simulating a slow 4G phone, the homepage\'s largest contentful paint dropped from about 3.0 seconds to about 1.8 seconds after these changes, inside Google\'s 2.5-second “good” threshold.</p>'
            f'<h2>Want something similar?</h2><p>The same approach works for a product launch, a service business or a store: a page that looks like you, moves, loads fast and is built to be found. See <a href="/landing-page-design/">landing page design</a>, <a href="/seo/">SEO</a> and <a href="/geo/">GEO</a>.</p>'
            f'</div></section>' + contact())
    cs = {"@type": "Article", "@id": SITE + path + "#article", "headline": "nurexs.com: a studio site that moves and gets found", "url": SITE + path,
          "datePublished": UPDATED, "author": {"@id": SITE + "/about/#j"}, "publisher": ORG, "image": SITE + "/assets/motion/landing.jpg", "about": {"@id": SITE + "/landing-page-design/#service"}}
    page(path, "Case Study: Designing and Building nurexs.com | Nurexs",
         "How Nurexs designed, animated and built its own website: motion on every section, fast loading on phones, structured data and indexing in Google and Bing.",
         body, [cs, cld], og_type="article", og_img=(f"{SITE}/assets/motion/landing.jpg", 900, 600))


def update_home():
    p = ROOT / "index.html"
    h = p.read_text()
    h = re.sub(r"<!--footer-->.*?<!--/footer-->", lambda _: footer(), h, flags=re.S)
    if "<!--footer-->" not in h:
        h = re.sub(r'<footer class="container footer">.*?</footer>', lambda _: footer(), h, flags=re.S)
    h = re.sub(r'<nav aria-label="Main navigation">.*?</nav>', '<nav aria-label="Main navigation"><a href="#services">Services</a><a class="nav-work" href="/work/nurexs-com/">Work</a><a href="/guides/">Guides</a><a href="#contact">Contact</a></nav>', h, count=1)
    # Link each service card title to its page.
    for s, title in zip(SERVICES, re.findall(r'<div class="service-body"><h3>(.*?)</h3>', h)):
        if "<a " not in title:
            h = h.replace(f'<div class="service-body"><h3>{title}</h3>', f'<div class="service-body"><h3><a href="/{s["slug"]}/">{title}</a></h3>', 1)
    h = re.sub(r'\?v=\d+"', f'?v={V}"', h)
    # Structured data: link the organisation to its service pages and markets.
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', h, re.S)
    ld = json.loads(m.group(1))
    org = next(x for x in ld["@graph"] if x["@type"] == "Organization")
    org["areaServed"] = [{"@type": "Country", "name": x["name"].replace("the ", "")} for x in MARKETS]
    org["knowsAbout"] = ["Short-form video", "AI video", "Landing page design", "SEO", "Generative engine optimization", "n8n automation"]
    org["contactPoint"] = {"@type": "ContactPoint", "contactType": "sales", "email": EMAIL, "url": f"https://wa.me/{WHATSAPP}", "availableLanguage": ["English"]}
    org["founder"] = {"@id": SITE + "/about/#j"}
    for item, s in zip(org["hasOfferCatalog"]["itemListElement"], SERVICES):
        item["itemOffered"]["url"] = f'{SITE}/{s["slug"]}/'
        item["itemOffered"]["@id"] = f'{SITE}/{s["slug"]}/#service'
    h = h[:m.start(1)] + json.dumps(ld, ensure_ascii=False) + h[m.end(1):]
    p.write_text(h)
    pages.insert(0, ("/", UPDATED))


def llms():
    lines = ["# Nurexs", "",
             f"> Nurexs is a small remote studio run by J. It makes short-form clips from long videos, AI product videos and images, and landing pages, and works on SEO, generative engine optimization (GEO) and n8n automation. Clients are served remotely, with a focus on {MARKETS_LINE}.", "",
             f"Contact: {EMAIL} or WhatsApp https://wa.me/{WHATSAPP}. Payment by Stripe or Wise. Projects are quoted individually; a small trial is available.", "",
             "## Services"] + [f'- [{s["name"]}]({SITE}/{s["slug"]}/): {s["desc"]}' for s in SERVICES] + [
             "", "## Where we work", f"- [Worldwide]({SITE}/worldwide/): How Nurexs works with clients in any country and time zone."] + [f'- [{m["name"].replace("the ", "")}]({SITE}/{m["slug"]}/): {m["desc"]}' for m in MARKETS] + [
             "", "## Guides"] + [f'- [{g["h1"]}]({SITE}/guides/{g["slug"]}/): {g["desc"]}' for g in GUIDES] + [
             "", "## About", f"- [About Nurexs and J]({SITE}/about/)", ""]
    (ROOT / "llms.txt").write_text("\n".join(lines))


def sitemap():
    urls = "".join(f"  <url><loc>{SITE}{p}</loc><lastmod>{d}</lastmod></url>\n" for p, d in pages)
    (ROOT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')


if __name__ == "__main__":
    for s in SERVICES: service_page(s)
    for m in MARKETS: market_page(m)
    guides_index()
    for g in GUIDES: guide_page(g)
    about_page()
    worldwide_page()
    work_page()
    feed()
    update_home()
    llms(); sitemap()
    four = ROOT / "404.html"
    four.write_text(re.sub(r"\?v=\d+", f"?v={V}", four.read_text()))
    print(len(pages), "pages")
