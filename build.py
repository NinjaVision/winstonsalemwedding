#!/usr/bin/env python3
"""Static site generator for WinstonSalemWedding.com. Run: python3 build.py"""
import json, os, html
from datetime import date

SITE = "https://winstonsalemwedding.com"
FORM = "https://docs.google.com/forms/d/e/1FAIpQLSfERcVueZL7qM796RzQr885k0_uRcAReKo-v14rfmS9TRztjA/viewform"
TODAY = date.today().isoformat()
CREDITS = json.load(open("img/credits.json"))

# Vendors: public facts only (name, area, official website, facts stated on the vendor's own site).
VENUES = [
    dict(name="Graylyn Estate", area="Reynolda Road", group="Reynolda area", url="https://www.graylynweddings.com/",
         note="Historic estate at 1900 Reynolda Road with on-site hotel rooms."),
    dict(name="The Barn at Reynolda Village", area="Reynolda Village", group="Reynolda area", url="https://reynoldavillage.com",
         note="Barn venue at 106 Reynolda Village Way, inside the shops and gardens of Reynolda Village."),
    dict(name="Reynolda Gardens", area="Reynolda", group="Reynolda area", url="https://reynolda.org/about/weddings/",
         note="Garden settings on the historic Reynolda estate."),
    dict(name="The Millennium Event Center", area="Downtown", group="Downtown", url="https://millenniumevents.ws/weddings/",
         note="All-inclusive downtown venue with in-house catering. Its site lists a ballroom for up to 350 dinner guests."),
    dict(name="Kimpton Cardinal Hotel", area="Downtown", group="Downtown", url="https://www.thecardinalhotel.com/wedding-venues-in-winston-salem-nc/",
         note="Art Deco ballrooms in the historic R.J. Reynolds building, with guest rooms on site."),
    dict(name="Historic Brookstown Inn", area="Downtown", group="Downtown", url="https://brookstowninn.com/brookstown-weddings/",
         note="Inn at 200 Brookstown Avenue with courtyard ceremonies."),
    dict(name="The Crest", area="Downtown", group="Downtown", url="https://www.thewscrest.com/weddings/",
         note="Victorian venue downtown with bridal and groomsmen suites."),
    dict(name="The Little Chapel at Haven Ridge", area="Winston-Salem", group="Chapels and countryside", url="https://www.thelittlechapelnc.com/",
         note="Family-run chapel and nature preserve inside the city. Its site lists weddings of up to 125 guests."),
    dict(name="Magnolia Hill Chapel", area="Pfafftown", group="Chapels and countryside", url="https://magnoliahillevents.org/",
         note="Restored 1909 chapel on two acres, minutes from Winston-Salem."),
    dict(name="Childress Vineyards", area="Lexington", group="Day trips (under 45 minutes)", url="https://childressvineyards.com",
         note="Vineyard and winery venue in Lexington."),
    dict(name="WinMock at Kinderton", area="Bermuda Run", group="Day trips (under 45 minutes)", url="https://winmock.com/weddings",
         note="Barn venue with separate spaces, including The Granary and The Loft."),
]
FLORISTS = [
    dict(name="Green Bee Floral Designs", area="847 Reynolda Rd", url="https://www.greenbeefloraldesigns.com/",
         note="Wedding and event studio. Visits by appointment."),
    dict(name="Sophisticated Florals by Stephanie", area="1166 Burke St", url="https://sophisticatedfloralsbystephanie.com", note="Wedding and event florals."),
    dict(name="Bo-Ty Walker Florist", area="1419 S Stratford Rd", url="https://botywalker.com", note="Full-service florist shop."),
    dict(name="Blossom & Bloom Floristry", area="Winston-Salem", url="https://www.blossomandbloom.net/",
         note="Custom arrangements and wedding flowers, delivering across the Triad."),
    dict(name="Florist at Adolfo's Creation", area="505 Peters Creek Pkwy", url="https://www.adolfoscreation.com/", note="Flower shop with local delivery."),
    dict(name="Love in Full Bloom", area="Winston-Salem", url="https://loveinfullbloom.net/", note="Floral design studio."),
    dict(name="Lux Lineage Floral Design", area="Winston-Salem", url=None, note="Mother and daughter wedding florist team."),
    dict(name="Petal Flower Co.", area="Winston-Salem", url=None, note="Wedding and event florist focused on local, seasonal flowers."),
    dict(name="Beverly's Flowers & Gifts", area="1130 Old US Hwy 52", url=None, note="Full-service florist."),
]

