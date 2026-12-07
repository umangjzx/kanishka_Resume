"""Builds index.html (the deployable, SEO-ready page) from project/Main.dc.html.

Run:  python build_index.py
The design source stays in project/Main.dc.html; index.html is generated.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).parent
SITE = "https://kanishka-portfolio-lyart-eight.vercel.app/"
TITLE = "Kanishka | Brand & Content Strategist, Coimbatore"
DESC = ("Kanishka, Associate Brand Manager (Content) in Coimbatore. Case studies in D2C brand growth, "
        "creator marketing and Meta ads: 3.2x revenue, 5.4 ROAS.")
LINKEDIN = "https://www.linkedin.com/in/kanishka-k-r-a27789368/"

person = {
    "@context": "https://schema.org",
    "@type": "ProfilePage",
    "name": TITLE,
    "url": SITE,
    "description": DESC,
    "mainEntity": {
        "@type": "Person",
        "name": "Kanishka",
        "jobTitle": "Associate Brand Manager, Content",
        "url": SITE,
        "image": SITE + "og-image.png",
        "email": "mailto:kanishka24krk@gmail.com",
        "telephone": "+917540015860",
        "address": {"@type": "PostalAddress", "addressLocality": "Coimbatore", "addressCountry": "IN"},
        "worksFor": {"@type": "Organization", "name": "Majestic Outfits (Profitstory.ai)"},
        "alumniOf": {"@type": "CollegeOrUniversity", "name": "Bannari Amman Institute of Technology"},
        "knowsLanguage": ["English", "Tamil", "Hindi", "Japanese"],
        "knowsAbout": [
            "Brand strategy", "Content strategy", "Creative direction", "Campaign strategy",
            "Influencer and creator marketing", "Performance creatives", "Meta Ads",
            "Consumer insight and research", "D2C brands",
        ],
        "sameAs": [LINKEDIN],
    },
}

TITLE_H = TITLE.replace("&", "&amp;")
head = f"""<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{DESC}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="author" content="Kanishka">
<meta name="theme-color" content="#FAF6F0">
<link rel="canonical" href="{SITE}">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<meta property="og:type" content="profile">
<meta property="og:site_name" content="Kanishka">
<meta property="og:locale" content="en_IN">
<meta property="og:title" content="{TITLE_H}">
<meta property="og:description" content="{DESC}">
<meta property="og:url" content="{SITE}">
<meta property="og:image" content="{SITE}og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Kanishka. Audience first, sales as the outcome.">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{TITLE_H}">
<meta name="twitter:description" content="{DESC}">
<meta name="twitter:image" content="{SITE}og-image.png">
<script type="application/ld+json">{json.dumps(person, ensure_ascii=False)}</script>"""

s = (ROOT / "project" / "Main.dc.html").read_text(encoding="utf-8")
helmet_match = re.search(r"<helmet>\s*(.*?)\s*</helmet>", s, flags=re.S)
helmet_html = helmet_match.group(1) if helmet_match else ""
s = re.sub(r"<helmet>.*?</helmet>\s*", "", s, flags=re.S)
s = re.sub(r"<title>.*?</title>", f"<title>{TITLE_H}</title>", s, count=1)
s = s.replace('<script src="./support.js"></script>', head + ("\n" + helmet_html if helmet_html else ""))
s = re.sub(r"</?x-dc>\s*", "", s)
s = s.replace("{{accent}}", "#A65A38")
s = s.replace("https://raw.githubusercontent.com/umangjzx/kanishka_Resume/main/Kanishka_Resume.pdf", "Kanishka_Resume.pdf")
s = re.sub(r'<script type="text/x-dc"[^>]*>', "<script>class DCLogic{constructor(){this.props={}}}", s, count=1)
s = re.sub(r"(class Component extends DCLogic.*)</script>",
           lambda m: m.group(1) + "\n(function(){var run=function(){new Component().componentDidMount();};if(document.readyState==='loading'){document.addEventListener('DOMContentLoaded',run);}else{run();}})();</script>",
           s, count=1, flags=re.S)
(ROOT / "index.html").write_text(s, encoding="utf-8")
print("index.html written", len(s), "bytes")
