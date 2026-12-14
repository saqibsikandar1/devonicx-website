"""Generates the Devonicx static website.
Run: python3 build.py <output_dir>
"""
import sys, os, html
from icons import i
from services_data import SERVICES

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SITE = "https://devonicx.com"
PHONE = "+92 308 0708887"
PHONE_LINK = "+923080708887"
WA_LINK = "https://wa.me/923080708887"
EMAIL = "contact@devonicx.com"
ADDRESS = "Pakistan"  # PLACEHOLDER: full office address
SOCIAL = [("facebook", "#"), ("linkedin", "#"), ("instagram", "#"), ("x", "#"), ("youtube", "#")]  # PLACEHOLDER: social URLs

COMPANY = [("about-us", "About Us", "users"), ("how-we-work", "How We Work", "settings"),
           ("partner-with-us", "Partner With Us", "handshake"), ("engagement-model", "Engagement Models", "briefcase"),
           ("life-at-devonicx", "Life at Devonicx", "heart")]

def esc(s): return html.escape(s, quote=True)

def head(title, desc, path):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{SITE}/{path}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}/{path}">
<meta property="og:image" content="{SITE}/assets/img/logo.png">
<meta name="theme-color" content="#14243c">
<link rel="icon" type="image/png" href="/assets/img/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/style.css">
</head>
<body>
"""

def header(active=""):
    comp = "".join(f'<a href="/{s}"><span class="ic">{i(ic)}</span>{n}</a>' for s, n, ic in COMPANY)
    serv = "".join(f'<a href="/{s["slug"]}"><span class="ic">{i(s["icon"])}</span>{s["name"]}</a>' for s in SERVICES)
    soc = "".join(f'<a href="{u}" aria-label="{n}" target="_blank" rel="noopener">{i(n)}</a>' for n, u in SOCIAL)
    a = lambda k: ' class="active"' if active == k else ""
    return f"""<div class="topbar"><div class="container">
<div class="tb-left"><a href="tel:{PHONE_LINK}">{i("phone")}{PHONE}</a><a href="mailto:{EMAIL}">{i("mail")}{EMAIL}</a></div>
<div class="tb-social">{soc}</div></div></div>
<header class="header"><div class="container">
<a class="logo" href="/" aria-label="Devonicx home"><img src="/assets/img/logo.png" alt="Devonicx" width="246" height="60"></a>
<ul class="nav">
<li><a href="/"{a("home")}>Home</a></li>
<li class="has-sub"><a href="/about-us"{a("company")}>Company {i("chev")}</a><div class="dropdown">{comp}</div></li>
<li class="has-sub"><a href="/services"{a("services")}>Services {i("chev")}</a><div class="dropdown wide">{serv}</div></li>
<li><a href="/blog"{a("blog")}>Blog</a></li>
<li><a href="/contact-us"{a("contact")}>Contact</a></li>
</ul>
<div class="header-cta"><a class="btn btn-primary" href="/contact-us">Get a Quote {i("arrow")}</a>
<button class="burger" aria-label="Open menu" aria-expanded="false">{i("menu")}</button></div>
</div></header>
<main>
"""

def footer():
    soc = "".join(f'<a href="{u}" aria-label="{n}" target="_blank" rel="noopener">{i(n)}</a>' for n, u in SOCIAL)
    serv = "".join(f'<li><a href="/{s["slug"]}">{s["name"]}</a></li>' for s in SERVICES[:7])
    comp = "".join(f'<li><a href="/{s}">{n}</a></li>' for s, n, _ in COMPANY)
    return f"""</main>
