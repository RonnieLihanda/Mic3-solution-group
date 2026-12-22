#!/usr/bin/env python3
"""Builds rfp-demo.html (interactive RFP walkthrough on a real open public RFP) plus demo.css and demo.js.
Run from the site folder:  python3 blog-src/gen_demo.py"""
import sys, html, json
sys.path.insert(0, "blog-src")
import gen_services as g

TITLE = "See the RFP system work on a real bid | Mic3 Solution Group"
DESC = "Watch a real open RFP go through our system: requirements pulled into a compliance matrix, a bid or no-bid score, draft answers with gaps flagged, and a submission plan."

# status: ok / work / gap
REQS = [
 ("R01","Submit two separate PDF files, a Technical Proposal with no pricing and a Cost Proposal.","Submission rules","work","Pricing anywhere in the technical file can sink the bid. Split the files and check both before sending.","Bid manager"),
 ("R02","Proposals due 11 January 2027. Late proposals are not considered.","Deadline","ok","Internal deadline set for 8 January, three days early.","Bid manager"),
 ("R03","Signed cover letter with legal name, contact, authorised signer and a statement that the offer stays valid for 180 days.","Forms","ok","Template ready in the answer library.","Owner"),
 ("R04","Executive summary of the offer.","Technical Proposal","ok","Draft built from past answers (see Step 4).","Bid manager"),
 ("R05","Company profile: staff numbers, organisation chart, key personnel resumes, any subcontractors.","Technical Proposal","work","Resumes need updating for the two named engineers.","Operations lead"),
 ("R06","At least five years of experience serving government or public-sector clients.","Qualifications","ok","Meets it with six years. Cite the strongest two clients.","Bid manager"),
 ("R07","Technical work plan covering monitoring, help desk, patching, escalation and transition from the current provider.","Technical Proposal","work","Transition timeline is missing from past answers. Needs writing.","Technical lead"),
 ("R08","Fee schedule: fixed monthly fee, hourly rates, remote and on-site rates, after-hours rates, one-time costs. Prices fixed for the full term, including extensions.","Cost Proposal","work","Fixed pricing through renewals is a margin risk. Review with finance.","Owner"),
 ("R09","Three references, at least two with remote staff or several locations.","References","work","Only one reference currently fits the multi-location test.","Bid manager"),
 ("R10","Provide your proposed services agreement and clearly list any exceptions to the library's terms.","Contract","work","Our standard agreement has two clauses that need flagging as exceptions.","Owner"),
 ("R11","Certificates of general liability and workers' compensation insurance, plus any bonding.","Insurance","ok","Both on file. Confirm bonding is not required.","Operations lead"),
 ("R12","Evidence of current cybersecurity liability insurance covering breaches and incidents.","Scope of Work (buried)","gap","This sits in the scope section, not the insurance section. Most firms miss it. We have no policy yet.","Owner"),
 ("R13","Do not use the library's data for AI model training. Any AI tools must run in a closed, secure environment.","Scope of Work (buried)","work","Needs a written statement describing the tools and where data stays.","Technical lead"),
 ("R14","Disclose every subcontractor, software platform, hosting provider and data location, including offshore support.","Scope of Work (buried)","gap","Our after-hours help desk is partly offshore. It must be disclosed, and may count against us.","Technical lead"),
 ("R15","No extra charge for replacing end-of-life equipment, and a credit for any service that misses its SLA.","Billing","work","Changes the pricing model. Build it into the fee schedule.","Owner"),
 ("R16","Role-based, least-privilege access. No unrestricted access to staff or public computers without approval.","Security","ok","Matches our current practice. One paragraph needed.","Technical lead"),
 ("R17","Notify the library in writing of any ambiguity before the deadline, or the issue is treated as waived.","Conditions","work","Two unclear points found. Send questions this week.","Bid manager"),
 ("R18","Monitor the library's website for addenda. Changes arrive only as written addenda.","Conditions","ok","Weekly addenda check added to the calendar.","Bid manager"),
]
SCORE = [("Fit with our services",5,"Managed IT is our core work."),
         ("Eligibility",4,"Meets the five-year rule, but only one strong reference."),
         ("Compliance gaps",2,"Two gaps and nine items needing work. One gap needs a policy bought."),
         ("Pricing risk",3,"Fixed fees through renewals, plus free equipment replacement."),
         ("Time to deadline",4,"Twenty days. Enough, if insurance starts now."),
         ("Competitive position",3,"Likely a strong incumbent. Our edge is a smaller, faster team.")]
