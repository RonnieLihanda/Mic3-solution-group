#!/usr/bin/env python3
"""Builds case-studies.html (overview). Run from the site folder after apply_nav.py."""
import sys
sys.path.insert(0, "blog-src")
import gen_services as g

ROWS = [("case-study", "Tenders from weeks to days", "How a public-sector technology company went from winning nothing to a 33% win rate, with a pipeline anyone on the team can run.", "Workflow automation"),
        ("rfp-demo", "Watch the RFP system work", "A real open RFP goes in. A compliance matrix, bid or no-bid score, draft answers and a submission plan come out.", "Live walkthrough")]
items = "".join('<a class="svc-row reveal" href="/%s"><span class="svc-n">0%d</span><span class="svc-t"><b>%s</b><em>%s</em></span><span class="svc-m">%s</span><span class="svc-a">&rsaquo;</span></a>' % (s, i+1, n, d, t) for i,(s,n,d,t) in enumerate(ROWS))
h = g.head("Case studies: Workflow and RFP Automation Results | Mic3 Solution Group",
           "Real results from workflow and RFP automation: proposals in 2 to 3 days instead of weeks, and a live walkthrough of our RFP system on a real open bid.", "/case-studies")
page = (h + g.HEADER +
  '<section class="hero" style="padding:100px 8%% 90px"><p class="eyebrow">Case studies</p><h1>Proof, not promises.</h1>'
  '<p class="sub">What changed for teams we built systems for, and a walkthrough you can click through yourself.</p>'
  '<a class="btn copper" href="/book-an-audit">Book a workflow audit</a></section>'
  '<section><div class="svc-list">%s</div></section>' % items + g.FOOTER + g.SCRIPT + "</body></html>")
open("case-studies.html", "w").write(page)
print("ok")
