#!/usr/bin/env python3
"""AI-search (AEO/GEO) layer. Idempotent. Run from the site folder AFTER the page generators:
    python3 blog-src/ai_seo.py
Adds: one linked Organization entity (sameAs, founder, knowsAbout), WebSite node, Service schema on
service pages, FAQPage on rfp-match, answer-first 'In short' passages (semantic triples), and extra
query-fanout questions on the RFP page. Marker: data-aiseo."""
import re, json, html

SITE = "https://mic3solutionsgroup.com"
ORG_ID = SITE + "/#org"
SAME_AS = ["https://www.linkedin.com/company/mic3-solution-group",
           "https://www.facebook.com/profile.php?id=61597936919192"]
KNOWS = ["RFP response", "RFP compliance matrix", "bid or no-bid decisions", "proposal automation",
         "workflow automation", "standard operating procedures", "team training", "client onboarding automation",
         "lead response automation", "government contracting"]

def ld(obj):
    return '<script type="application/ld+json" data-aiseo>' + json.dumps(obj) + '</script>'

def org_node(desc):
    return {"@context": "https://schema.org", "@type": "ProfessionalService", "@id": ORG_ID,
            "name": "Mic3 Solution Group", "url": SITE + "/", "logo": SITE + "/assets/logo-black.png",
            "image": SITE + "/assets/logo-black.png", "description": desc,
            "email": "info@mic3solutionsgroup.com", "telephone": "+254797176466",
            "address": {"@type": "PostalAddress", "addressLocality": "Eldoret", "addressCountry": "KE"},
            "areaServed": ["Kenya", "United States"], "sameAs": SAME_AS, "knowsAbout": KNOWS,
            "founder": {"@type": "Person", "name": "Hillary Lihanda", "jobTitle": "Founder and CEO"}}

SERVICE_PAGES = {
 "workflow-audit": "Workflow audit and team training",
 "client-intake": "Client intake to project board automation",
 "lead-response": "Lead response system",
 "rfp-automation": "RFP and proposal automation",
 "rfp-match": "RFP Match Brief",
 "monthly-support": "Monthly support for automated workflows",
}
AUDIENCE = {"rfp-automation": "Small contractors, consultancies and firms that bid on RFPs and RFQs without a proposal team",
            "rfp-match": "Firms that can bid on US federal opportunities"}

def meta(s, name):
    m = re.search(r'<meta name="%s" content="([^"]*)"' % name, s)
    return html.unescape(m.group(1)) if m else ""

def inject_head(s, block):
    return s.replace("</head>", block + "</head>", 1)

def strip_old(s):
    return re.sub(r'<script type="application/ld\+json" data-aiseo>.*?</script>', "", s, flags=re.S)

# Answer-first passages: each states who/what/for whom in plain subject-verb-object form.
INSHORT = {
 "rfp-automation": ("In short",
   "Mic3 Solution Group builds a custom AI system around your RFP process. The system pulls every requirement into a compliance matrix, "
   "drafts answers from your own answer library and scores each opportunity with a bid or no-bid checklist. Mic3 trains your team to run it. "
   "It is built for small contractors and consultancies that bid on RFPs and RFQs without a proposal team."),
 "index": ("In short",
   "Mic3 Solution Group is a workflow automation and training firm. It finds the repetitive work in a service business, builds a system that removes it "
   "and trains the team to run it. Its specialty is RFP and proposal automation for firms that bid on government contracts."),
}

# Query fanout: the sub-questions an AI engine splits "RFP response help for a small firm" into.
FANOUT = [
 ("How is an RFP response system different from RFP software?",
  "RFP software gives you a tool and leaves you to set it up. Mic3 builds the process around your own bids, loads your past answers into it, and trains your team to run it."),
 ("What do you need from us to get started?",
  "Past proposals, a capability statement, past performance examples and your certifications, plus one recent RFP. The workflow audit shows what else is useful."),
 ("What is a bid or no-bid decision?",
  "It is the call on whether an opportunity is worth a response. A short scorecard rates fit, requirements you can meet, competition and effort, so you spend time only on bids you can win."),
 ("Can a small business respond to government RFPs without a proposal manager?",
  "Yes, if the process is written down. A compliance matrix, an answer library and a bid or no-bid checklist let a small team respond consistently without one person writing everything."),
 ("How long does setup take?",
  "It depends on how many bids and source documents you have. We agree the plan and timeline at the workflow audit, then test the system on one real bid."),
 ("Who keeps the system running afterwards?",
  "Your team does. We hand over written procedures and train your people, and monthly support is available if you want us to keep watching and improving it."),
]

def add_fanout(s):
    if "data-aiseo-fanout" in s:
        return s
    # extend FAQPage JSON
    def fix(m):
        d = json.loads(m.group(1))
        if d.get("@type") == "FAQPage":
            d["mainEntity"] += [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FANOUT]
        return '<script type="application/ld+json">' + json.dumps(d) + '</script>'
    s = re.sub(r'<script type="application/ld\+json">(.*?)</script>', fix, s, flags=re.S)
    extra = "".join("<details><summary>%s</summary><p>%s</p></details>" % (html.escape(q), html.escape(a)) for q, a in FANOUT)
    i = s.rfind("</details></div>")
    if i < 0:
        return s
    return s[:i + len("</details>")] + '<span data-aiseo-fanout hidden></span>' + extra + s[i + len("</details>"):]

def add_inshort(s, key):
    if "data-aiseo-short" in s or key not in INSHORT:
        return s
    eb, txt = INSHORT[key]
    block = '<section data-aiseo-short><p class="eyebrow">%s</p><p class="lead">%s</p></section>' % (eb, html.escape(txt))
    if key == "index":
        i = s.find('<section class="pain"')
        return s[:i] + block + s[i:] if i > 0 else s
    i = s.find('<div class="stats">')
    return s[:i] + block + s[i:] if i > 0 else s

def faq_from_details(s):
    items = re.findall(r'<details><summary>(.*?)</summary><p>(.*?)</p></details>', s, re.S)
    return [{"@type": "Question", "name": html.unescape(q), "acceptedAnswer": {"@type": "Answer", "text": html.unescape(a)}} for q, a in items]

def run():
    # Home
    s = strip_old(open("index.html").read())
    desc = meta(s, "description")
    s = re.sub(r'<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "ProfessionalService".*?</script>', "", s, flags=re.S)
    s = inject_head(s, ld(org_node(desc)) + ld({"@context": "https://schema.org", "@type": "WebSite", "name": "Mic3 Solution Group", "url": SITE + "/", "publisher": {"@id": ORG_ID}}))
    s = add_inshort(s, "index")
    open("index.html", "w").write(s)
    # Service pages
    for slug, name in SERVICE_PAGES.items():
        f = slug + ".html"
        s = strip_old(open(f).read())
        node = {"@context": "https://schema.org", "@type": "Service", "name": name, "serviceType": name,
                "description": meta(s, "description"), "url": "%s/%s" % (SITE, slug),
                "provider": {"@id": ORG_ID}, "areaServed": ["Kenya", "United States"]}
        if slug in AUDIENCE:
            node["audience"] = {"@type": "Audience", "audienceType": AUDIENCE[slug]}
        block = ld(node)
        if slug == "rfp-match" and '"FAQPage"' not in s:
            q = faq_from_details(s)
            if q:
                block += ld({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": q})
        s = inject_head(s, block)
        if slug == "rfp-automation":
            s = add_inshort(s, slug)
            s = add_fanout(s)
        open(f, "w").write(s)
    print("ai_seo ok")

if __name__ == "__main__":
    run()
