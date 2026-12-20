#!/usr/bin/env python3
"""Generates the four service pages and rewrites the Services overview.
Run from the site folder:  python3 blog-src/gen_services.py
Header and footer are copied from index.html so the nav stays in sync."""
import json, re, html

BASE = "https://mic3solutionsgroup.com"
idx = open("index.html").read()
HEADER = re.search(r"<header>.*?</header>", idx, re.S).group(0)
FOOTER = re.search(r"<footer>.*?</footer>", idx, re.S).group(0)
SCRIPT = '<script src="script.js"></script>'

SERVICES = [
 dict(slug="workflow-audit", name="Workflow Audit and Team Training", short="Find the tasks costing you the most hours, and know what to fix first.",
  time="1 to 2 weeks",
  eyebrow="Start here", h1="See exactly where your team's hours go.",
  sub="A one to two week review of how work really moves through your team, ending with a ranked list of what to fix first and a 60-minute session for your people.",
  title="Workflow Audit and Team Training | Mic3 Solution Group",
  desc="A one to two week workflow audit: a mapped view of how work moves, the tasks costing you the most hours ranked, a clear recommendation and a 60-minute team session.",
  pains=["Work depends on who remembers what, and things slip when people are busy.", "You know hours are being lost, but not where, or which fix would matter most.", "You have tried tools before, and the team went back to old habits."],
  gets=[("A mapped view of how work moves","From first enquiry to delivery, we draw how work really flows, including the unofficial steps nobody wrote down."),
        ("A ranked list of time sinks","The tasks costing you the most hours, ranked by hours lost and by how easy they are to fix."),
        ("A clear recommendation","What to automate first, what to leave alone, and what each option involves, in plain language."),
        ("A 60-minute team session","We walk your team through the findings so everyone understands the plan and agrees on it.")],
  steps=["Intro call","Map how work moves","Rank the time sinks","Audit report","Team session"],
  inc=["Short interviews with the people who do the work","Your current tools and handoffs reviewed as they are","Written audit report with a ranked action list","A 60-minute session with your team","The audit fee is credited against a build signed within 30 days of the report"],
  who_text="Small teams and founders who feel busy but cannot point to where the time goes, and who want a clear plan before spending on any build.",
  faq=[("What happens at the end of the audit?","You receive a written report and a ranked list of what to fix first. You decide whether to build with us, build it yourself, or do nothing. There is no obligation."),
       ("Is the audit credited if we build with you?","Yes. If you sign a build within 30 days of the audit report, the audit fee is credited against it."),
       ("Do you need access to our systems?","Not for the audit. We work from conversations, your documents and screen shares, using what you choose to show us."),
       ("Can you work with a remote or international team?","Yes. Everything is done over video calls and shared documents, so location and time zone are not a problem.")]),
 dict(slug="client-intake", name="Client Intake to Project Board", short="One intake form. A new client signs and everything is set up for you.",
  time="2 to 3 weeks",
  eyebrow="Automation build", h1="From signed client to a ready project, without the setup work.",
  sub="One intake form. When a client signs, the project board, tasks, folder and welcome message are created automatically, with alerts if anything fails.",
  title="Client Intake to Project Board Automation | Mic3 Solution Group",
  desc="One intake form that creates the project board, tasks, shared folder and welcome message when a client signs. Error alerts, documentation and training included.",
  pains=["Every new client means the same twenty minutes of copying details between tools.", "Onboarding quality changes depending on who is busy that day.", "Clients wait for a first message while your team sets things up."],
  gets=[("One intake form","A single form captures everything you need from a new client, and sends it where it belongs."),
        ("Project set up automatically","The board, task list, shared folder and welcome message are created the moment a client signs."),
        ("Error alerts","If a step fails, the right person is told straight away, so nothing quietly breaks."),
        ("Documentation and training","Written step-by-step procedures and a training session, so your team can run and change it.")],
  steps=["Map your onboarding","Design the form and flow","Build and test","Hand over and train","Check after go-live"],
  inc=["Intake form fitted to your business","Automatic board, tasks, folder and welcome message","Error alerts to the right person","Written procedures","Team training session"],
  who_text="Consultancies, agencies and service firms that take on new clients regularly and want every onboarding to look the same and take minutes.",
  faq=[("Do we have to change the tools we use?","No. We build around the tools you already use, and only suggest something new when it clearly saves you time."),
       ("What if something fails?","The build includes error alerts, so the right person is told immediately and can fix or redo the step."),
       ("How long does it take?","Most builds take two to three weeks from sign-off to handover."),
       ("Can our team change it later?","Yes. You get written procedures and training, so your team can adjust it without us.")]),
 dict(slug="lead-response", name="Lead Response System", short="Every enquiry captured, answered in minutes, and followed up until they reply.",
  time="2 weeks",
  eyebrow="Automation build", h1="Reply to every enquiry in minutes, and never forget a follow-up.",
  sub="Every enquiry lands in one place, gets a reply in your voice within minutes, and is followed up on day 1, 3 and 7 until the lead answers.",
  title="Lead Response System | Mic3 Solution Group",
  desc="Capture every enquiry in one place, reply within minutes in your voice, and follow up on day 1, 3 and 7. Weekly report, documentation and training included.",
  pains=["Enquiries arrive in email, forms and chat, and some are never answered.", "By the time you reply, the buyer has already spoken to someone else.", "Follow-up depends on someone remembering to do it."],
  gets=[("One place for every lead","Forms, email and messages are captured in a single list, so nothing is missed."),
        ("A reply within minutes","A first response in your voice goes out quickly, drafted by AI and reviewed by a person where it matters."),
        ("Follow-up on day 1, 3 and 7","Automatic reminders keep the conversation going until the lead answers or says no."),
        ("A weekly report","A short summary of new leads, replies and what is waiting, so you always know where things stand.")],
  steps=["Map where leads arrive","Write your reply voice","Build and test","Hand over and train","Weekly report starts"],
  inc=["Lead capture from your forms and inboxes","First-reply drafts in your voice","Day 1, 3 and 7 follow-up sequence","Weekly report","Written procedures and team training"],
  who_text="Firms that depend on enquiries for new work and cannot afford slow replies, including consultancies, agencies and professional services.",
  faq=[("Will replies sound like a robot?","No. We write your reply voice with you, and a person on your team reviews anything that matters before it goes out."),
       ("Can leads from different places go in one list?","Yes. Website forms, email and messages are brought together in one place."),
       ("What stops it from chasing people too much?","The follow-up stops as soon as a lead replies, and the schedule is set with you."),
       ("How long does it take to build?","About two weeks from sign-off to handover.")]),
 dict(slug="monthly-support", name="Monthly Support", short="We keep your automations healthy and build the next one.",
  time="Month to month",
  eyebrow="After the build", h1="Keep what we built working, and keep improving it.",
  sub="Monitoring, fixes and the next automation, month to month, so your systems keep working as your business changes.",
  title="Monthly Automation Support | Mic3 Solution Group",
  desc="Month to month support for your automations: monitoring, fixes and the next improvement, with no long contract.",
  pains=["A tool changes and a process quietly stops working.", "The person who understood the setup has moved on.", "You have more ideas than time to build them."],
  gets=[("Monitoring","We watch your automations and are told when something fails."),
        ("Fixes","When something breaks or a tool changes, we repair it."),
        ("The next automation","Each month we can add the next improvement from your audit list."),
        ("A named contact","One person who knows your setup and answers when you ask.")],
  steps=["Review your systems","Set up monitoring","Fix issues as they appear","Monthly check-in","Plan the next build"],
  inc=["Monitoring of the systems we built","Fixes when tools or steps change","Monthly check-in","Room for the next small automation","Month to month, cancel any time"],
  who_text="Teams that already have one of our builds, or a system of their own, and want it looked after without hiring someone.",
  faq=[("Is there a long contract?","No. Support is month to month."),
       ("Can you support something we did not build?","Often yes. We start with a short review, then tell you plainly what we can support."),
       ("What does it cost?","Book an audit or contact us and we will walk you through the option that fits."),
       ("Do we need support after a build?","No. You get documentation and training, so your team can run the system without us. Support is for teams that prefer not to.")]),
]