e = html.escape

def img(key, alt, cls="", eager=False):
    return (f'<figure class="{cls}"><img src="/img/{key}.webp" alt="{e(alt)}" '
            f'{"" if eager else "loading=lazy "}decoding="async">'
            f'<figcaption>Photo: {e(CREDITS[key]["artist"])}, <a href="{CREDITS[key]["page"]}" rel="nofollow noopener">{CREDITS[key]["license"]}</a></figcaption></figure>')

NAV = ('<header><a class="logo" href="/">Winston-Salem <span>Wedding</span></a><nav>'
       '<a href="/venues/">Venues</a><a href="/florists/">Florists</a><a href="/videographers/">Videographers</a>'
       '<a href="/guides/">Guides</a><a class="nav-cta" href="/get-listed/">Get Listed</a></nav></header>')
FOOT = ('<footer><div class="foot"><div><strong>Winston-Salem Wedding</strong><p>An independent local directory run by NinjaVision. '
        'We list public business information and do not publish ratings or reviews. Featured placements are paid and labeled.</p></div>'
        '<div><a href="/venues/">Venues</a><a href="/florists/">Florists</a><a href="/videographers/">Videographers</a>'
        '<a href="/guides/">Guides</a></div><div><a href="/get-listed/">Get listed</a><a href="/about/">About</a>'
        '<a href="/photo-credits/">Photo credits</a></div></div></footer>')

PAGES = []

def page(path, title, desc, body, schema=None, image="hero", priority="0.7"):
    url = f"{SITE}/{path}" if path else f"{SITE}/"
    os.makedirs(path or ".", exist_ok=True)
    ld = "".join(f'<script type="application/ld+json">{json.dumps(s)}</script>' for s in (schema or []))
    doc = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/img/{image}.webp"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22><circle cx=%2250%22 cy=%2250%22 r=%2250%22 fill=%22%23a35d6a%22/></svg>">
<link rel="stylesheet" href="/style.css">{ld}</head><body>{NAV}{body}{FOOT}</body></html>'''
    open(os.path.join(path or ".", "index.html"), "w").write(doc)
    PAGES.append((url, priority))

def crumbs(*items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": f"{SITE}/{p}"} for i, (n, p) in enumerate(items)]}

def faq_schema(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}

def faq_html(faqs):
    return '<section class="faq"><h2>Common questions</h2>' + "".join(
        f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in faqs) + "</section>"

def item_list(name, vendors, kind):
    return {"@context": "https://schema.org", "@type": "ItemList", "name": name, "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "item": {"@type": kind, "name": v["name"],
         "address": {"@type": "PostalAddress", "addressLocality": v["area"] if v["area"] in ("Lexington", "Bermuda Run", "Pfafftown") else "Winston-Salem", "addressRegion": "NC"},
         **({"url": v["url"]} if v["url"] else {})}} for i, v in enumerate(vendors)]}

def card(v):
    link = (f'<a class="card-link" href="{v["url"]}" rel="noopener" target="_blank">Visit website</a>' if v["url"]
            else '<a class="card-link muted" href="/get-listed/">Is this your business? Claim this listing</a>')
    return f'<article class="card"><h3>{e(v["name"])}</h3><div class="muted">{e(v["area"])}</div><p>{e(v["note"])}</p>{link}</article>'

# ---------- Home ----------
page("", "Winston-Salem Wedding: Venues, Florists and Wedding Vendors",
     "An independent guide to Winston-Salem wedding venues, florists and videographers, plus local planning guides like how to get a Forsyth County marriage license.",
     f'''<section class="hero" style="background-image:linear-gradient(rgba(40,25,28,.45),rgba(40,25,28,.55)),url(/img/oldsalem.webp)">