<section class="social-strip"><div class="container"><h3>Don't forget to follow us on social media.</h3><div class="socials">{soc}</div></div></section>
<footer class="footer"><div class="container cols">
<div><a class="f-logo" href="/"><img src="/assets/img/logo-white.png" alt="Devonicx" width="246" height="60"></a>
<p>Devonicx is a software development company building websites, apps, custom software and digital experiences that help businesses grow.</p></div>
<div><h4>Quick Links</h4><ul><li><a href="/">Home</a></li><li><a href="/services">Services</a></li><li><a href="/blog">Blog</a></li><li><a href="/contact-us">Contact Us</a></li><li><a href="/privacy-policy">Privacy Policy</a></li></ul></div>
<div><h4>Company</h4><ul>{comp}</ul></div>
<div><h4>Services</h4><ul>{serv}</ul></div>
<div><h4>Contact Details</h4><ul class="contact">
<li>{i("phone")}<a href="tel:{PHONE_LINK}">{PHONE}</a></li>
<li>{i("mail")}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
<li>{i("pin")}<span>{ADDRESS}</span></li>
<li>{i("clock")}<span>Mon – Sat, 10:00 AM – 7:00 PM (PKT)</span></li></ul></div>
</div>
<div class="footer-bottom"><div class="container"><span>© <span data-year>2026</span> Devonicx. All rights reserved.</span>
<div class="links"><a href="/privacy-policy">Privacy Policy</a><a href="/sitemap.xml">Sitemap</a></div></div></div>
</footer>
<a class="wa" href="{WA_LINK}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">{i("whatsapp")}</a>
<button class="to-top" aria-label="Scroll to top">{i("up")}</button>
<script src="/assets/js/main.js" defer></script>
</body>
</html>
"""

def page(path, title, desc, body, active=""):
    return head(title, desc, path) + header(active) + body + footer()

def banner(title, text, crumb, actions=True):
    act = f'<div class="actions"><a class="btn btn-primary" href="/contact-us">Book a Free Consultation {i("arrow")}</a><a class="btn btn-outline" href="tel:{PHONE_LINK}">{i("phone")} Call Us</a></div>' if actions else ""
    return f'<section class="page-hero"><div class="container"><div class="crumbs"><a href="/">Home</a> / {crumb}</div><h1>{title}</h1><p>{text}</p>{act}</div></section>'

def head2(eyebrow, title, text=""):
    p = f"<p>{text}</p>" if text else ""
    return f'<div class="section-head reveal"><span class="eyebrow">{eyebrow}</span><h2>{title}</h2>{p}</div>'

def cta(title="Have a project in mind? Let's build it together.", text="Tell us about your idea and get a free consultation and quote within 24 hours.", btn="Start Your Project"):
    return f'<section class="section" style="padding-top:0"><div class="container"><div class="cta-band reveal"><div><h2>{title}</h2><p>{text}</p></div><a class="btn btn-navy" href="/contact-us">{btn} {i("arrow")}</a></div></div></section>'

def cards(items, cols="g3", link=False, dark=False):
    out = []
    for it in items:
        ic, t, d = it[0], it[1], it[2]
        l = f'<a class="link-arrow" href="{it[3]}">Read more {i("arrow")}</a>' if link and len(it) > 3 else ""
        out.append(f'<div class="card{" dark" if dark else ""} reveal"><div class="icon-box">{i(ic)}</div><h3>{t}</h3><p>{d}</p>{l}</div>')
    return f'<div class="grid {cols}">{"".join(out)}</div>'

def stats(items, cls=""):
    # PLACEHOLDER numbers: confirm real figures
    s = "".join(f'<div class="stat"><strong data-count="{n}" data-suffix="{suf}">0{suf}</strong><span>{lbl}</span></div>' for n, suf, lbl in items)
    return f'<div class="stats {cls} reveal">{s}</div>'

def faq(items):
    return '<div class="faq">' + "".join(f'<details class="reveal"><summary>{q}</summary><p>{a}</p></details>' for q, a in items) + "</div>"

PROCESS = [("Discovery & Requirements", "We learn your goals, users and constraints, and agree on clear success criteria."),
           ("Planning & Proposal", "Scope, timeline, milestones and budget laid out in a transparent proposal."),
           ("UI/UX Design", "Wireframes and visual designs you review and approve before any build starts."),
           ("Development", "Agile sprints with regular demos so you see progress every week."),
           ("Quality Assurance", "Manual and automated testing across devices, browsers and edge cases."),
           ("Launch & Support", "Smooth deployment, training and ongoing maintenance as you grow.")]

def steps(items):
    return '<div class="steps">' + "".join(f'<div class="step reveal"><div class="num">{n:02d}</div><h3>{t}</h3><p>{d}</p></div>' for n, (t, d) in enumerate(items, 1)) + "</div>"

# ---------- SVG illustrations (original) ----------
HERO_SVG = """<svg viewBox="0 0 560 460" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Illustration of a code editor and analytics dashboard">
<defs><linearGradient id="g1" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1ED992"/><stop offset="1" stop-color="#5be8b5"/></linearGradient></defs>
<rect x="40" y="40" width="400" height="290" rx="18" fill="#fff"/>
<rect x="40" y="40" width="400" height="40" rx="18" fill="#eef3f9"/><rect x="40" y="62" width="400" height="18" fill="#eef3f9"/>
<circle cx="66" cy="60" r="6" fill="#ff6b6b"/><circle cx="86" cy="60" r="6" fill="#ffc542"/><circle cx="106" cy="60" r="6" fill="#1ED992"/>
<g font-family="monospace" font-size="13">
<rect x="64" y="102" width="70" height="10" rx="5" fill="#25426C"/><rect x="142" y="102" width="110" height="10" rx="5" fill="#1ED992"/>
<rect x="84" y="126" width="90" height="10" rx="5" fill="#9fb1c9"/><rect x="182" y="126" width="140" height="10" rx="5" fill="#25426C"/>
<rect x="84" y="150" width="160" height="10" rx="5" fill="#1ED992" opacity=".6"/><rect x="252" y="150" width="60" height="10" rx="5" fill="#9fb1c9"/>
<rect x="104" y="174" width="120" height="10" rx="5" fill="#25426C" opacity=".8"/><rect x="232" y="174" width="80" height="10" rx="5" fill="#1ED992"/>
<rect x="104" y="198" width="200" height="10" rx="5" fill="#9fb1c9"/>
<rect x="84" y="222" width="70" height="10" rx="5" fill="#25426C"/>
<rect x="64" y="246" width="40" height="10" rx="5" fill="#9fb1c9"/>
<rect x="64" y="280" width="140" height="30" rx="15" fill="url(#g1)"/></g>
<rect x="300" y="190" width="230" height="200" rx="18" fill="#1b3152" stroke="rgba(255,255,255,.12)"/>
<text x="322" y="224" fill="#c3d0e2" font-family="sans-serif" font-size="13" font-weight="700">Growth</text>
<text x="322" y="252" fill="#fff" font-family="sans-serif" font-size="24" font-weight="800">+128%</text>
<polyline points="322,350 360,330 392,338 424,300 456,310 500,262" fill="none" stroke="#1ED992" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
<g fill="#1ED992" opacity=".25"><rect x="322" y="360" width="22" height="12" rx="3"/><rect x="354" y="352" width="22" height="20" rx="3"/><rect x="386" y="346" width="22" height="26" rx="3"/><rect x="418" y="336" width="22" height="36" rx="3"/><rect x="450" y="324" width="22" height="48" rx="3"/><rect x="482" y="310" width="22" height="62" rx="3"/></g>
<rect x="0" y="300" width="150" height="120" rx="16" fill="#fff"/>
<rect x="18" y="318" width="40" height="40" rx="10" fill="#e8fbf3"/><path d="M30 338l6 6 12-12" stroke="#14b97a" stroke-width="3" fill="none" stroke-linecap="round"/>
<rect x="18" y="370" width="110" height="9" rx="4.5" fill="#25426C"/><rect x="18" y="388" width="80" height="9" rx="4.5" fill="#c8d3e1"/>
<circle cx="490" cy="70" r="46" fill="url(#g1)"/><path d="M474 70l10 10 22-22" stroke="#14243c" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
</svg>"""

def team_svg():
    return """<svg viewBox="0 0 600 440" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Illustration of a team collaborating">