def head(title, desc, path, extra=""):
    url = BASE + path
    t = html.escape(title, quote=True); d = html.escape(desc, quote=True)
    return ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
      '<title>%s</title><meta name="description" content="%s"><link rel="canonical" href="%s">' % (t, d, url) +
      '<meta property="og:type" content="website"><meta property="og:site_name" content="Mic3 Solution Group"><meta property="og:title" content="%s">' % t +
      '<meta property="og:description" content="%s"><meta property="og:url" content="%s"><meta property="og:image" content="%s/assets/logo-black.png">' % (d, url, BASE) +
      '<meta name="twitter:card" content="summary"><link rel="icon" href="/favicon.ico" sizes="any"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">'
      '<link rel="stylesheet" href="style.css">%s</head><body>' % extra)

def faq_schema(faq):
    return '<script type="application/ld+json">' + json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]}) + '</script>'

def page(s, stats=None, head_html=None, others_extra=True, mid=""):
    others = "".join('<a href="/%s">%s</a>' % (o["slug"], o["name"]) for o in SERVICES if o["slug"] != s["slug"])
    if others_extra: others += '<a href="/rfp-automation">RFP and Proposal Automation</a><a href="/rfp-match">RFP Match Brief</a>'
    h = head_html or head(s["title"], s["desc"], "/" + s["slug"], faq_schema(s["faq"]))
    pains = "".join('<div class="card reveal">%s</div>' % p for p in s["pains"])
    gets = "".join('<div class="card reveal"><div class="num">0%d</div><h3>%s</h3><p>%s</p></div>' % (i+1, a, b) for i,(a,b) in enumerate(s["gets"]))
    steps = "".join("<span>%s</span>" % x for x in s["steps"])
    inc = "".join("<li>%s</li>" % x for x in s["inc"])
    faq = "".join("<details><summary>%s</summary><p>%s</p></details>" % (q, a) for q,a in s["faq"])
    big = 'class="big" style="font-size:30px"'
    return (h + HEADER +
     '<section class="hero"><p class="eyebrow">%s</p><h1>%s</h1><p class="sub">%s</p><a class="btn copper" href="/book-an-audit">Book a workflow audit</a></section>' % (s["eyebrow"], s["h1"], s["sub"]) +
     (('<div class="stats">' + "".join('<div class="stat"><div class="lbl">%s</div><div %s>%s</div><small>%s</small></div>' % (a, big, b, c) for a,b,c in stats) + '</div>') if stats else (
     '<div class="stats"><div class="stat"><div class="lbl">Timeline</div><div %s>%s</div></div>' % (big, s["time"]) +
     '<div class="stat"><div class="lbl">Scope</div><div %s>Fixed</div><small>No hourly billing</small></div>' % big +
     '<div class="stat"><div class="lbl">Delivery</div><div %s>Remote</div><small>Anywhere in the world</small></div></div>' % big)) +
     '<section><p class="eyebrow">Sound familiar?</p><h2 class="reveal">The problem this solves.</h2><div class="grid pain">%s</div></section>' % pains +
     '<section class="full"><div><p class="eyebrow">What you get</p><h2 class="reveal">What we deliver.</h2><div class="grid">%s</div></div></section>' % gets +
     '<section><p class="eyebrow">How it works</p><h2 class="reveal">Five steps, start to finish.</h2><div class="flow after reveal">%s</div>' % steps +
     '<p class="lead">A person on your team always reviews what matters. AI drafts and sorts, people decide.</p></section>' +
     '<section class="full"><div class="two"><div><h2>Included.</h2></div><div><ul>%s</ul><p style="margin-top:24px"><b style="color:var(--ink)">Who it is for.</b> %s</p></div></div></section>' % (inc, s["who_text"]) +
     '<section><h2 class="reveal">Questions.</h2><div class="faq reveal" style="margin-top:34px">%s</div></section>' % faq +
     '<section class="center"><p class="eyebrow">Other services</p><div class="otherlinks">%s</div></section>' % others +
     '<section class="cta"><h2 class="reveal">Start with one process.</h2><p class="lead">Book a workflow audit. No cost, no obligation to talk.</p><a class="btn copper" href="/book-an-audit">Book a workflow audit</a></section>'
     + FOOTER + SCRIPT + "</body></html>")