DRAFTS = [
 ("Executive summary","From your answer library",
  'We are a managed IT provider with six years of experience supporting public-sector and non-profit teams. We would take over day-to-day monitoring, help desk and patching, working alongside your IT staff so nothing is dropped during the handover. Our approach is built around quick response, clear reporting and fixed, predictable costs. <mark>[Add one named outcome, for example average ticket time cut by a stated percentage.]</mark>'),
 ("AI and data use statement","Needs your input",
  'We do not use client information to train AI models, and we do not sell or share it. Any AI-enabled tool we use runs in a closed environment that prevents outside access or reuse of your data. The tools we propose are: <mark>[List the tools and where each one stores data.]</mark>'),
 ("Offshore and data locations","Gap: needs a decision",
  'All client data is hosted in <mark>[hosting location]</mark>. Help desk support is provided by our US-based team from <mark>[hours]</mark>. <mark>[Decision needed: after-hours support is partly offshore. Disclose it, or move it to a US-based partner before the deadline.]</mark>'),
]
PLAN = [("Mon 28 Dec","Send the two clarification questions to the library","Bid manager"),
        ("Wed 30 Dec","Request the cyber liability insurance quote","Owner"),
        ("Mon 4 Jan","Insurance quote in hand, offshore decision made","Owner"),
        ("Wed 6 Jan","Full draft complete, pricing reviewed","Bid manager"),
        ("Fri 8 Jan","Final read, signatures, two PDFs checked for pricing leaks","Bid manager"),
        ("Mon 11 Jan","Submitted early, with proof of delivery saved","Bid manager")]

STAT = {"ok":("Ready","ok"),"work":("Needs work","work"),"gap":("Gap","gap")}
n_ok = sum(1 for r in REQS if r[3]=="ok"); n_work = sum(1 for r in REQS if r[3]=="work"); n_gap = sum(1 for r in REQS if r[3]=="gap")
total = sum(s[1] for s in SCORE); pct = round(total / (5*len(SCORE)) * 100)

rows = "".join('<tr class="r %s"><td>%s</td><td>%s<small>%s</small></td><td><span class="chip %s">%s</span></td><td>%s</td><td>%s</td></tr>' % (
    r[3], r[0], html.escape(r[1]), html.escape(r[2]), r[3], STAT[r[3]][0], html.escape(r[4]), r[5]) for r in REQS)
score_rows = "".join('<div class="sc"><div class="sct"><b>%s</b><span>%d / 5</span></div><div class="bar"><i style="--w:%d%%"></i></div><p>%s</p></div>' % (a, b, b*20, c) for a,b,c in SCORE)
drafts = "".join('<div class="draft"><div class="dh"><b>%s</b><span class="chip %s">%s</span></div><p>%s</p></div>' % (
    a, "ok" if "library" in b else ("gap" if "Gap" in b else "work"), b, c) for a,b,c in DRAFTS)
plan = "".join('<div class="pl"><span class="pd">%s</span><span class="pt">%s</span><span class="po">%s</span></div>' % p for p in PLAN)

STEPS = [("1","Read the RFP"),("2","Compliance matrix"),("3","Bid or no-bid"),("4","Draft answers"),("5","Submission plan")]
tabs = "".join('<button class="tab%s" data-step="%d"><i>%s</i>%s</button>' % (" on" if i==0 else "", i, n, t) for i,(n,t) in enumerate(STEPS))

p1 = ('<div class="panel on" data-panel="0"><h3>The document comes in.</h3>'
      '<p class="muted">A 24-page Managed IT Services RFP from a public library system. Verified open on 22 December 2026. Proposals close 11 January 2027.</p>'
      '<div class="facts"><div><b>24</b><span>pages read</span></div><div><b>%d</b><span>requirements found</span></div><div><b>3</b><span>buried in the scope section</span></div><div><b>20</b><span>days to deadline</span></div></div>'
      '<div class="sample"><b>Sample bidder used in this demo</b><p>A 12-person IT services firm, six years in business, public-sector and non-profit clients, no cyber insurance policy yet, and a help desk that is partly offshore after hours. This firm is fictional, built to show how the system reads an RFP against a real company profile.</p></div>'
      '<button class="btn copper next" data-go="1">Run the analysis</button></div>') % len(REQS)
p2 = ('<div class="panel" data-panel="1"><h3>Every requirement, tracked.</h3>'
      '<p class="muted">Pulled from across the whole document, then compared with the sample firm. <b>%d ready, %d need work, %d gaps.</b></p>'
      '<div class="filters"><button class="f on" data-f="all">All %d</button><button class="f" data-f="gap">Gaps %d</button><button class="f" data-f="work">Needs work %d</button><button class="f" data-f="ok">Ready %d</button></div>'
      '<div class="tw"><table><thead><tr><th>ID</th><th>Requirement</th><th>Status</th><th>What to do</th><th>Owner</th></tr></thead><tbody>%s</tbody></table></div>'
      '<p class="muted small">The three items marked "buried" are the kind that get a good proposal rejected. They sit in the scope section, not where a bidder would look for insurance or data rules.</p>'
      '<button class="btn copper next" data-go="2">Score the bid</button></div>') % (n_ok, n_work, n_gap, len(REQS), n_gap, n_work, n_ok, rows)
