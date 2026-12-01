"""Builds docs/index.html for Deepak Sundriyal's portfolio. Edit the data lists, then run: python3 gen.py"""
from html import escape as E
import json

LIVE = "https://deepakchandrasundriyal.github.io/resort-websites/"
EMAIL, PHONE, WA = "deepaksundriyal2002@gmail.com", "+91 74282 66067", "917428266067"
GITHUB = "https://github.com/deepakchandrasundriyal"
LINKEDIN = "https://www.linkedin.com/in/deepak-sundriyal-077b02244/"

METRICS = [("70+", "automation systems built single-handedly"), ("4,000+", "Google Sheets merged into one platform"),
           ("90%", "lead conversion with automated lead capture"), ("6 h → 10 min", "daily checklist review time"),
           ("10+", "third-party API integrations")]

# Flagship platforms, shown as large navy cards. "shots" are screenshots in assets/img/systems/
FEATURES = [
 dict(name="SparrowSuite: one operations platform for a restaurant chain",
    org="Flying Sparrow Hospitality (FSH World), 2025", link="https://sparrowsuite.co.in", link_label="sparrowsuite.co.in",
    intro=["The four FSH brands (Nukkad, 1 Oak, Nest and Kipos) ran on more than 4,000 Google Sheets. I replaced them with one web platform that every outlet, manager and the head office now work in.",
           "I also integrated the AiSensy WhatsApp API for automatic guest messages, and added online payment to the Kipos events booking site, events.kipospb.com."],
    modules=["IVR call recognition", "Flow management", "Digital loyalty cards", "Ads lead capture", "Inventory management", "Performance scoring", "Training videos", "Duty roster", "Checklists with photo gallery", "Admin CRM", "PetPooja billing sync", "Chat-to-SQL analytics", "AiSensy WhatsApp API", "Event ticket payments"],
    stats=[("17+", "integrated modules"), ("4,000+", "sheets retired"), ("4", "restaurant brands")],
    tech=["PHP", "MySQL", "JavaScript", "jQuery / Ajax", "REST APIs", "Wasabi S3", "PetPooja API", "AiSensy API", "Payment gateway"], shots=[]),
 # Hotel CRM: heading + stats + modules only (no description, tech or screenshots)
 dict(solo=True, name="Hotel CRM and booking ERP I built", org="Previous company, hotel management", link="", link_label="", intro=[],
    modules=["Hotel directory", "Room categories", "Owner contracts", "Lease hotel owner bookings", "3-step booking flow", "Leads", "Travel agents", "Quotations", "Follow-up reminders", "Notifications", "Target vs achievement", "Commission and incentives", "Auto WhatsApp and email"],
    stats=[("10+", "connected modules"), ("3-step", "booking flow"), ("1", "dashboard for all sales work")],
    tech=[], shots=[]),
]

# What every CRM / ERP build includes
INCLUDES = [
 ("Google Sheets to one web system", "Data moves out of scattered sheets into one database, with search, history and no copies that disagree."),
 ("Login, roles and a day-one view", "Staff register and log in, and the first screen shows their own work: today's leads, follow-ups due and pending tasks."),
 ("Automatic WhatsApp and email", "Confirmations, reminders, follow-ups and reports go out on the triggers the company chooses, with no one copying and pasting."),
 ("Every employee's work on one dashboard", "Managers track targets, achievement, overdue follow-ups, conversions and commission per person, live."),
 ("Manual steps removed", "Calculations, reminders, approvals and reports run by themselves, so the team spends time on customers, not data entry."),
]

