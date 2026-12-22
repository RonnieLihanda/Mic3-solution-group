"""Builds blog pages for posts whose date has arrived (Nairobi time), plus blog.html and sitemap.xml.
Run daily by GitHub Actions. Safe to run any time."""
import os, sys, json, html
from datetime import datetime, timezone, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from posts import POSTS
from posts_extra import EXTRA
from posts_extra2 import EXTRA2
POSTS = POSTS + EXTRA + EXTRA2

SITE = "https://mic3solutionsgroup.com"
today = (datetime.now(timezone.utc) + timedelta(hours=3)).strftime("%Y-%m-%d")

HEADER = ('<header><a href="/"><img src="/assets/logo-black.png" alt="Mic3 Solution Group"></a><nav>'
 '<a href="/">Home</a><div class="dd"><a href="/services">Services</a><div class="dd-menu"><a href="/workflow-audit">Workflow Audit and Team Training</a><a href="/client-intake">Client Intake to Project Board</a><a href="/lead-response">Lead Response System</a><a href="/rfp-automation">RFP and Proposal Automation</a><a href="/rfp-match">RFP Match Brief</a><a href="/monthly-support">Monthly Support</a></div></div><a href="/case-study">Case study</a>'
 '<a href="/blog">Blog</a><a href="/about">About</a><a href="/contact">Contact</a>'
 '<a class="btn" href="/book-an-audit">Book an audit</a></nav></header>')
FOOTER = ('<footer><p style="margin:0 0 8px">Contact: <a href="mailto:info@mic3solutionsgroup.com" style="color:#bd9479">info@mic3solutionsgroup.com</a>'
 ' &middot; <a href="tel:+254797176466" style="color:#bd9479">+254 797 176 466</a></p>&copy; 2026 Mic3 Solution Group. Registered in Kenya.</footer><script src="/script.js"></script>')

def head(title, desc, url, extra=""):
    t, d = html.escape(title), html.escape(desc, quote=True)
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{t}</title><meta name="description" content="{d}"><link rel="canonical" href="{url}">'
            f'<meta property="og:title" content="{t}"><meta property="og:description" content="{d}"><meta property="og:url" content="{url}">'
            f'<link rel="icon" href="/favicon.ico" sizes="any"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png"><link rel="stylesheet" href="/style.css">{extra}</head><body>')

live = [p for p in POSTS if p["date"] <= today]
live.sort(key=lambda p: p["date"], reverse=True)
os.makedirs(os.path.join(ROOT, "blog"), exist_ok=True)

def nice(d):
    return datetime.strptime(d, "%Y-%m-%d").strftime("%-d %B %Y")

def rfp_link(p):
    k = (p["slug"] + " " + p["title"]).lower()
    if any(w in k for w in ("bid", "rfp", "proposal", "compliance", "tender")):
        return '<p>Related: <a href="/rfp-automation">the RFP Response System</a>, a compliance matrix, answer library and bid or no-bid checklist for small teams.</p>'
    return ""

for p in live:
    url = f'{SITE}/blog/{p["slug"]}'
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": p["title"], "description": p["desc"],
          "datePublished": p["date"], "author": {"@type": "Person", "name": "Hillary Lihanda"},
          "publisher": {"@type": "Organization", "name": "Mic3 Solution Group", "url": SITE}, "mainEntityOfPage": url}
    extra = '<script type="application/ld+json">' + json.dumps(ld) + '</script>'
    body = "".join(f"<p>{html.escape(x)}</p>" for x in p["body"])
    page = (head(p["title"] + " | Mic3 Solution Group", p["desc"], url, extra) + HEADER +
        f'<article class="post"><h1>{html.escape(p["title"])}</h1>'
        f'<p class="byline">By Hillary Lihanda, Mic3 Solution Group &nbsp;|&nbsp; {nice(p["date"])}</p>'
        f'{body}{rfp_link(p)}<p class="postclose">{html.escape(p["close"])} <a href="/book-an-audit">Book an audit</a></p>'
        f'<p><a href="/blog">&larr; All posts</a></p></article>' + FOOTER + '</body></html>')
    open(os.path.join(ROOT, "blog", p["slug"] + ".html"), "w").write(page)

cards = "".join(f'<a class="card" href="/blog/{p["slug"]}" style="text-decoration:none;color:inherit"><div class="num">{nice(p["date"]).upper()}</div>'
                f'<h3>{html.escape(p["title"])}</h3><p>{html.escape(p["desc"])}</p></a>' for p in live)
idx = (head("Blog: workflow automation for growing companies | Mic3 Solution Group",
            "Practical advice for founders and operations leads on workflow automation, AI with human review, lead response and keeping automations running.",
            SITE + "/blog") + HEADER +
    '<section class="page"><p class="eyebrow" style="color:var(--copper-d)">Blog</p><h1>Practical automation, without the hype.</h1>'
    '<p class="lead">Problems growing companies run into with manual work, and how to fix them.</p>'
    f'<div class="grid">{cards}</div></section>' + FOOTER + '</body></html>')
open(os.path.join(ROOT, "blog.html"), "w").write(idx)

pages = ["index.html", "services.html", "workflow-audit.html", "client-intake.html", "lead-response.html", "monthly-support.html", "rfp-automation.html", "rfp-match.html", "rfp-demo.html", "case-study.html", "about.html", "contact.html", "book-an-audit.html", "blog.html"] + [f'blog/{p["slug"]}.html' for p in live]
sm = '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + \
     "".join(f"<url><loc>{SITE}/{'' if u == 'index.html' else u.removesuffix('.html')}</loc></url>" for u in pages if os.path.exists(os.path.join(ROOT, u))) + "</urlset>"
open(os.path.join(ROOT, "sitemap.xml"), "w").write(sm)
open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
open(os.path.join(ROOT, "_redirects"), "w").write("/blog-src/* /blog 302\n")
print(f"Today {today}: {len(live)} of {len(POSTS)} posts live")