<rect width="600" height="440" fill="#eef3f9"/>
<circle cx="480" cy="90" r="120" fill="#1ED992" opacity=".18"/><circle cx="90" cy="380" r="110" fill="#25426C" opacity=".1"/>
<rect x="150" y="110" width="300" height="190" rx="14" fill="#fff" stroke="#d5deea"/>
<rect x="170" y="130" width="120" height="12" rx="6" fill="#25426C"/><rect x="170" y="154" width="200" height="10" rx="5" fill="#c8d3e1"/>
<rect x="170" y="184" width="80" height="90" rx="10" fill="#e8fbf3"/><rect x="262" y="204" width="80" height="70" rx="10" fill="#1ED992" opacity=".6"/><rect x="354" y="164" width="76" height="110" rx="10" fill="#25426C" opacity=".85"/>
<rect x="270" y="300" width="60" height="30" fill="#c8d3e1"/><rect x="220" y="328" width="160" height="10" rx="5" fill="#9fb1c9"/>
<g><circle cx="100" cy="230" r="34" fill="#25426C"/><rect x="58" y="268" width="84" height="110" rx="40" fill="#25426C"/><circle cx="100" cy="230" r="26" fill="#f2c9a5"/></g>
<g><circle cx="500" cy="230" r="34" fill="#14243c"/><rect x="458" y="268" width="84" height="110" rx="40" fill="#1ED992"/><circle cx="500" cy="232" r="26" fill="#c98e63"/></g>
<rect x="0" y="378" width="600" height="62" fill="#dfe7f1"/>
</svg>"""

# ---------- HOME ----------
def home():
    services6 = [(s["icon"], s["name"], s["short"], "/" + s["slug"]) for s in SERVICES[:6]]
    top = "".join(f'<a class="service-tile reveal" href="/{s["slug"]}"><div class="icon-box">{i(s["icon"])}</div><div><h3>{s["name"]}</h3><p>{s["short"]}</p><span class="link-arrow" style="margin-top:10px">Read more {i("arrow")}</span></div></a>' for s in SERVICES)
    tst = [("A.K.", "Founder, E-commerce Startup", "Devonicx rebuilt our online store from the ground up. Pages load faster, checkout is smoother and our sales have grown steadily since launch."),
           ("S.R.", "Operations Manager, Logistics Firm", "They understood our workflow quickly and delivered a custom dashboard that saves our team hours every week."),
           ("M.H.", "Product Lead, SaaS Company", "Clear communication, weekly demos and solid engineering. Working with Devonicx felt like having an in-house team."),
           ("F.N.", "Marketing Director, Retail Brand", "Our new brand identity and website finally reflect who we are. The feedback from customers has been fantastic."),
           ("U.A.", "CEO, Education Platform", "The mobile app they built is stable, intuitive and well-reviewed by our students. Highly recommended."),
           ("H.Z.", "Project Manager, Healthcare Startup", "Their QA process caught issues we would have missed. Our release went out without a single critical bug.")]  # PLACEHOLDER testimonials
    tcards = "".join(f'<div class="t-card"><div class="stars">★★★★★</div><blockquote>“{q}”</blockquote><div class="t-person"><div class="avatar">{n[0]}{n[2]}</div><div><strong>{n}</strong><span>{r}</span></div></div></div>' for n, r, q in tst)
    posts = blog_posts()[:3]
    logos = "".join(f'<div class="logo-ph reveal">CLIENT LOGO</div>' for _ in range(12))  # PLACEHOLDER client logos
    why = [("users", "Dedicated, skilled team", "Designers, developers and QA engineers who work as an extension of your team."),
           ("chat", "Transparent communication", "A single point of contact, weekly updates and full visibility into progress."),
           ("zap", "On-time delivery", "Agile sprints and clear milestones keep projects on schedule and on budget."),
           ("shield", "Quality & security", "Code reviews, testing and secure practices on every project."),
           ("handshake", "Flexible engagement", "Fixed-price, dedicated team or hourly models to suit your needs."),
           ("refresh", "Support after launch", "We stay with you for updates, improvements and scaling.")]
    body = f"""
<section class="hero"><div class="container">
<div class="reveal in"><span class="eyebrow" style="color:#1ED992">Software Development Company</span>
<h1>We turn bold ideas into <br><span class="typed" data-words='["powerful software","stunning websites","mobile apps","lasting brands","AI solutions"]'>powerful software</span></h1>
<p class="lead">Devonicx designs and builds websites, mobile apps and custom software that help businesses launch faster, work smarter and grow with confidence.</p>
<div class="actions"><a class="btn btn-primary" href="/contact-us">Get a Free 30-Minute Consultation {i("arrow")}</a><a class="btn btn-outline" href="/services">Explore Services</a></div>
<div class="hero-badges"><div><strong>50+</strong><span>Projects delivered</span></div><div><strong>98%</strong><span>Client satisfaction</span></div><div><strong>24/7</strong><span>Support</span></div></div>
</div>
<div class="hero-art reveal in">{HERO_SVG}</div>
</div></section>