SYSTEMS = [
 dict(name="Intelligent call center with IVR", org="FSH World", metric="90%", mlabel="customer satisfaction",
      what="When a guest calls, the agent's screen shows who they are: profile, visit history, past feedback and loyalty tier (Silver, Golden, Premium).",
      tech=["PHP", "MySQL", "IVR integration", "JavaScript"], shot=""),
 dict(name="AI analytics assistant (chat to SQL)", org="FSH World", metric="Hours → seconds", mlabel="to get a customer segment",
      what="The marketing team types a question like “customers inactive for 3 months”. The assistant writes the SQL with the ChatGPT API, runs it and shows a chart or table, ready for targeted ads.",
      tech=["ChatGPT API", "PHP", "MySQL", "Charts"], shot=""),
 dict(name="Automated inventory management", org="FSH World", metric="Real time", mlabel="stock across all outlets",
      what="Every bill from PetPooja deducts raw materials automatically, because each menu item is mapped to its ingredients. Purchases and incoming stock are recorded in the same system.",
      tech=["PetPooja API", "PHP", "MySQL", "Cron jobs"], shot=""),
 dict(name="Ads lead capture system", org="FSH World", metric="90%", mlabel="lead conversion",
      what="New leads from ads pop up in real time for the sales team, with a follow-up reminder every 5 minutes until someone responds.",
      tech=["PHP", "MySQL", "JavaScript", "Real-time alerts"], shot=""),
 dict(name="Checklist management with photo proof", org="FSH World", metric="95% faster", mlabel="review: 6 hours to 10 minutes",
      what="Outlet teams submit daily checklists with photos stored on Wasabi S3. Managers review everything from one gallery instead of chasing files.",
      tech=["PHP", "MySQL", "Wasabi S3", "Image gallery"], shot=""),
 dict(name="Flow management system (FMS)", org="FSH World", metric="Full audit trail", mlabel="for every step of every process",
      what="Business processes built as flows, with conditional logic, forms that trigger the next step, and steps that can be skipped or split.",
      tech=["PHP", "MySQL", "jQuery", "Workflow engine"], shot=""),
 dict(name="B2B and B2C hotel booking platform", org="Fairlink Hotels", metric="Live", mlabel="availability and online payment",
      what="Booking platform for travel partners and direct guests across multiple hotels and resorts, with live availability checks and a payment gateway.",
      tech=["PHP", "MySQL", "Payment gateway", "REST APIs"], shot="", link="https://fairlinkhotels.com", link_label="fairlinkhotels.com"),
]

# Website portfolio, grouped by industry
INDUSTRIES = [("soft", "Web software"), ("shop", "E-commerce"), ("resort", "Luxury resorts"), ("wild", "Jungle and safari"), ("stay", "Mountain and heritage stays"), ("food", "Restaurants and bars")]
SITES = [
 ("sparrowsuite", "soft", "SparrowSuite", "FSH World, Delhi NCR", "Operations platform for a 4-brand restaurant chain. One login for every outlet, manager and the head office, replacing 4,000+ Google Sheets.", "Employee portal"),
 # needs assets/img/work/fairlinkgroup-full.jpg and -m.jpg first: ("fairlinkgroup", "soft", "Fairlink Group", "Hotel management, Delhi NCR", "Hotel CRM and booking ERP: leads, quotations, owner contracts, lease hotel bookings and an employee dashboard with targets and commission.", "Employee portal"),
 ("referloan", "soft", "Refer Loan (Upniva)", "Fintech, India", "Loan marketplace with eligibility checks, OTP verification and EMI calculators. I tested every release: functional, regression, UI, API and database.", "QA tested"),
 ("vohrastore", "shop", "Vohra's Store", "Khari Baoli, Delhi", "Online store for a healthy-snacks brand: roasted makhana in seven flavours, with product pages, search and category filters, cart, checkout, order tracking, gift sets and video reels.", "20+"),
 ("maravelle", "resort", "Maravelle Retreat & Spa", "Ubud, Bali", "Jungle-view villas and spa retreat with a booking bar on the hero.", 12),
 ("kalliste", "resort", "Kalliste Cliff Suites", "Oia, Santorini", "Cave suites above the caldera, with a light Aegean look and suite detail pages.", 12),
 ("halden", "resort", "Halden Alpine Lodge", "Zermatt, Switzerland", "A mountain lodge site with a bold editorial hero and ski-season stays.", 12),
 ("azurea", "resort", "Azurea Atoll Resort", "Maldives", "Overwater villas, lagoon experiences and an availability search on the hero.", 12),
 ("ramganga", "wild", "Ramganga Wilds", "Jim Corbett, India", "Jungle lodge with safari permits, cottages and a nature-first design.", 12),
 ("saagwan", "wild", "Saagwan Tented Camp", "Tadoba, India", "Tiger safari camp with tent and package pages, a month-by-month safari planner and GST-inclusive estimates.", 15),
 ("deodar", "stay", "Deodar Ridge", "Naggar, Kullu, India", "Mountain resort with cottages, treks and a warm Himalayan illustration style.", 12),
 # hidden: ("rangdhani", "stay", "Rang Dhani Homestay", "Jaisalmer, India", "Family-run desert homestay with rooms, home food, desert experiences and WhatsApp booking.", 8),
 ("ritu", "food", "Ritu", "Lower Parel, Mumbai", "Fine-dining tasting room with a seasonal menu, time-slot reservations and a live bill estimate.", 5),
 ("coalcopper", "food", "Coal & Copper Bar + Grill", "Indiranagar, Bengaluru", "Family bar and grill with a filterable menu, live happy-hour status and table and party booking.", 5),
]
SITE_TECH = ["HTML5", "CSS3", "Bootstrap 5", "JavaScript"]
URLS = {"vohrastore": "https://deepakchandrasundriyal.github.io/vohrastore/dist/home-2.html",
        "sparrowsuite": "https://sparrowsuite.co.in", "fairlinkgroup": "https://fairlinkgroup.com", "referloan": "https://upniva.com"}