<div class="hero-inner"><p class="eyebrow">Winston-Salem and the Triad</p><h1>Plan your Winston-Salem wedding</h1>
<p>Historic estates, downtown ballrooms, garden chapels and the local florists and filmmakers who bring them to life.</p>
<a class="btn" href="/venues/">Browse {len(VENUES)} venues</a> <a class="btn ghost" href="/guides/marriage-license-forsyth-county/">Marriage license guide</a></div></section>
<main>
<section class="cats">
<a class="cat" href="/venues/"><img src="/img/chairs.webp" alt="White chairs set up for an outdoor wedding ceremony" loading="lazy"><span>Venues</span><small>{len(VENUES)} listed</small></a>
<a class="cat" href="/florists/"><img src="/img/bouquet.webp" alt="Bridal bouquet of pastel roses and greenery" loading="lazy"><span>Florists</span><small>{len(FLORISTS)} listed</small></a>
<a class="cat" href="/videographers/"><img src="/img/videographer.webp" alt="Videographer filming a wedding ceremony" loading="lazy"><span>Videographers</span><small>Now accepting listings</small></a>
</section>
<section class="split"><div><h2>Why couples choose Winston-Salem</h2>
<p>Winston-Salem packs a lot of wedding settings into a small city. Couples can pick a 1910s estate along Reynolda Road, a ballroom in the Art Deco R.J. Reynolds building downtown, a restored country chapel in Pfafftown or a vineyard within a short drive.</p>
<p>Our <a href="/venues/">venue guide</a> groups them by area so you can compare settings that are close to each other.</p></div>
{img("reynolda", "Reynolda House, a historic estate in Winston-Salem")}</section>
<section><h2>Planning guides</h2><div class="grid">
<a class="guide-card" href="/guides/marriage-license-forsyth-county/"><h3>How to get a marriage license in Forsyth County</h3><p>Fees, ID, timing and where to go, from the Forsyth County Register of Deeds.</p></a>
<a class="guide-card" href="/guides/winston-salem-wedding-venues-by-area/"><h3>Winston-Salem wedding venues by area</h3><p>Reynolda, downtown, chapels and nearby day-trip venues compared.</p></a>
</div></section>
<section class="note"><h2>How this directory works</h2><p>Every listing uses public information from the business itself. We don't publish star ratings, reviews or testimonials, and we don't invent prices. Ask each vendor about availability and cost. Paid placements are always labeled.</p></section>
</main>''',
     schema=[{"@context": "https://schema.org", "@type": "WebSite", "name": "Winston-Salem Wedding", "url": SITE + "/"},
             {"@context": "https://schema.org", "@type": "Organization", "name": "Winston-Salem Wedding", "url": SITE + "/",
              "parentOrganization": {"@type": "Organization", "name": "NinjaVision"}}],
     image="oldsalem", priority="1.0")

# ---------- Venues ----------
venue_faqs = [
    ("How many wedding venues are there in Winston-Salem?", "Visit Winston-Salem's directory lists more than 70 wedding and event venues in the area. This page covers a starting set of well-known venues and grows as venues confirm their details."),
    ("Which Winston-Salem venues have guest rooms on site?", "Graylyn Estate and the Kimpton Cardinal Hotel both have hotel rooms on site, and the Historic Brookstown Inn is an inn. Confirm room blocks directly with each venue."),
    ("Are there all-inclusive wedding venues in Winston-Salem?", "The Millennium Event Center describes itself as all-inclusive with in-house catering. Ask any venue what its package includes, since inclusions change."),
    ("How do I add or correct a venue listing?", "Use our Get Listed form. Basic listings are free."),
]
groups = {}
for v in VENUES: groups.setdefault(v["group"], []).append(v)
venue_body = "".join(f'<h2 id="{g.lower().replace(" ", "-").replace("(", "").replace(")", "")}">{e(g)}</h2><div class="grid">' + "".join(card(v) for v in vs) + "</div>" for g, vs in groups.items())
page("venues/", "Winston-Salem Wedding Venues: Estates, Ballrooms, Chapels and Barns",
     f"Compare {len(VENUES)} Winston-Salem wedding venues by area, including Graylyn Estate, Reynolda, Kimpton Cardinal, Brookstown Inn and nearby vineyards.",
     f'''<section class="page-hero" style="background-image:linear-gradient(rgba(40,25,28,.45),rgba(40,25,28,.55)),url(/img/chairs.webp)"><h1>Winston-Salem wedding venues</h1><p>{len(VENUES)} venues in and around the city, grouped by area</p></section>
