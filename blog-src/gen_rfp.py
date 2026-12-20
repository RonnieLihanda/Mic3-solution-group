#!/usr/bin/env python3
"""Rebuilds rfp-automation.html and rfp-match.html in the same standard as the other service pages.
Keeps each page's existing <head> (title, description, schema). Run from the site folder."""
import re, sys
sys.path.insert(0, "blog-src")
import gen_services as g

def old_head(f):
    s = open(f).read()
    return s[:s.index("<body>") + 6]

AUTO = dict(slug="rfp-automation", name="RFP and Proposal Automation", time="", eyebrow="Our specialty",
 h1="Win more government bids without hiring a proposal team.",
 sub="We build a custom AI system around your RFP and RFQ process, so every bid is faster, compliant and easier to repeat.",
 pains=["Every RFP starts from a blank page, and the same answers are rewritten again.","A missed requirement makes a good proposal non-compliant.","You bid on everything, and spend days on bids you were never going to win.","Proposals depend on one person, and nothing is written down."],
 gets=[("Compliance matrix","Every requirement from the solicitation is pulled into one tracked checklist, with an owner and a status for each, so nothing is missed before you submit."),
       ("Answer library","Your best past answers, capabilities and past performance organised once, then drafted into new responses for your team to review."),
       ("Bid or no-bid checklist","A short scorecard that tells you which opportunities are worth your time before you commit days to them."),
       ("Team training","Your people learn to run the system, with written procedures to keep it working after we leave.")],
 steps=["Workflow audit of how you bid","Design the system","Build and test on a real bid","Hand over and train","Support the next bids"],
 inc=["Compliance matrix fitted to your bids","Answer library built from your past work","Bid or no-bid scorecard","Written procedures and team training","Optional done-for-you support on a particular bid"],
 who_text="Small contractors, consultancies and firms that bid on RFPs and RFQs without a dedicated proposal team. Built from experience writing and managing dozens of government and institutional bids.",
 faq=[("What is an RFP compliance matrix?","One tracked checklist of every requirement in the solicitation, with an owner and a status for each, so nothing is missed before you submit."),
      ("Do you write our proposals for us?","We build the system behind your responses and train your team to run it. If you want extra hands on a particular bid, ask us about done-for-you support when you book your audit."),
      ("How much faster can we respond?","In our case study, response time dropped from two to three weeks to two to three days, and the win rate went from 0 to 33 percent."),
      ("Is this only for US federal bids?","No. It fits any team that answers RFPs, RFQs and similar tenders, including government, institutional and NGO bids."),
      ("Do you use AI to draft answers?","Yes, from your own answer library. A person on your team always reviews what goes out, because AI drafts and people decide."),
      ("How do we get started?","Book a workflow audit. We look at how you bid today, then agree what to build first.")])
AUTO_STATS = [("Response time","2 to 3 days","Down from 2 to 3 weeks"),("Win rate","0 to 33%","In our case study"),("Experience","30+ bids","Written and managed")]

def build_auto():
    html = g.page(AUTO, stats=AUTO_STATS, head_html=old_head("rfp-automation.html"), others_extra=False)
    # other-links: put RFP Match + the three services
    open("rfp-automation.html", "w").write(html.replace('<section class="cta">', '<section class="center"><p class="eyebrow">Free to try</p><h2 class="reveal">See it on your own firm.</h2><p class="lead">Request an RFP Match Brief and get real open RFPs that fit you.</p><a class="btn" href="/rfp-match">Request your brief</a></section><section class="cta">', 1))

def build_match():
    old = open("rfp-match.html").read()
    form = re.search(r'<section class="pain" id="request">.*?</script></section>', old, re.S).group(0)
    form = form.replace('<section class="pain" id="request">', '<section class="full" id="request"><div class="formwrap">').replace('</script></section>', '</script></div></section>')
    form = form.replace('<h2 class="reveal">Get your brief.</h2>', '<p class="eyebrow">Request</p><h2 class="reveal">Get your brief.</h2>')
    h = old_head("rfp-match.html")
    S = g.SERVICES[0]
    best = [("Cost","Free","To request a brief"),("Delivery","By email","Usually within a day"),("Checked","By a person","Before it reaches you")]
    gets = [("Open RFPs that fit","Two or three live opportunities that match your services and past work, with due dates."),
            ("Why each one fits","Plain reasons tied to what your firm already does, and the one risk to watch."),
            ("A bid or no-bid call","So your time goes to the bids worth chasing."),
            ("A clear next step","How we can build the system that finds, scores and drafts these for you every week.")]
    cards = "".join('<div class="card reveal"><div class="num">0%d</div><h3>%s</h3><p>%s</p></div>' % (i+1, a, b) for i,(a,b) in enumerate(gets))
    steps = "".join("<span>%s</span>" % x for x in ["You tell us about your firm","We read your work and awards","We match open RFPs","A person checks it","Brief lands in your inbox"])
    faq = [("Is it really free?","Yes. The brief is free and comes with no obligation."),
           ("Where do the RFPs come from?","From current, open government opportunities that we check are still open and fit your work. We show real dates, so you can act on them."),
           ("What do you do with my details?","We use them only to prepare and send your brief, and one follow-up. We do not share them."),
           ("What if nothing fits right now?","We tell you plainly. We would rather send nothing than send a weak match."),
           ("Do I have to be a US firm?","The briefs currently cover US federal opportunities, so firms that can bid in the US get the most out of it.")]
    faqh = "".join("<details><summary>%s</summary><p>%s</p></details>" % (q,a) for q,a in faq)
    body = (h + g.HEADER +
     '<section class="hero"><p class="eyebrow">Free RFP Match Brief</p><h1>The right RFPs, found for you.</h1><p class="sub">Tell us who you are. We study the work you already bid for, find open government RFPs that fit, and tell you why each one is worth a bid.</p><a class="btn copper" href="#request">Get your brief</a></section>'
     '<div class="stats">' + "".join('<div class="stat"><div class="lbl">%s</div><div class="big" style="font-size:30px">%s</div><small>%s</small></div>' % t for t in best) + '</div>'
     '<section class="full"><div><p class="eyebrow">What you get</p><h2 class="reveal">One page. Real opportunities.</h2><div class="grid">%s</div></div></section>' % cards +
     '<section><p class="eyebrow">How it works</p><h2 class="reveal">From your website to your inbox.</h2><div class="flow after reveal">%s</div><p class="lead">A person on our team checks every brief before it reaches you.</p></section>' % steps +
     form +
     '<section><h2 class="reveal">Questions.</h2><div class="faq reveal" style="margin-top:34px">%s</div></section>' % faqh +
     '<section class="cta"><h2 class="reveal">Want this running for every bid?</h2><p class="lead">We build the system around how your team bids.</p><a class="btn copper" href="/rfp-automation">See RFP and Proposal Automation</a></section>'
     + g.FOOTER + g.SCRIPT + "</body></html>")
    open("rfp-match.html", "w").write(body)

if __name__ == "__main__":
    build_auto(); build_match(); print("ok")