def site_url(sid): return URLS.get(sid, LIVE + sid + "/")
SHIPPED = ["a hotel CRM with automated bookings", "an IVR call center", "a chat-to-SQL AI assistant", "real-time inventory from billing data", "an ads lead capture system", "a B2B and B2C hotel booking platform", "an e-commerce store with cart and checkout"]

SERVICES = [
 ("Business websites and web apps", "A fast, mobile-first site for any business, with product or service pages, booking, enquiry or checkout flows and WhatsApp contact. Hosted and handed over with the code.", ["Booking, enquiry and order forms", "Product, service and pricing pages", "SEO basics and Google Maps"]),
 ("Business automation", "Turn repeated manual work into flows that run on their own: leads, reminders, reports, approvals and WhatsApp messages.", ["n8n, Zapier, Google Apps Script", "WhatsApp Business API", "Google Sheets to database"]),
 ("Custom ERP, CRM and dashboards", "Replace your Google Sheets with web software built around how your business actually works: logins for every employee, automatic WhatsApp and email, and one dashboard that tracks everyone's work.", ["PHP and Laravel", "MySQL design and tuning", "Role-based access", "Employee work dashboards"]),
 ("AI features and integrations", "Connect your billing, CRM and ad platforms, and add AI where it saves time, like asking your data questions in plain English.", ["ChatGPT and Claude APIs", "REST API integrations", "Natural language to SQL"]),
]

EXPERIENCE = [
 ("Full Stack Developer", "Flying Sparrow Hospitality (FSH World)", "Mar 2025 – present", "Delhi NCR",
  "Single-handedly built 70+ automation systems for a multi-outlet restaurant chain (Nukkad, 1 Oak, Nest, Kipos), including the SparrowSuite platform.",
  ["Built the IVR call center, flow management system, ads lead capture and checklist system", "Integrated the PetPooja billing API for live customer and transaction data",
   "Integrated the AiSensy WhatsApp API and added online payment to the events booking site (events.kipospb.com)", "Delivered the performance scoring dashboard, training video manager, duty roster and admin CRM"],
  [("sparrowsuite.co.in", "https://sparrowsuite.co.in"), ("events.kipospb.com", "https://events.kipospb.com")]),
 ("Backend Developer", "Fairlink Hotels", "Sep 2023 – Mar 2025", "Delhi NCR",
  "Maintained and extended hospitality management systems across multiple hotel and resort properties.",
  ["Built a B2B and B2C hotel booking platform with live availability and payment gateway", "Added features to company CRM systems and integrated third-party software", "Fixed bugs and tracked issues for the group's websites"],
  [("fairlinkhotels.com", "https://fairlinkhotels.com"), ("fairlinkhospitality.com", "https://fairlinkhospitality.com"), ("fairlinkgroup.com", "https://fairlinkgroup.com")]),
 ("QA Tester (manual testing)", "Refer Loan Private Limited", "Feb 2023 – Sep 2023", "Remote",
  "Tested a fintech web application before each release.",
  ["Functional, regression, UI, API and database testing", "Logged and tracked defects with developers and business teams"],
  [("upniva.com", "https://upniva.com")]),
]