<section class="section"><div class="container split">
<div class="reveal"><div class="media-card">{team_svg()}<div class="float-badge"><span class="ic">{i("trophy")}</span><div><strong>100%</strong><span>Commitment to quality</span></div></div></div></div>
<div class="reveal"><span class="eyebrow">Who We Are</span><h2>Turning your ideas into reality</h2>
<p>Devonicx is a full-service software development company. We bring strategy, design and engineering together under one roof, so you have one reliable partner from the first idea to launch and beyond.</p>
<p>Whether you're a startup validating a new product or an established business modernising its systems, we build digital solutions that are fast, secure and made to scale.</p>
<ul class="checks"><li>{i("check")}End-to-end delivery: strategy, design, development and QA</li><li>{i("check")}Agile process with weekly demos and full transparency</li><li>{i("check")}Modern, scalable technology and clean code you own</li></ul>
<div style="margin-top:30px"><a class="btn btn-navy" href="/about-us">More About Us {i("arrow")}</a></div></div>
</div></section>

<section class="section soft"><div class="container">
{head2("What We Do", "Services we offer", "From your first website to complex enterprise platforms, we cover every stage of your digital journey.")}
{cards(services6, "g3", link=True)}
</div></section>

<section class="section"><div class="container">
{head2("Expertise", "Top services we're known for", "Proven, end-to-end services that our clients come back for, built around quality and measurable results.")}
<div class="grid g3">{top}</div>
</div></section>

<section class="section" style="padding-top:0"><div class="container">
{stats([(5,"+","Years of Experience"),(50,"+","Projects Delivered"),(30,"+","Happy Clients"),(15,"+","Team Members"),(10,"+","Countries Served"),(98,"%","Client Retention")])}
</div></section>

<section class="section soft"><div class="container">
{head2("Why Devonicx", "Why businesses choose us", "We combine technical depth with a genuine focus on your goals.")}
{cards(why, "g3")}
</div></section>

<section class="section"><div class="container">
{head2("How We Work", "From idea to launch in six clear steps", "A proven process that keeps you informed and in control at every stage.")}
{steps(PROCESS)}
</div></section>

<section class="section soft"><div class="container">
{head2("Testimonials", "Words of appreciation", "What our clients say about working with Devonicx.")}
<div class="t-slider reveal"><div class="t-track">{tcards}</div></div>
<div class="t-nav"><button class="t-prev" aria-label="Previous">{i("left")}</button><button class="t-next" aria-label="Next">{i("right")}</button></div>
</div></section>

{cta("Unlock the full story of Devonicx", "Want to know more about our team, services and process? Get in touch and we'll send you our company profile.", "Request Company Profile")}

<section class="section soft"><div class="container">
{head2("Blog", "Latest industry news & insights", "Ideas, guides and trends from the Devonicx team.")}
<div class="grid g3">{"".join(post_card(p) for p in posts)}</div>
<div style="text-align:center;margin-top:40px"><a class="btn btn-navy" href="/blog">View More Blogs {i("arrow")}</a></div>
</div></section>

<section class="section"><div class="container">
{head2("Clients", "Our valued clients", "Businesses that trust Devonicx with their digital growth.")}
<div class="logos">{logos}</div>
</div></section>
{cta()}
"""
    return page("", "Devonicx | Software Development Company – Web, Mobile & Custom Software",
                "Devonicx builds websites, mobile apps, custom software, UI/UX, AI solutions and digital marketing that help businesses grow. Get a free consultation.", body, "home")

# ---------- BLOG ----------
def blog_posts():
    return [("Dec 10, 2026", "Web Development", "How to choose the right tech stack for your next web project", "A practical guide to weighing performance, cost, hiring and long-term maintenance when picking frameworks.", "code", "#25426C,#1ED992"),
            ("Nov 18, 2026", "AI", "5 practical ways small businesses can use AI today", "From customer support assistants to document automation, here are AI use cases that pay off quickly.", "brain", "#14243c,#25426C"),
            ("Oct 27, 2026", "Mobile Apps", "Native vs cross-platform apps: what's best for your business?", "We compare cost, speed, performance and user experience to help you make the right call.", "mobile", "#1ED992,#14b97a"),
            ("Oct 02, 2026", "SEO", "Technical SEO checklist for a faster, higher-ranking website", "Core Web Vitals, indexing, structured data and more: the fixes that move the needle.", "search", "#25426C,#5be8b5"),
            ("Sep 12, 2026", "Branding", "Why a consistent brand identity builds customer trust", "How colours, typography and tone work together to make your business memorable.", "palette", "#14243c,#1ED992"),
            ("Aug 21, 2026", "QA", "Manual vs automated testing: finding the right balance", "When to rely on human testers, when to automate, and how to combine both.", "bug", "#1b3152,#25426C")]

def post_card(p):
    d, tag, t, ex, ic, g = p
    a, b = g.split(",")
    return f'<article class="post reveal"><div class="thumb" style="background:linear-gradient(135deg,{a},{b})">{i(ic)}</div><div class="body"><div class="meta"><span class="tag">{tag}</span><span>{d}</span></div><h3>{t}</h3><p>{ex}</p><a class="link-arrow" href="/contact-us">Continue reading {i("arrow")}</a></div></article>'

def blog():
    body = banner("Blog & Insights", "Ideas, guides and industry trends from the Devonicx team.", "Blog", actions=False) + \
        f'<section class="section soft"><div class="container"><div class="grid g3">{"".join(post_card(p) for p in blog_posts())}</div></div></section>' + cta()
    return page("blog", "Blog & Insights | Devonicx", "Guides and insights on web development, mobile apps, AI, SEO, branding and QA from the Devonicx team.", body, "blog")

# ---------- SERVICES ----------
def services_index():
    tiles = [(s["icon"], s["name"], s["short"], "/" + s["slug"]) for s in SERVICES]
    body = banner("Our Services", "End-to-end digital services, from strategy and design to development, testing and growth.", "Services") + \
        f'<section class="section soft"><div class="container">{head2("What We Do", "Everything you need to build and grow online")}{cards(tiles, "g3", link=True)}</div></section>' + \
        f'<section class="section"><div class="container">{head2("Our Process", "How we deliver")}{steps(PROCESS)}</div></section>' + cta()
    return page("services", "Services | Devonicx", "Web development, custom software, mobile apps, UI/UX, branding, digital marketing, AI, SEO and QA services by Devonicx.", body, "services")

def service_page(s):
    tech = "".join(f'<div class="tech-group reveal"><h3>{g}</h3><div class="chips">{"".join(f"<span class=chip>{t}</span>" for t in ts)}</div></div>' for g, ts in s["tech"])
    others = [x for x in SERVICES if x["slug"] != s["slug"]][:3]
    rel = cards([(x["icon"], x["name"], x["short"], "/" + x["slug"]) for x in others], "g3", link=True)
    body = f"""{banner(s["hero"], s["intro"].split(". ")[0] + ".", f'<a href="/services">Services</a> / {s["name"]}')}