<main><p class="lead">Winston-Salem venues fall into a few clear groups: historic estates around Reynolda Road, hotels and event halls downtown, small chapels on the edge of town, and barns and vineyards within a short drive. Every venue below links to its own website. Contact venues directly for capacity, open dates and pricing.</p>
<p class="jump">Jump to: {" · ".join(f'<a href="#{g.lower().replace(" ", "-").replace("(", "").replace(")", "")}">{e(g)}</a>' for g in groups)}</p>
{venue_body}
<p>Want help choosing? Read <a href="/guides/winston-salem-wedding-venues-by-area/">Winston-Salem wedding venues by area</a>.</p>
{faq_html(venue_faqs)}</main>''',
     schema=[item_list("Winston-Salem wedding venues", VENUES, "EventVenue"), faq_schema(venue_faqs), crumbs(("Home", ""), ("Venues", "venues/"))],
     image="chairs", priority="0.9")

# ---------- Florists ----------
florist_faqs = [
    ("When should I book a wedding florist in Winston-Salem?", "Many couples contact florists once the venue and date are set. Popular spring and fall Saturdays fill first, so ask each florist about lead times."),
    ("Do Winston-Salem florists deliver to venues outside the city?", "Several list delivery across the Triad, including Clemmons, Lewisville and Bermuda Run. Confirm delivery and setup with the florist."),
    ("How do I add or correct a florist listing?", "Use our Get Listed form. Basic listings are free."),
]
page("florists/", "Winston-Salem Wedding Florists",
     f"{len(FLORISTS)} Winston-Salem wedding florists for bouquets, ceremony and reception flowers, with addresses and links to each florist's website.",
     f'''<section class="page-hero" style="background-image:linear-gradient(rgba(40,25,28,.45),rgba(40,25,28,.55)),url(/img/flowers.webp)"><h1>Winston-Salem wedding florists</h1><p>{len(FLORISTS)} local florists who do wedding work</p></section>
<main><p class="lead">These florists are based in Winston-Salem and take on wedding work, from bouquets and boutonnieres to ceremony arches and reception centerpieces. Ask each one about consultations, minimums and delivery to your venue.</p>
<div class="grid">{"".join(card(v) for v in FLORISTS)}</div>
{faq_html(florist_faqs)}</main>''',
     schema=[item_list("Winston-Salem wedding florists", FLORISTS, "Florist"), faq_schema(florist_faqs), crumbs(("Home", ""), ("Florists", "florists/"))],
     image="flowers", priority="0.9")

# ---------- Videographers ----------
page("videographers/", "Winston-Salem Wedding Videographers",
     "Find a wedding videographer in Winston-Salem, NC. Founding listings are open to local wedding filmmakers.",
     f'''<section class="page-hero" style="background-image:linear-gradient(rgba(40,25,28,.45),rgba(40,25,28,.55)),url(/img/videographer.webp)"><h1>Winston-Salem wedding videographers</h1><p>Local filmmakers for ceremonies, receptions and highlight films</p></section>
<main><p class="lead">We're building this list now and only add filmmakers who have confirmed their details with us, so it stays accurate.</p>
<div class="card cta-card"><h3>Are you a Winston-Salem wedding videographer?</h3><p>Founding listings are open. Basic listings are free, and founding rates for Featured placements stay locked as long as you're listed.</p><a class="btn" href="/get-listed/">Get listed</a></div>
<h2>Questions to ask a wedding videographer</h2><ul>
<li>Do you film the full ceremony, or only highlights?</li><li>How long after the wedding will we get the final film?</li>
<li>Do you record audio from the officiant and vows separately?</li><li>Have you filmed at our venue before, and are there filming rules there?</li>
<li>Can we see a full-length film, not only a highlight reel?</li></ul></main>''',
     schema=[crumbs(("Home", ""), ("Videographers", "videographers/"))], image="videographer")

# ---------- Guides ----------
page("guides/", "Winston-Salem Wedding Planning Guides", "Local wedding planning guides for Winston-Salem and Forsyth County.",
     '''<main><h1>Planning guides</h1><p class="lead">Local, fact-checked guides for couples marrying in Winston-Salem. Each guide links to its sources.</p><div class="grid">