SKILLS = [("Backend", ["PHP", "Laravel", "REST APIs", "JWT authentication"]),
          ("Frontend", ["JavaScript", "jQuery", "Ajax", "HTML5", "CSS3", "Bootstrap"]),
          ("Database", ["MySQL", "Database architecture", "Query optimization"]),
          ("Automation", ["n8n", "Zapier", "Google Apps Script", "WhatsApp Business API", "IVR integration"]),
          ("AI", ["ChatGPT API", "Claude AI", "Natural language to SQL", "AI-assisted development"]),
          ("Cloud and tools", ["Wasabi S3", "cPanel", "Git", "GitHub", "Bitbucket", "JIRA", "Postman", "MySQL Workbench", "VS Code"])]

EDUCATION = [("B.Tech in Computer Science", "Delhi Institute of Technology and Management, Sonipat", "2024 – 2027 (correspondence)"),
             ("Diploma in Engineering", "Government Polytechnic, Kashipur", "2019 – 2022")]
CERTS = ["Generative AI Mastermind, Outskill", "CCNA (Cisco Certified Network Associate)", "MCSA (Microsoft Certified Solutions Associate)"]

# ---------------------------------------------------------------------------
def chips(xs): return "".join(f"<li>{E(x)}</li>" for x in xs)
def ext(href, label): return f'<a class="ext" href="{href}" target="_blank" rel="noopener">{E(label)}<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M5 3h8v8M13 3 4 12" fill="none" stroke="currentColor" stroke-width="1.6"/></svg></a>'

def system_row(s):
    shot = f'<img class="sys-shot" src="{s["shot"]}" alt="Screenshot of {E(s["name"])}" loading="lazy">' if s.get("shot") else ""
    link = ext(s["link"], s["link_label"]) if s.get("link") else ""
    return f'''<article class="sys">{shot}
        <div class="sys-main"><h3>{E(s["name"])}</h3><p class="sys-org">{E(s["org"])}</p><p>{E(s["what"])}</p><ul class="tech">{chips(s["tech"])}</ul>{link}</div>
        <div class="sys-metric"><b>{E(s["metric"])}</b><span>{E(s["mlabel"])}</span></div>
      </article>'''

def site_card(s):
    sid, ind, name, loc, desc, pages = s
    return f'''<article class="site" data-ind="{ind}">
          <a class="site-shot" href="{site_url(sid)}" target="_blank" rel="noopener" aria-label="Open the {E(name)} website" data-tilt>
            <span class="browser"><span class="bar"><i></i><i></i><i></i><em>{E(name)}</em></span><span class="view"><img class="full" src="assets/img/work/{sid}-full.jpg" alt="Full home page of {E(name)}" loading="lazy" width="720"></span><span class="hint">Hover to scroll the page</span></span>
            <img class="phone" src="assets/img/work/{sid}-m.jpg" alt="" loading="lazy" width="300" height="650">
          </a>
          <div class="site-t">
            <h4>{E(name)}</h4><p class="loc">{E(loc)} <span>{pages if isinstance(pages, str) and not pages[0].isdigit() else f"{pages} pages"}</span></p>
            <p>{E(desc)}</p>
            {ext(site_url(sid), "View live site")}
          </div>
        </article>'''