def overview():
    rows = [dict(slug=s["slug"], name=s["name"], short=s["short"], time=s["time"]) for s in SERVICES[:3]]
    rows.append(dict(slug="rfp-automation", name="RFP and Proposal Automation", short="A compliance matrix, answer library and bid or no-bid checklist for firms that answer RFPs.", time="Specialty"))
    rows.append(dict(slug="rfp-match", name="RFP Match Brief", short="Real, open RFPs that fit your firm, scored with reasons and risks, sent to your inbox.", time="Free to request"))
    rows.append(dict(slug="monthly-support", name=SERVICES[3]["name"], short=SERVICES[3]["short"], time=SERVICES[3]["time"]))
    items = "".join('<a class="svc-row reveal" href="/%s"><span class="svc-n">0%d</span><span class="svc-t"><b>%s</b><em>%s</em></span><span class="svc-m">%s</span><span class="svc-a">&rsaquo;</span></a>' % (r["slug"], i+1, r["name"], r["short"], r["time"]) for i,r in enumerate(rows))
    faq = [("What is a workflow audit?","A one to two week review where we map how work moves through your team, rank the tasks costing you the most hours, and recommend what to automate first. It ends with a 60-minute session for your team."),
     ("Do you work with companies outside Kenya?","Yes. We work remotely with founders and teams anywhere. Everything is done over video calls, shared documents and the tools you already use."),
     ("What does it cost?","Every project is fixed scope with no hourly billing. Book an audit and we'll walk you through the right option and its price. If you sign a build within 30 days of the audit report, the audit fee is credited against it."),
     ("How long does a build take?","Most builds take two to three weeks from sign-off to handover. The audit comes first and takes one to two weeks."),
     ("Do we have to change the tools we already use?","No. We build around the tools you already use, and only suggest something new when it clearly saves you time."),
     ("Is AI making decisions about our business?","No. AI drafts, sorts and summarises, and a person on your team reviews anything that matters. Every automation is built with a human check at the points where mistakes would be costly."),
     ("What happens after the build is finished?","You get written step-by-step procedures and training so anyone on your team can run it. If you want us to keep watching it, Monthly Support covers monitoring, fixes and the next automation."),
     ("How do we get started?","Book a workflow audit using the form on this site. We'll reply with a short call to understand your team and agree the scope.")]
    h = head("Services: Workflow Automation, Audits and RFP Systems | Mic3 Solution Group",
             "Workflow audits, client intake and lead response automation, RFP response systems and monthly support. Fixed scope, fixed timeline, delivered remotely.", "/services", faq_schema(faq))
    return (h + HEADER +
     '<section class="hero" style="padding:100px 8%% 90px"><p class="eyebrow">Services</p><h1>Systems that run your busy work.</h1>'
     '<p class="sub">Fixed scope. Fixed timeline. We build the system around how your team already works, then train your people to run it.</p>'
     '<a class="btn copper" href="/book-an-audit">Book a workflow audit</a></section>'
     '<section><div class="svc-list">%s</div></section>' % items +
     '<section class="full"><div class="two"><div><h2>How we work.</h2></div><div><p>Every project starts with a workflow audit, so we build the right thing. Then we build it, document it and train your team. Fixed scope and no hourly billing, and if you sign a build within 30 days of the audit report, the audit fee is credited.</p><p><a class="btn" href="/book-an-audit">Book a workflow audit</a></p></div></div></section>'
     '<section><h2 class="reveal">Questions.</h2><div class="faq reveal" style="margin-top:34px">' + "".join("<details><summary>%s</summary><p>%s</p></details>" % (q, a) for q,a in faq) + '</div></section>'
     + FOOTER + SCRIPT + "</body></html>")

if __name__ == "__main__":
    for s in SERVICES:
        open(s["slug"] + ".html", "w").write(page(s))
    open("services.html", "w").write(overview())
    print("wrote", len(SERVICES), "pages + services.html")