<a class="guide-card" href="/guides/marriage-license-forsyth-county/"><h3>How to get a marriage license in Forsyth County</h3><p>Fees, ID, timing and where to go.</p></a>
<a class="guide-card" href="/guides/winston-salem-wedding-venues-by-area/"><h3>Winston-Salem wedding venues by area</h3><p>Reynolda, downtown, chapels and day trips.</p></a></div></main>''',
     schema=[crumbs(("Home", ""), ("Guides", "guides/"))])

ROD = "https://www.co.forsyth.nc.us/rod/marriage_license2.aspx"
ROD_FAQ = "https://www.co.forsyth.nc.us/rod/faqs.aspx"
ROD_CHECK = "https://www.co.forsyth.nc.us/rod/assets/documents/Marriage_License_Checklist.pdf"
NCC = "https://www.nccourts.gov/help-topics/divorce-and-marriage/marriage"
lic_faqs = [
    ("How much is a marriage license in Forsyth County?", "The Forsyth County Register of Deeds lists the fee as $60, or $70 with one certified copy."),
    ("How long is a North Carolina marriage license valid?", "Forsyth County advises applying within 60 days of the wedding date, and lists licenses as valid for 60 days from issue."),
    ("Can we use a Forsyth County license for a wedding in another county?", "Yes. A North Carolina license can be used in any county in the state, but only for ceremonies held in North Carolina."),
    ("Is there a waiting period or blood test?", "No blood test or physical exam is required. Forsyth County does not list a waiting period after the license is issued."),
    ("Can we get married at the Register of Deeds office?", "No. Civil magistrates at the Forsyth County Government Center perform marriages separately."),
]
page("guides/marriage-license-forsyth-county/", "How to Get a Marriage License in Forsyth County, NC (Winston-Salem)",
     "Step-by-step guide to getting a marriage license in Winston-Salem: the $60 fee, ID you need, the 60-day window and where the Forsyth County Register of Deeds is.",
     f'''<main class="article"><p class="eyebrow">Planning guide · Updated {date.today().strftime("%B %Y")}</p><h1>How to get a marriage license in Forsyth County, NC</h1>