def feature_card(F):
    shots = ""
    if F["shots"]:
        shots = '<div class="feature-shots">' + "".join(f'<img src="{src}" alt="{E(alt)}" loading="lazy" width="1583" height="904">' for src, alt in F["shots"]) + "</div>"
    link = ext(F["link"], F["link_label"]) if F.get("link") else ""
    head = f'<p class="sys-org">{E(F["org"])}</p><h3>{E(F["name"])}</h3>' if F.get("solo") else ""
    side = f'''<div class="feature-side">
            {head}
            <dl class="fstats">{"".join(f'<div><dd data-count>{E(n)}</dd><dt>{E(l)}</dt></div>' for n, l in F["stats"])}</dl>
            <h4>Modules</h4>
            <ul class="mods" data-stagger>{chips(F["modules"])}</ul>
          </div>'''
    if F.get("solo"):
        return f'<article class="feature feature-solo" data-rv>\n          {side}\n        </article>'
    return f'''<article class="feature" data-rv>
          {shots}
          <div class="feature-t">
            <p class="sys-org">{E(F["org"])}</p>
            <h3>{E(F["name"])}</h3>
            {"".join(f"<p>{E(p)}</p>" for p in F["intro"])}
            <ul class="tech">{chips(F["tech"])}</ul>
            {link}
          </div>
          <div class="feature-side">
            <dl class="fstats">{"".join(f'<div><dd data-count>{E(n)}</dd><dt>{E(l)}</dt></div>' for n, l in F["stats"])}</dl>
            <h4>Modules</h4>
            <ul class="mods" data-stagger>{chips(F["modules"])}</ul>
          </div>
        </article>'''

html = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Deepak Sundriyal | Full Stack Developer, PHP, Laravel and Automation</title>
  <meta name="description" content="Deepak Sundriyal is a full stack developer in New Delhi who builds custom web software, ERP, automation and AI systems, and websites for businesses in any industry.">
  <meta property="og:title" content="Deepak Sundriyal | Full Stack Developer">
  <meta property="og:description" content="Custom web software, automation and AI for any business. 70+ systems shipped. PHP, Laravel, MySQL, APIs and AI.">
  <meta property="og:image" content="assets/img/deepak.jpg">
  <meta property="og:type" content="website">
  <meta name="theme-color" content="#14213a">
  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%2314213a'/%3E%3Ctext x='32' y='42' font-family='Arial' font-weight='700' font-size='26' text-anchor='middle' fill='%23f0b44c'%3EDS%3C/text%3E%3C/svg%3E">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700;12..96,800&family=IBM+Plex+Sans:wght@400;500;600&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="assets/css/style.css">
  <script type="application/ld+json">{{"@context":"https://schema.org","@type":"Person","name":"Deepak Sundriyal","jobTitle":"Full Stack Developer","email":"mailto:{EMAIL}","telephone":"{PHONE}","address":{{"@type":"PostalAddress","addressLocality":"New Delhi","addressCountry":"IN"}},"worksFor":{{"@type":"Organization","name":"Flying Sparrow Hospitality"}},"sameAs":{json.dumps([u for u in (GITHUB, LINKEDIN) if u])}}}</script>