<section class="section"><div class="container split">
<div class="reveal"><span class="eyebrow">{s["name"]}</span><h2>{s["short"]}</h2><p>{s["intro"]}</p>
<ul class="checks"><li>{i("check")}Dedicated project manager and weekly progress demos</li><li>{i("check")}Transparent pricing with clear milestones</li><li>{i("check")}Support and maintenance after launch</li></ul>
<div style="margin-top:30px"><a class="btn btn-primary" href="/contact-us">Talk to an Expert {i("arrow")}</a></div></div>
<div class="reveal"><div class="media-card">{team_svg()}<div class="float-badge"><span class="ic">{i(s["icon"])}</span><div><strong>{s["name"].split(" ")[0]}</strong><span>Experts at Devonicx</span></div></div></div></div>
</div></section>
<section class="section soft"><div class="container">{head2("What We Offer", f"Our {s['name'].lower()} services")}{cards(s["offer"], "g3")}</div></section>
<section class="section navy"><div class="container">{head2("Why Choose Us", "What makes Devonicx different")}{cards(s["why"], "g3", dark=True)}</div></section>
<section class="section"><div class="container">{head2("Process", "How we deliver your project")}{steps(PROCESS)}</div></section>
<section class="section soft"><div class="container">{head2("Technology", "Tools & technologies we use")}<div class="tech-groups">{tech}</div></div></section>
{cta("Talk to our experts today", f"Get a free consultation for your {s['name'].lower()} project.", "Book a Consultation")}
<section class="section soft"><div class="container">{head2("FAQ", "Frequently asked questions")}{faq(s["faq"])}</div></section>
<section class="section"><div class="container">{head2("Explore More", "Related services")}{rel}</div></section>
"""
    return page(s["slug"], f'{s["name"]} Services | Devonicx', f'{s["short"]} {s["name"]} services by Devonicx.', body, "services")

# ---------- COMPANY ----------
def about():
    values = [("star", "Quality", "We hold every line of code and every pixel to a high standard."),
              ("heart", "Passion", "We love what we do, and it shows in the products we build."),
              ("bulb", "Innovation", "We explore new technologies to find better solutions."),
              ("handshake", "Customer Commitment", "Your success is our success. We stay accountable to your goals."),
              ("target", "Result Driven", "We focus on outcomes that move your business forward."),
              ("shield", "Integrity", "Honest advice, transparent pricing and no surprises.")]
    tl = [("Year 1", "Devonicx is founded", "A small team of developers and designers sets out to build software that genuinely helps businesses."),
          ("Year 2", "Growing the team", "We expand into mobile apps, UI/UX and quality assurance."),
          ("Year 3", "Going global", "We begin serving clients across multiple countries."),
          ("Today", "Full-service partner", "Web, mobile, custom software, AI and digital growth under one roof.")]  # PLACEHOLDER: real milestones and years
    tlh = "".join(f'<div class="tl-item reveal"><div class="tl-card"><div class="yr">{y}</div><h3>{t}</h3><p>{d}</p></div></div>' for y, t, d in tl)
    team = [("Founder & CEO", "FC"), ("Head of Engineering", "HE"), ("Design Lead", "DL"), ("Project Manager", "PM")]  # PLACEHOLDER: names and photos
    th = "".join(f'<div class="member reveal"><div class="avatar">{ini}</div><strong>Team Member Name</strong><span>{r}</span></div>' for r, ini in team)
    body = f"""{banner("About Devonicx", "A team of designers, engineers and strategists dedicated to building software that makes a real difference.", "About Us")}