<p class="lead">If you're marrying in Winston-Salem, you'll get your license from the Forsyth County Register of Deeds downtown. Here's what to bring, what it costs and how the timing works. Rules can change, so confirm with the office before you go.</p>
<div class="facts"><div><strong>$60</strong><span>License fee ($70 with a certified copy)</span></div><div><strong>60 days</strong><span>Apply within 60 days of the wedding</span></div><div><strong>In person</strong><span>Both partners apply at the office</span></div></div>
<h2>Where to go</h2><p>Forsyth County Register of Deeds, 201 North Chestnut Street, Winston-Salem, NC 27101. Marriage licenses are issued 8:00 am to 4:30 pm, Monday through Friday. Phone: 336-703-2700 (<a href="{ROD}" rel="noopener">Forsyth County Register of Deeds</a>).</p>
<h2>Step 1: Fill out the worksheet online</h2><p>The county offers an online marriage worksheet. Completing it before your visit saves time at the counter, and you then have 30 days to come in and finish the application (<a href="{ROD_CHECK}" rel="noopener">Forsyth County checklist</a>).</p>
<h2>Step 2: Gather your ID and Social Security number</h2><ul>
<li>Applicants 21 and older need a valid government-issued photo ID with their full legal name, such as a driver's license, passport or military ID.</li>
<li>Applicants 18 to 20 also need a certified birth certificate, or other approved proof of age.</li>
<li>Know your Social Security number. Applicants who aren't eligible for one sign an affidavit at the office.</li>
<li>If either of you is divorced, know the month and year the divorce was final. If it was final within the last 30 days, bring a filed copy of the decree.</li></ul>
<p>Photocopies of ID aren't accepted (<a href="{ROD}" rel="noopener">Forsyth County Register of Deeds</a>).</p>
<h2>Step 3: Apply together and pay</h2><p>Both partners should apply in person. If one partner can't come, the county accepts a notarized Affidavit in Lieu of Personal Appearance along with that person's ID and Social Security number. The fee is $60, or $70 including one certified copy. Personal checks are not accepted. Ask the office which payment methods it currently takes, because the county's checklist and FAQ list them differently (<a href="{ROD_FAQ}" rel="noopener">Register of Deeds FAQ</a>).</p>
<h2>Step 4: Hold the ceremony within 60 days</h2><p>North Carolina requires the license before the ceremony, and at least two witnesses sign it afterward (<a href="{NCC}" rel="noopener">North Carolina Judicial Branch</a>). A North Carolina license works in any county in the state, so a Forsyth County license is fine for a venue in Lexington or Bermuda Run.</p>
<h2>Step 5: Your officiant returns the license</h2><p>Your officiant returns both completed copies to the Register of Deeds within 10 days of the ceremony. You can order certified copies after that (<a href="{ROD}" rel="noopener">Forsyth County Register of Deeds</a>).</p>
{faq_html(lic_faqs)}
<p class="muted">This guide summarizes public information from Forsyth County and the North Carolina courts. It isn't legal advice. Call the Register of Deeds at 336-703-2700 with questions about your situation.</p>
<p>Next: <a href="/venues/">browse Winston-Salem wedding venues</a>.</p></main>''',
     schema=[{"@context": "https://schema.org", "@type": "Article", "headline": "How to get a marriage license in Forsyth County, NC",
              "dateModified": TODAY, "author": {"@type": "Organization", "name": "Winston-Salem Wedding"}, "image": SITE + "/img/hero.webp"},
             faq_schema(lic_faqs), crumbs(("Home", ""), ("Guides", "guides/"), ("Marriage license", "guides/marriage-license-forsyth-county/"))],
     priority="0.8")

def vlink(n):
    v = next(x for x in VENUES if x["name"] == n)
    return f'<a href="{v["url"]}" rel="noopener">{e(n)}</a>'
page("guides/winston-salem-wedding-venues-by-area/", "Winston-Salem Wedding Venues by Area: Reynolda, Downtown, Chapels and Day Trips",
     "A guide to Winston-Salem wedding venues by neighborhood, from Reynolda Road estates to downtown hotel ballrooms, small chapels and nearby vineyards.",
     f'''<main class="article"><p class="eyebrow">Planning guide · Updated {date.today().strftime("%B %Y")}</p><h1>Winston-Salem wedding venues by area</h1>
<p class="lead">Picking an area first makes the venue search much easier. It shapes the look of your photos, where guests stay and how far everyone drives on the day. Here's how the main Winston-Salem venue areas compare.</p>
{img("reynolda", "Reynolda House in Winston-Salem")}
<h2>Reynolda Road: estates and gardens</h2><p>The Reynolda area, a few miles northwest of downtown, grew up around the estate of tobacco executive R.J. Reynolds and his family. Venues here include {vlink("Graylyn Estate")}, {vlink("The Barn at Reynolda Village")} and {vlink("Reynolda Gardens")}. Expect mature trees, formal gardens and historic architecture. It suits couples who want a classic estate look without leaving the city.</p>
<h2>Downtown: ballrooms, inns and hotels</h2>{img("hero", "Downtown Winston-Salem skyline")}
<p>Downtown has the most venues within walking distance of hotels. {vlink("Kimpton Cardinal Hotel")} sits in the Art Deco R.J. Reynolds building. {vlink("Historic Brookstown Inn")} offers courtyard ceremonies. {vlink("The Millennium Event Center")} and {vlink("The Crest")} host larger receptions. Downtown works well when many guests are traveling in and you want to limit driving.</p>
<h2>Chapels and countryside</h2><p>For a smaller or faith-centered ceremony, {vlink("The Little Chapel at Haven Ridge")} is a family-run chapel and nature preserve inside the city. {vlink("Magnolia Hill Chapel")} is a restored 1909 chapel in nearby Pfafftown. Both lean toward intimate weddings, so check guest limits early.</p>
<h2>Day trips under 45 minutes</h2><p>{vlink("Childress Vineyards")} in Lexington and {vlink("WinMock at Kinderton")} in Bermuda Run give you vineyard and barn settings within a short drive. A Forsyth County marriage license is valid anywhere in North Carolina, so the license works the same at these venues (see our <a href="/guides/marriage-license-forsyth-county/">marriage license guide</a>).</p>
<h2>Old Salem for photos</h2>{img("oldsalem", "Historic buildings in Old Salem, Winston-Salem")}<p>Old Salem's restored 18th and 19th century Moravian town is a popular backdrop for engagement and wedding-day photos. Check Old Salem's current photography policies before planning a shoot.</p>
<h2>Questions to ask any venue</h2><ul><li>Is our date open, and how long can you hold it?</li><li>What is the guest limit for a seated dinner?</li><li>Do we have to use your caterer, or can we bring our own?</li><li>What is the rain plan for outdoor ceremonies?</li><li>When can vendors arrive for setup, and when must we be out?</li></ul>
<p>See all venues on our <a href="/venues/">Winston-Salem wedding venues</a> page.</p></main>''',
     schema=[{"@context": "https://schema.org", "@type": "Article", "headline": "Winston-Salem wedding venues by area", "dateModified": TODAY,
              "author": {"@type": "Organization", "name": "Winston-Salem Wedding"}, "image": SITE + "/img/reynolda.webp"},
             crumbs(("Home", ""), ("Guides", "guides/"), ("Venues by area", "guides/winston-salem-wedding-venues-by-area/"))],
     image="reynolda", priority="0.8")

# ---------- Get listed ----------
page("get-listed/", "Get Listed: Winston-Salem Wedding Vendor Directory", "List your wedding business on WinstonSalemWedding.com. Basic listings are free. Founding rates for Featured and Premium placements.",
     f'''<main><h1>Get in front of Winston-Salem couples</h1><p class="lead">Basic listings are free. Founding rates for paid placements stay locked as long as you're listed. Month to month, cancel anytime. We're a new site, so we don't promise traffic or leads, and every paid placement is labeled.</p>