p3 = ('<div class="panel" data-panel="2"><h3>Should we bid?</h3>'
      '<p class="muted">Six checks, scored against the sample firm, before anyone spends days writing.</p>'
      '<div class="verdict"><div class="ring" style="--p:%d"><b>%d%%</b></div><div><span class="chip work">Bid with conditions</span>'
      '<p>Worth bidding, if the cyber insurance is arranged and the offshore question is settled by 4 January. If either fails, no-bid.</p></div></div>'
      '<div class="scs">%s</div>'
      '<button class="btn copper next" data-go="3">See the drafts</button></div>') % (pct, pct, score_rows)
p4 = ('<div class="panel" data-panel="3"><h3>Drafts, with the gaps flagged.</h3>'
      '<p class="muted">Answers are drafted from the firm\'s own library. Where the system does not have the facts, it marks the gap instead of inventing it. A person reviews every draft.</p>'
      '<div class="drafts">%s</div>'
      '<button class="btn copper next" data-go="4">Plan the submission</button></div>') % drafts
p5 = ('<div class="panel" data-panel="4"><h3>A plan back from the deadline.</h3>'
      '<p class="muted">Every open item gets an owner and a date, working backwards from 11 January.</p>'
      '<div class="plan">%s</div>'
      '<div class="end"><p><b>That is the system.</b> On your firm it runs on your past work, your people and your bids, and your team learns to run it.</p>'
      '<a class="btn copper" href="/rfp-match">Get a free brief on your firm</a> <a class="btn ghost" href="/book-an-audit">Book a workflow audit</a></div></div>') % plan

CSS = """
.demo{max-width:1100px;margin:0 auto;padding:40px max(5%,20px) 100px}
.tabs{display:flex;gap:10px;flex-wrap:wrap;margin-bottom:26px}
.tab{background:#fff;border:1px solid rgba(0,0,0,.1);border-radius:980px;padding:12px 20px;font-size:15px;cursor:pointer;color:var(--ink);font-family:inherit;display:flex;gap:10px;align-items:center}
.tab i{font-style:normal;background:#eee;border-radius:50%;width:24px;height:24px;display:inline-flex;align-items:center;justify-content:center;font-size:13px}
.tab.on{background:var(--ink);color:#fff;border-color:var(--ink)}.tab.on i{background:var(--copper);color:var(--ink)}
.panel{display:none;background:#fff;border-radius:28px;padding:44px;box-shadow:0 12px 40px rgba(0,0,0,.08)}
.panel.on{display:block;animation:rise .45s ease}
@keyframes rise{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
.panel h3{font-size:32px;letter-spacing:-.02em;margin:0 0 8px}.muted{color:var(--grey)}.small{font-size:14px}
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:16px;margin:28px 0}
.facts div{background:#f5f5f7;border-radius:20px;padding:22px}.facts b{display:block;font-size:40px;letter-spacing:-.03em}.facts span{color:var(--grey);font-size:14px}
.sample{border-left:3px solid var(--copper);padding:6px 0 6px 18px;margin:0 0 28px}.sample p{color:var(--grey);margin:6px 0 0}
.next{margin-top:26px;cursor:pointer;font-family:inherit}
.btn.ghost{background:transparent;color:var(--ink);border:1px solid rgba(0,0,0,.2)}.btn.ghost:hover{background:#f5f5f7}
.filters{display:flex;gap:8px;margin:20px 0;flex-wrap:wrap}.f{background:#f5f5f7;border:0;border-radius:980px;padding:8px 16px;cursor:pointer;font-family:inherit;font-size:14px}.f.on{background:var(--copper);color:var(--ink)}
.tw{overflow-x:auto}table{width:100%;border-collapse:collapse;font-size:15px;min-width:720px}
th{text-align:left;font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:var(--grey);padding:10px 12px;border-bottom:1px solid #e5e5ea}
td{padding:14px 12px;border-bottom:1px solid #f0f0f2;vertical-align:top}td small{display:block;color:var(--grey);font-size:12px;margin-top:4px}
tr.r{animation:rise .4s ease both}
.chip{display:inline-block;border-radius:980px;padding:4px 12px;font-size:12px;font-weight:600;white-space:nowrap}
.chip.ok{background:#e3f4e8;color:#1f6b3a}.chip.work{background:#fff0d6;color:#8a5a00}.chip.gap{background:#fde4e1;color:#a3281d}
.verdict{display:flex;gap:30px;align-items:center;margin:26px 0}.verdict>div:last-child{flex:1}.verdict p{margin:10px 0 0}
.ring{width:130px;height:130px;border-radius:50%;background:conic-gradient(var(--copper) calc(var(--p)*1%),#eee 0);display:flex;align-items:center;justify-content:center;position:relative}
.ring:before{content:"";position:absolute;inset:12px;background:#fff;border-radius:50%}.ring b{position:relative;font-size:28px}
.scs{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:18px 30px}
.sct{display:flex;justify-content:space-between}.sct span{color:var(--grey)}.sc p{color:var(--grey);font-size:14px;margin:6px 0 0}
.bar{height:8px;background:#eee;border-radius:8px;margin-top:8px;overflow:hidden}.bar i{display:block;height:100%;width:0;background:var(--copper);border-radius:8px;transition:width 1s ease}
.panel.on .bar i{width:var(--w)}
.drafts{display:grid;gap:18px;margin-top:20px}.draft{background:#f8f8fa;border-radius:20px;padding:24px}.draft p{margin:10px 0 0;color:#3a3a3c}
.dh{display:flex;justify-content:space-between;align-items:center;gap:12px}
mark{background:#ffe8a8;padding:2px 5px;border-radius:5px}
.plan{margin-top:20px}.pl{display:grid;grid-template-columns:120px 1fr 150px;gap:16px;padding:16px 0;border-bottom:1px solid #eee}.pd{font-weight:600}.po{color:var(--grey);text-align:right}
.end{background:#1d1d1f;color:#f5f5f7;border-radius:22px;padding:32px;margin-top:30px}.end p{color:#d2d2d7;margin:0 0 18px}.end .btn.ghost{color:#fff;border-color:rgba(255,255,255,.3)}.end .btn.ghost:hover{background:rgba(255,255,255,.08)}
@media(max-width:700px){.panel{padding:26px}.pl{grid-template-columns:1fr}.po{text-align:left}}
"""