<section class="section"><div class="container split">
<div class="reveal"><span class="eyebrow">Our Story</span><h2>A peek behind the curtain</h2>
<p>Devonicx started with a simple belief: great software should be accessible to every business, not just the largest ones. We combine thoughtful design, solid engineering and honest communication to deliver products our clients are proud of.</p>
<p>Today our team partners with startups, SMEs and enterprises to design, build and grow digital products, from websites and mobile apps to custom platforms and AI-powered tools.</p></div>
<div class="reveal"><div class="media-card">{team_svg()}</div></div>
</div></section>
<section class="section soft"><div class="container">{head2("Purpose", "We simplify the complex")}
{cards([("rocket","Our Mission","To help businesses grow by delivering reliable, high-quality digital solutions with transparency and care."),("eye","Our Vision","To be a trusted global technology partner known for craftsmanship, innovation and long-term relationships."),("flag","Our Goals","To deliver measurable value on every project, keep learning and build a team that loves its work.")])}
</div></section>
<section class="section"><div class="container">{head2("Values", "Our core values", "The principles that guide how we work with clients and with each other.")}{cards(values)}</div></section>
<section class="section" style="padding-top:0"><div class="container">{stats([(98,"%","Client Retention"),(50,"+","Successful Projects"),(5,"+","Years of Experience"),(15,"+","Team Members")], "s4")}</div></section>
<section class="section soft"><div class="container">{head2("Journey", "How it all began")}<div class="timeline">{tlh}</div></div></section>
<section class="section"><div class="container">{head2("Leadership", "Meet the team", "The people behind Devonicx.")}<div class="grid g4">{th}</div></div></section>
{cta("Unlock the full story of Devonicx", "Get our company profile or book a call with our team.", "Get in Touch")}
"""
    return page("about-us", "About Us | Devonicx", "Learn about Devonicx: our story, mission, values and the team building web, mobile and custom software solutions.", body, "company")

def how_we_work():
    principles = [("briefcase", "Successful Project Handling", "Dedicated project managers keep scope, timelines and budgets on track."),
                  ("chat", "Clear Communication", "Regular updates, shared boards and a single point of contact."),
                  ("target", "Strategic Planning", "Every project starts with goals, research and a clear roadmap."),
                  ("zap", "Agile Execution", "Short sprints with working software you can review every week."),
                  ("shield", "Quality Assurance", "Testing built into every stage, not left until the end.")]
    nine = [("Protect Your Idea", "We sign an NDA before you share details, so your idea stays yours."),
            ("Requirements Gathering", "Workshops to understand your goals, users and must-have features."),
            ("Research & Analysis", "Market, competitor and technical research to shape the right solution."),
            ("Planning & Estimation", "A detailed scope, timeline and transparent cost estimate."),
            ("UI/UX Design", "Wireframes and visual designs you review and approve."),
            ("Development", "Clean, scalable code delivered in agile sprints."),
            ("Testing & QA", "Manual and automated testing across devices and browsers."),
            ("Deployment", "A smooth launch with monitoring, backups and handover."),
            ("Support & Maintenance", "Ongoing updates, improvements and help when you need it.")]
    fq = [("How do you ensure quality?", "Through code reviews, automated tests and dedicated QA at every stage of development."),
          ("Which tools do you use to manage projects?", "We typically use Jira, Trello or ClickUp for tasks, Slack or WhatsApp for chat, and Google Meet or Zoom for calls, adapting to your preferences."),
          ("How can I track progress?", "You'll have access to the project board, weekly demos and regular written updates."),
          ("Do you provide support after launch?", "Yes. We offer flexible maintenance and support plans."),
          ("How do you protect my data and IP?", "We sign NDAs, follow secure development practices and transfer full ownership of the code to you.")]
    body = f"""{banner("How We Work", "Great results come from focus, planning and close collaboration. Here's how we turn your ideas into working products.", '<a href="/about-us">Company</a> / How We Work')}
<section class="section"><div class="container split">
<div class="reveal"><span class="eyebrow">Our Approach</span><h2>Strategic, detail-focused and transparent</h2><p>We blend proven engineering practices with an agile mindset. You'll always know what we're working on, why it matters and what comes next.</p><p>Our cross-functional teams of designers, developers and QA engineers collaborate closely with you to deliver software that is reliable, scalable and aligned with your business goals.</p></div>
<div class="reveal"><div class="media-card">{team_svg()}</div></div></div></section>
<section class="section soft"><div class="container">{head2("Principles", "What guides every project")}{cards(principles, "g3")}</div></section>
<section class="section"><div class="container">{head2("Process", "How we bring ideas to life", "A nine-stage process designed for clarity, quality and speed.")}{steps(nine)}</div></section>
{cta("Let's plan the next step together", "Schedule a free meeting with our team to discuss your project.", "Schedule a Meeting")}
<section class="section soft"><div class="container">{head2("FAQ", "We know you've got questions")}{faq(fq)}</div></section>"""
    return page("how-we-work", "How We Work | Devonicx", "Our transparent, agile process from idea to launch: principles, stages and FAQs.", body, "company")

def partner():
    types = [("handshake", "Agency White-Label Partners", "Extend your agency's capacity with our design and development team, delivered under your brand."),
             ("plug", "Technology Partners", "Integrate your platform or product into the solutions we build for our clients."),
             ("users", "Referral Partners", "Introduce clients to Devonicx and earn rewards for successful projects."),
             ("globe", "Reseller Partners", "Offer Devonicx services in your region with our full technical backing.")]
    benefits = [("zap", "Scale on demand", "Add skilled developers and designers without hiring overhead."),
                ("lock", "Confidential & white-label", "NDAs and white-label delivery protect your client relationships."),
                ("chart", "New revenue streams", "Expand your offering with services you don't have in-house."),
                ("chat", "Dedicated partner manager", "One point of contact who understands your business."),
                ("shield", "Quality you can stand behind", "Proven processes, testing and code reviews on every project."),
                ("clock", "Time-zone friendly", "Flexible hours that overlap with your working day.")]
    body = f"""{banner("Partner With Us", "Grow together. Join forces with Devonicx to deliver more value to your clients.", '<a href="/about-us">Company</a> / Partner With Us')}