<div class="grid tiers"><div class="card tier"><h3>Basic</h3><div class="price">Free</div><p>Name, category, area, a short description and a link to your website.</p></div>
<div class="card tier featured"><h3>Featured</h3><div class="price">$29<span class="muted">/mo</span></div><p>Everything in Basic, plus a photo, a 100-word description, top-of-category placement (labeled Featured) and a direct inquiry button.</p></div>
<div class="card tier"><h3>Premium</h3><div class="price">$59<span class="muted">/mo</span></div><p>Everything in Featured, plus a homepage spot (limited to 3 per category), a photo gallery and a monthly clicks report.</p></div></div>
<p class="muted">Pay yearly and get 2 months free ($290 or $590 a year).</p><p><a class="btn" href="{FORM}" target="_blank" rel="noopener">Request a listing</a></p></main>''')

page("about/", "About Winston-Salem Wedding", "About WinstonSalemWedding.com, an independent local wedding directory.",
     f'<main class="article"><h1>About</h1><p>WinstonSalemWedding.com is an independent local directory run by NinjaVision. Listings use public information and are checked against each business\'s own website. We don\'t publish reviews or ratings. Featured and Premium placements are paid and always labeled. Guides cite their sources. To correct or remove a listing, use the <a href="{FORM}">listing form</a>.</p></main>')

page("photo-credits/", "Photo Credits | Winston-Salem Wedding", "Photo credits and licenses for images used on WinstonSalemWedding.com.",
     '<main class="article"><h1>Photo credits</h1><p>Photos on this site come from Wikimedia Commons under the licenses below. Some were resized or cropped.</p><ul>' +
     "".join(f'<li><a href="{c["page"]}" rel="nofollow noopener">{e(c["file"])}</a> by {e(c["artist"])}, {c["license"]}</li>' for c in CREDITS.values()) +
     '</ul><p>Photos are general images of Winston-Salem and weddings. They don\'t show the work of any listed vendor unless stated.</p></main>', priority="0.3")

page("404-tmp/", "Page not found | Winston-Salem Wedding", "Page not found.", '<main class="article"><h1>Page not found</h1><p>Try our <a href="/venues/">venues</a>, <a href="/florists/">florists</a> or <a href="/guides/">guides</a>.</p></main>')
PAGES.pop(); os.replace("404-tmp/index.html", "404.html"); os.rmdir("404-tmp")
open("sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    "".join(f"<url><loc>{u}</loc><lastmod>{TODAY}</lastmod><priority>{p}</priority></url>\n" for u, p in PAGES) + "</urlset>\n")

print(len(PAGES), "pages")