JS = """
(function(){
var tabs=document.querySelectorAll('.tab'),panels=document.querySelectorAll('.panel');
function go(i){tabs.forEach(function(t,k){t.classList.toggle('on',k===i)});panels.forEach(function(p,k){p.classList.toggle('on',k===i)});
var el=document.querySelector('.demo');if(el){window.scrollTo({top:el.offsetTop-70,behavior:'smooth'})}
document.querySelectorAll('.panel.on tr.r').forEach(function(r,n){r.style.animationDelay=(n*60)+'ms'})}
tabs.forEach(function(t){t.addEventListener('click',function(){go(+t.dataset.step)})});
document.querySelectorAll('[data-go]').forEach(function(b){b.addEventListener('click',function(){go(+b.dataset.go)})});
document.querySelectorAll('.f').forEach(function(b){b.addEventListener('click',function(){
document.querySelectorAll('.f').forEach(function(x){x.classList.toggle('on',x===b)});
document.querySelectorAll('tr.r').forEach(function(r){r.style.display=(b.dataset.f==='all'||r.classList.contains(b.dataset.f))?'':'none'})})});
})();
"""

schema = '<script type="application/ld+json">' + json.dumps({"@context":"https://schema.org","@type":"WebPage","name":TITLE,"description":DESC,"url":g.BASE+"/rfp-demo"}) + '</script>'
h = g.head(TITLE, DESC, "/rfp-demo", schema + '<link rel="stylesheet" href="demo.css">')
body = (h + g.HEADER +
 '<section class="hero"><p class="eyebrow">Live walkthrough</p><h1>Watch the system work on a real bid.</h1>'
 '<p class="sub">A real, open government RFP goes in. A compliance matrix, a bid or no-bid score, draft answers and a submission plan come out. Click through it in two minutes.</p>'
 '<a class="btn copper" href="#demo">Start the demo</a></section>'
 '<div class="demo" id="demo"><div class="tabs">%s</div>%s%s%s%s%s</div>' % (tabs, p1, p2, p3, p4, p5) +
 '<section class="center"><p class="eyebrow">On your firm</p><h2 class="reveal">Want this on your next bid?</h2><p class="lead">We build the system around how your team bids, and train your team to run it.</p>'
 '<a class="btn copper" href="/rfp-automation">See RFP and Proposal Automation</a></section>'
 + g.FOOTER + g.SCRIPT + '<script src="demo.js"></script></body></html>')
open("rfp-demo.html", "w").write(body)
open("demo.css", "w").write(CSS.strip() + "\n")
open("demo.js", "w").write(JS.strip() + "\n")
print("ok", len(REQS), n_ok, n_work, n_gap, pct)