<section class="section soft"><div class="container">{head2("Partnership Programs", "Ways to partner with Devonicx")}{cards(types, "g4")}</div></section>
<section class="section"><div class="container">{head2("Benefits", "Why partners choose us")}{cards(benefits, "g3")}</div></section>
<section class="section soft"><div class="container">{head2("Getting Started", "Become a partner in four steps")}<div class="steps">{"".join(f'<div class="step reveal"><div class="num">{n:02d}</div><h3>{t}</h3><p>{d}</p></div>' for n,(t,d) in enumerate([("Reach out","Tell us about your business and goals."),("Discovery call","We explore how a partnership could work."),("Agreement","We agree on terms, NDAs and processes."),("Start delivering","Kick off your first project together.")],1))}</div></div></section>
{cta("Ready to grow together?", "Let's talk about a partnership that works for both of us.", "Become a Partner")}"""
    return page("partner-with-us", "Partner With Us | Devonicx", "White-label, technology, referral and reseller partnerships with Devonicx.", body, "company")

def engagement():
    tick = i("tick")
    def model(tag, name, desc, feats, best, featured=False):
        f = "".join(f"<li>{tick}{x}</li>" for x in feats)
        return f'<div class="model{" featured" if featured else ""} reveal"><span class="tagline">{tag}</span><h3>{name}</h3><p>{desc}</p><ul>{f}</ul><p class="best"><strong>Best for:</strong> {best}</p><a class="btn {"btn-primary" if featured else "btn-navy"}" style="margin-top:20px;justify-content:center" href="/contact-us">Get Started</a></div>'
    models = [model("Predictable", "Fixed Price", "A defined scope, timeline and budget agreed upfront.", ["Clear deliverables and milestones", "No budget surprises", "Ideal for well-defined projects", "Milestone-based payments"], "MVPs, websites and projects with clear requirements."),
              model("Most Popular", "Dedicated Team", "A full-time team working exclusively on your product.", ["Developers, designers and QA as needed", "Full control over priorities", "Scale the team up or down", "Monthly billing"], "Long-term products and ongoing development.", True),
              model("Flexible", "Time & Material", "Pay only for the hours spent, with full flexibility.", ["Change scope as you learn", "Transparent timesheets", "Start quickly", "Weekly or monthly billing"], "Evolving projects and continuous improvements."),
              model("Advisory", "Consulting", "Expert guidance on technology, architecture and strategy.", ["Technical audits and roadmaps", "Architecture reviews", "AI and digital strategy", "Hourly or retainer"], "Teams that need direction before they build.")]
    fq = [("Which model is right for me?", "If your scope is clear, Fixed Price works well. For long-term products, a Dedicated Team gives you the most control. We'll recommend the best fit after a quick call."),
          ("Can I switch models later?", "Yes. Many clients start with a fixed-price MVP and move to a dedicated team as the product grows."),
          ("How do payments work?", "Fixed-price projects are billed by milestone. Dedicated teams and time-and-material are billed weekly or monthly.")]
    body = f"""{banner("Engagement Models", "Flexible ways to work with Devonicx, so you get the right balance of control, speed and budget.", '<a href="/about-us">Company</a> / Engagement Models')}
<section class="section soft"><div class="container">{head2("Choose Your Model", "Work with us your way")}<div class="grid g4">{"".join(models)}</div></div></section>
<section class="section"><div class="container">{head2("FAQ", "Questions about engagement")}{faq(fq)}</div></section>
{cta("Not sure which model fits?", "Book a free call and we'll help you choose.", "Book a Free Call")}"""
    return page("engagement-model", "Engagement Models | Devonicx", "Fixed price, dedicated team, time & material and consulting engagement models at Devonicx.", body, "company")

def life():
    perks = [("book", "Learning & Growth", "Courses, certifications and mentorship to sharpen your skills."),
             ("coffee", "Friendly Culture", "A supportive, collaborative team where ideas are welcome."),
             ("clock", "Work-Life Balance", "Flexible hours and respect for your time off."),
             ("trophy", "Recognition", "Great work gets noticed and rewarded."),
             ("users", "Team Events", "Celebrations, outings and team activities throughout the year."),
             ("rocket", "Meaningful Work", "Build real products for clients around the world.")]
    gal = [("tall", "Team celebrations", "users", "#25426C,#14243c"), ("", "Hackathons", "code", "#1ED992,#14b97a"), ("", "Learning sessions", "book", "#25426C,#1ED992"),
           ("wide", "Annual team trip", "camera", "#14243c,#25426C"), ("", "Coffee & ideas", "coffee", "#1ED992,#25426C"), ("", "Awards night", "trophy", "#1b3152,#1ED992")]  # PLACEHOLDER: replace with real team photos
    gh = "".join(f'<div class="g {c} reveal" style="background:linear-gradient(135deg,{g.split(",")[0]},{g.split(",")[1]})"><div>{i(ic)}{t}</div></div>' for c, t, ic, g in gal)
    body = f"""{banner("Life at Devonicx", "We're a team that loves building great software and growing together.", '<a href="/about-us">Company</a> / Life at Devonicx', actions=False)}