</head>
<body>
  <a class="skip" href="#main">Skip to content</a>
  <div class="progress" aria-hidden="true"><span></span></div>
  <header class="hdr" id="top">
    <div class="wrap hdr-in">
      <a class="brand" href="#top"><span class="mono-mark" aria-hidden="true">DS</span>Deepak Sundriyal</a>
      <nav class="nav" id="nav" aria-label="Main">
        <a href="#systems">Systems</a><a href="#websites">Websites</a><a href="#services">Services</a><a href="#experience">Experience</a><a href="#contact">Contact</a>
        <a class="btn btn-small" href="assets/Deepak-Sundriyal-Resume.pdf" download>Download resume</a>
      </nav>
      <button class="menu-btn" id="menuBtn" aria-label="Open menu" aria-expanded="false" aria-controls="nav"><span></span><span></span></button>
    </div>
  </header>

  <main id="main">
    <section class="hero">
      <div class="wrap hero-in">
        <div class="hero-t">
          <p class="hello">Deepak Sundriyal, full stack developer in New Delhi</p>
          <h1>I build the software that runs your business.</h1>
          <p class="lead">3.5+ years of PHP, Laravel, MySQL and automation. At FSH World I replaced 4,000+ Google Sheets with one web platform, and I've shipped 70+ systems that take manual work off teams: CRMs and booking ERPs, automatic WhatsApp and email, dashboards that track every employee's work, third-party API integrations, and an AI that answers business questions in plain English.</p>
          <p class="shipped">Recently shipped <span class="rot" data-rot='{json.dumps(SHIPPED)}' aria-live="polite">{E(SHIPPED[0])}</span></p>
          <div class="ctas">
            <a class="btn" href="#contact" data-type="job">Hire me</a>
            <a class="btn btn-ghost" href="#contact" data-type="freelance">Start a freelance project</a>
          </div>
          <p class="avail"><span class="pulse" aria-hidden="true"></span>Available to join within 15 days. Open to freelance work.</p>
        </div>
        <figure class="hero-photo">
          <img src="assets/img/deepak.gif" alt="Deepak Sundriyal at his desk" width="410" height="410">
        </figure>
      </div>
    </section>

    <section class="ledger" aria-label="Results">
      <div class="wrap"><dl class="ledger-in">{"".join(f'<div data-rv><dt>{E(l)}</dt><dd data-count>{E(n)}</dd></div>' for n, l in METRICS)}</dl></div>
    </section>

    <section class="sec" id="systems">
      <div class="wrap">
        <div class="sec-head"><h2 data-split>Systems I've built</h2><p>Real software in daily use at a restaurant chain and a hotel group. Built, shipped and maintained by me.</p></div>

        {"".join(feature_card(F) for F in FEATURES)}

        <div class="includes" data-rv>
          <h3>What every CRM and ERP I build includes</h3>
          <ol data-stagger>{"".join(f'<li><b>{E(h)}</b><span>{E(p)}</span></li>' for h, p in INCLUDES)}</ol>
        </div>

        <div class="systems" data-stagger>{"".join(system_row(s) for s in SYSTEMS)}</div>
      </div>
    </section>

    <section class="sec sec-tint" id="websites">
      <div class="wrap">
        <div class="sec-head"><h2 data-split>Websites, by industry</h2><p>Websites across industries, from e-commerce to travel and food, each with booking, reservation or shopping flows and a mobile layout. All of them are live, so you can click through.</p></div>
        <div class="filters" role="group" aria-label="Filter by industry">
          <button type="button" class="is-on" data-f="all" aria-pressed="true">All <span>{len(SITES)}</span></button>
          {"".join(f'<button type="button" data-f="{k}" aria-pressed="false">{E(l)} <span>{sum(1 for s in SITES if s[1] == k)}</span></button>' for k, l in INDUSTRIES)}
        </div>
        {"".join(f'<div class="ind" data-group="{k}"><h3>{E(l)}</h3><div class="sites" data-stagger>{"".join(site_card(s) for s in SITES if s[1] == k)}</div></div>' for k, l in INDUSTRIES)}
        <p class="stack-note">Hand-coded with HTML, CSS and JavaScript, with Bootstrap 5 on most sites. No page builders. <a href="{LIVE}" target="_blank" rel="noopener">See all on GitHub Pages</a></p>
      </div>
    </section>

    <section class="sec" id="services">
      <div class="wrap">
        <div class="sec-head"><h2 data-split>What I can build for your business</h2><p>For founders, business owners and teams in any industry who want less manual work.</p></div>
        <div class="services" data-stagger>{"".join(f'<article class="svc"><h3>{E(h)}</h3><p>{E(p)}</p><ul>{chips(li)}</ul></article>' for h, p, li in SERVICES)}</div>
        <div class="svc-cta"><p>Have a process that eats hours every week? Tell me about it.</p><a class="btn" href="#contact" data-type="freelance">Discuss your project</a></div>
      </div>
    </section>

    <section class="sec sec-tint" id="experience">
      <div class="wrap two">
        <div>
          <h2>Experience</h2>
          <ol class="timeline" data-timeline>{"".join(f'''<li><div class="tl-when">{E(w)}<span>{E(loc)}</span></div><div class="tl-body"><h3>{E(role)}</h3><p class="tl-org">{E(org)}</p><p>{E(sumy)}</p><ul>{chips(pts)}</ul><p class="tl-links">{" ".join(ext(u, l) for l, u in links)}</p></div></li>''' for role, org, w, loc, sumy, pts, links in EXPERIENCE)}</ol>
        </div>
        <aside class="side">
          <h2>Skills</h2>
          <dl class="skills">{"".join(f'<div><dt>{E(g)}</dt><dd><ul>{chips(xs)}</ul></dd></div>' for g, xs in SKILLS)}</dl>
          <h2 class="mt">Education</h2>
          <ul class="edu">{"".join(f'<li><b>{E(a)}</b><span>{E(b)}</span><small>{E(c)}</small></li>' for a, b, c in EDUCATION)}</ul>
          <h2 class="mt">Certifications</h2>
          <ul class="certs">{chips(CERTS)}</ul>
        </aside>
      </div>
    </section>

    <section class="contact" id="contact">
      <div class="wrap two">
        <div>
          <h2 data-split>Let's work together</h2>
          <p class="lead">Hiring for a full stack or automation role, or need a website or system built? Send a message and I'll reply within a day.</p>
          <ul class="channels">
            <li><span>Email</span><a href="mailto:{EMAIL}">{EMAIL}</a></li>
            <li><span>Phone</span><a href="tel:+917428266067">{PHONE}</a></li>
            <li><span>WhatsApp</span><a href="https://wa.me/{WA}?text={'Hi%20Deepak%2C%20I%20saw%20your%20portfolio.'}" target="_blank" rel="noopener">Chat on WhatsApp</a></li>
            <li><span>GitHub</span><a href="{GITHUB}" target="_blank" rel="noopener">deepakchandrasundriyal</a></li>
            {f'<li><span>LinkedIn</span><a href="{LINKEDIN}" target="_blank" rel="noopener">View profile</a></li>' if LINKEDIN else ""}
            <li><span>Based in</span>New Delhi, India. Open to Delhi NCR and remote.</li>
          </ul>
          <a class="btn btn-light" href="assets/Deepak-Sundriyal-Resume.pdf" download>Download resume (PDF)</a>
        </div>
        <form class="form" id="contactForm" novalidate>
          <fieldset class="seg"><legend>I'm getting in touch about</legend>
            <label><input type="radio" name="type" value="job" checked><span>A job opportunity</span></label>
            <label><input type="radio" name="type" value="freelance"><span>A freelance project</span></label>
            <label><input type="radio" name="type" value="other"><span>Something else</span></label>
          </fieldset>
          <label class="fld"><span>Your name</span><input name="name" required autocomplete="name"></label>
          <label class="fld"><span>Your email</span><input name="email" type="email" required autocomplete="email"></label>
          <label class="fld"><span id="msgLabel">Role and company</span><textarea name="msg" rows="5" required></textarea></label>
          <p class="err" id="formErr" role="alert" hidden></p>
          <div class="form-actions"><button class="btn" type="submit">Send by email</button><button class="btn btn-ghost-light" type="button" id="waBtn">Send on WhatsApp</button></div>
          <p class="form-note">Both buttons open your email or WhatsApp app with the message filled in.</p>
        </form>
      </div>
    </section>
  </main>

  <footer class="ftr">
    <div class="wrap ftr-in"><span>© <span id="yr"></span> Deepak Sundriyal</span><a href="#top">Back to top</a></div>
  </footer>
  <script src="assets/js/main.js"></script>
</body>
</html>
'''
# GitHub Pages publishes the docs/ folder of main
open("docs/index.html", "w", encoding="utf-8").write(html)
print("built docs/index.html")