<section class="section"><div class="container">{head2("Culture", "Why our team loves working here")}{cards(perks)}</div></section>
<section class="section soft"><div class="container">{head2("Moments", "Moments that matter")}<div class="gallery">{gh}</div></div></section>
{cta("Want to work with us?", f"We're always happy to hear from talented people. Send your CV to {EMAIL}.", "Get in Touch")}"""
    return page("life-at-devonicx", "Life at Devonicx", "Culture, perks and moments from the Devonicx team.", body, "company")

def contact():
    opts = "".join(f"<option>{s['name']}</option>" for s in SERVICES)
    body = f"""{banner("Contact Us", "Tell us about your goals. We usually reply within a few hours on working days.", "Contact", actions=False)}
<section class="section soft"><div class="container contact-grid">
<div class="contact-cards">
<div class="contact-card reveal"><div class="icon-box">{i("phone")}</div><div><span>Call or WhatsApp</span><a href="tel:{PHONE_LINK}">{PHONE}</a></div></div>
<div class="contact-card reveal"><div class="icon-box">{i("mail")}</div><div><span>Email us</span><a href="mailto:{EMAIL}">{EMAIL}</a></div></div>
<div class="contact-card reveal"><div class="icon-box">{i("pin")}</div><div><span>Office</span><strong>{ADDRESS}</strong></div></div>
<div class="contact-card reveal"><div class="icon-box">{i("clock")}</div><div><span>Working hours</span><strong>Mon – Sat, 10 AM – 7 PM (PKT)</strong></div></div>
<div class="contact-card reveal"><div class="icon-box">{i("calendar")}</div><div><span>Free consultation</span><strong>Get a free 30-minute call and a custom quote</strong></div></div>
</div>
<form class="form reveal" id="contact-form"><h3>Let's start your project</h3><p>Fill in the form and our team will get back to you shortly.</p>
<div class="row"><div><label for="name">Full name</label><input id="name" name="name" required placeholder="Your name"></div><div><label for="email">Email</label><input id="email" name="email" type="email" required placeholder="you@company.com"></div></div>
<div class="row"><div><label for="phone">Phone</label><input id="phone" name="phone" placeholder="+92 ..."></div><div><label for="service">Service</label><select id="service" name="service">{opts}<option>Other</option></select></div></div>
<label for="budget">Estimated budget</label><select id="budget" name="budget"><option>Not sure yet</option><option>Under $1,000</option><option>$1,000 – $5,000</option><option>$5,000 – $15,000</option><option>$15,000+</option></select>
<label for="message">Project details</label><textarea id="message" name="message" required placeholder="Tell us about your project, goals and timeline"></textarea>
<button class="btn btn-primary" type="submit">Send Message {i("arrow")}</button><p class="form-note">We respect your privacy. Your details are only used to reply to you.</p></form>
</div></section>
<section class="section" style="padding-top:0;background:var(--soft)"><div class="container"><div class="map reveal"><div>{i("pin")}<h3>Find us</h3><p>Office address and map coming soon.</p></div></div></div></section>"""
    return page("contact-us", "Contact Us | Devonicx", f"Contact Devonicx for a free consultation. Call {PHONE} or email {EMAIL}.", body, "contact")

def privacy():
    body = banner("Privacy Policy", "How Devonicx collects, uses and protects your information.", "Privacy Policy", actions=False) + f"""
<section class="section"><div class="container prose">
<p><em>Last updated: December 2026</em></p>
<h2>Information we collect</h2><p>When you contact us through this website, by email, phone or WhatsApp, we collect the details you provide, such as your name, email address, phone number and project information.</p>
<h2>How we use your information</h2><ul><li>To respond to your enquiries and provide quotes.</li><li>To deliver and support the services you request.</li><li>To improve our website and services.</li></ul>
<h2>Cookies & analytics</h2><p>We may use basic analytics to understand how visitors use our website. This data is aggregated and does not identify you personally.</p>
<h2>Sharing</h2><p>We do not sell your personal information. We only share it with trusted service providers where needed to operate our business, or where required by law.</p>
<h2>Data security</h2><p>We take reasonable technical and organisational measures to protect your information.</p>
<h2>Your rights</h2><p>You can ask us to access, correct or delete your personal information at any time by emailing <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>Contact</h2><p>Questions about this policy? Email <a href="mailto:{EMAIL}">{EMAIL}</a> or call <a href="tel:{PHONE_LINK}">{PHONE}</a>.</p>
</div></section>"""
    return page("privacy-policy", "Privacy Policy | Devonicx", "Privacy policy for the Devonicx website.", body)

def notfound():
    body = f'<section class="page-hero" style="padding:140px 0"><div class="container"><h1>404 – Page not found</h1><p>The page you are looking for doesn\'t exist or has moved.</p><div class="actions"><a class="btn btn-primary" href="/">Back to Home {i("arrow")}</a></div></div></section>'
    return page("404", "Page Not Found | Devonicx", "Page not found.", body)

def write(name, content):
    p = os.path.join(OUT, name)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(content)

pages = {"index.html": home(), "services.html": services_index(), "about-us.html": about(), "how-we-work.html": how_we_work(),
         "partner-with-us.html": partner(), "engagement-model.html": engagement(), "life-at-devonicx.html": life(),
         "contact-us.html": contact(), "blog.html": blog(), "privacy-policy.html": privacy(), "404.html": notfound()}
for s in SERVICES:
    pages[s["slug"] + ".html"] = service_page(s)
for k, v in pages.items():
    write(k, v)

urls = [""] + [k[:-5] for k in pages if k not in ("index.html", "404.html")]
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
      "".join(f"  <url><loc>{SITE}/{u}</loc></url>\n" for u in urls) + "</urlset>\n")
write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
write("vercel.json", '{\n  "cleanUrls": true,\n  "trailingSlash": false\n}\n')
print("built", len(pages), "pages")
