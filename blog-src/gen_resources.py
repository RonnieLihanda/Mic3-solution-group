#!/usr/bin/env python3
"""Builds 3 pages: rfp-software-vs-mic3, chatgpt-for-rfps, bid-no-bid-checklist (+ xlsx).
Run from the site folder with the tools venv python, after gen_template.py."""
import sys, html
sys.path.insert(0, "blog-src")
import gen_services as g
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation

TH = 'style="text-align:left;padding:10px 12px;background:#1c1c1c;color:#fff;font-size:14px"'
TD = 'style="text-align:left;padding:10px 12px;border-bottom:1px solid #e5e1dc;font-size:14px;vertical-align:top"'

def table(heads, rows):
    hh = "".join("<th %s>%s</th>" % (TH, h) for h in heads)
    rr = "".join("<tr>%s</tr>" % "".join("<td %s>%s</td>" % (TD, c) for c in r) for r in rows)
    return '<div style="overflow-x:auto;margin-top:30px"><table style="border-collapse:collapse;width:100%%;min-width:640px"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (hh, rr)

def cards(items):
    return "".join('<div class="card reveal"><h3>%s</h3><p>%s</p></div>' % (a, b) for a, b in items)

def page(fname, path, title, desc, eyebrow, h1, sub, short, sections, faq, cta_h, cta_p, cta_link, cta_label, links, hero_btn=""):
    h = g.head(title, desc, path, g.faq_schema(faq))
    faqh = "".join("<details><summary>%s</summary><p>%s</p></details>" % (q, a) for q, a in faq)
    ol = "".join('<a href="%s">%s</a>' % l for l in links)
    body = (h + g.HEADER +
        '<section class="hero"><p class="eyebrow">%s</p><h1>%s</h1><p class="sub">%s</p>%s</section>' % (eyebrow, h1, sub, hero_btn) +
        '<section><p class="lead" data-aiseo-short><strong>In short:</strong> %s</p></section>' % short +
        sections +
        '<section><h2 class="reveal">Questions.</h2><div class="faq reveal" style="margin-top:34px">%s</div></section>' % faqh +
        '<section class="center"><p class="eyebrow">Keep reading</p><div class="otherlinks">%s</div></section>' % ol +
        '<section class="cta"><h2 class="reveal">%s</h2><p class="lead">%s</p><a class="btn copper" href="%s">%s</a></section>' % (cta_h, cta_p, cta_link, cta_label) +
        g.FOOTER + g.SCRIPT + "</body></html>")
    open(fname, "w").write(body)

def sec(eyebrow, h2, inner, cls=""):
    return '<section%s><p class="eyebrow">%s</p><h2 class="reveal">%s</h2>%s</section>' % (cls, eyebrow, h2, inner)

# ---------- Page 1: RFP software vs Mic3 ----------
def p_software():
    t = table(["", "RFP software", "Mic3 RFP Response System"], [
        ("What you buy", "A licence to a platform", "A process built around how you bid, with AI tools inside it"),
        ("Setup", "Your team loads the answer library and configures the tool", "We build the matrix, answer library and bid/no-bid checklist and load your content with you"),
        ("Who does the work", "Your proposal staff", "We work alongside your team, then train them to run it"),
        ("Best fit", "Teams with dedicated proposal staff and a high volume of questionnaires", "Small contractors and consultancies that bid without a proposal team"),
        ("What happens after", "You own a tool and learn it", "You own a working process, and we support it if you want"),
    ])
    s = sec("Side by side", "Two different things.", '<p class="lead">Software is a tool. A response system is a tool plus the process and the people trained to use it. Which one you need depends on who is bidding.</p>' + t)
    s += sec("Honest answer", "When software is the better choice.", '<div class="grid">' + cards([
        ("You have a proposal team", "If several people write bids every week, a dedicated platform pays for itself."),
        ("Volume is high", "Hundreds of security or due diligence questionnaires a year need a shared library at scale."),
        ("You already have the process", "If your bid steps are clear and written down, you may only need the tool."),
    ]) + '</div>', ' class="full"')
    s += sec("Where we fit", "When a built system is the better choice.", '<div class="grid">' + cards([
        ("One person writes everything", "Every bid waits on the same person, so you pass on good opportunities."),
        ("You lost on a missed requirement", "A compliance matrix and a second check catch what a tired writer misses."),
        ("You do not know what to bid on", "A bid/no-bid checklist stops you spending a week on a bid you were never going to win."),
    ]) + '</div>')
    faq = [
     ("Do I need RFP software to respond to RFPs?", "No. Many small firms win bids with a clear process, an answer library kept in ordinary files and a compliance matrix. Software helps most when volume is high and several people write."),
     ("What is the difference between RFP software and an RFP response system?", "RFP software is a tool you license and set up yourself. An RFP response system is the tool plus the process around it: how you decide to bid, track requirements, reuse answers and review before submission. Mic3 builds the second one."),
     ("Is Mic3 an RFP software company?", "No. We build a custom system around your own bid process, using AI where it helps, and we train your team to run it."),
     ("Can I use software and Mic3 together?", "Yes. If you already use a platform, we can set up the process and answer content that goes into it."),
    ]
    page("rfp-software-vs-mic3.html", "/rfp-software-vs-mic3", "RFP Software vs an RFP Response System Built for You | Mic3 Solution Group",
        "RFP software or a done-for-you RFP response system? A plain comparison for small firms that bid without a proposal team.",
        "Compare", "RFP software or an RFP response system?", "A plain comparison for firms that bid without a proposal team.",
        "RFP software is a tool you license and set up yourself. An RFP response system is a tool plus the process and training around it. Small firms without a proposal team usually need the second one.",
        s, faq, "Not sure which you need?", "Send us one open RFP and we will show you what a built system would do with it.", "/rfp-match", "Get a free RFP Match Brief",
        [("/compliance-matrix-template", "Free compliance matrix template"), ("/chatgpt-for-rfps", "ChatGPT for RFPs"), ("/rfp-automation", "RFP and Proposal Automation")])

# ---------- Page 2: ChatGPT for RFPs ----------
def p_chatgpt():
    t = table(["", "ChatGPT on its own", "A system built around your process"], [
        ("Reading a long solicitation", "May skip or merge requirements in a long document", "Extracts every requirement into a matrix that a person checks"),
        ("Your company facts", "Does not know them unless you paste them every time", "Draws on an approved answer library"),
        ("Tracking", "No owners, statuses or deadlines", "Each requirement has an owner and a status"),
        ("Deciding whether to bid", "Gives an opinion with no scoring history", "Uses a scored bid/no-bid checklist you agree in advance"),
        ("Confidential material", "Depends on how each person uses it", "Set up with clear rules about what goes where"),
        ("Quality control", "Reads fluently even when it is wrong", "A named reviewer checks every mandatory item"),
    ])
    s = sec("Side by side", "Good at sentences, weak at process.", '<p class="lead">ChatGPT is a strong writing assistant. A bid is not only writing. It is finding requirements, matching them to evidence, tracking who owns what and checking before you submit.</p>' + t)
    s += sec("Fair is fair", "When ChatGPT alone is enough.", '<p class="lead">For one small RFQ, a short quote, or tidying a paragraph you already wrote, ChatGPT is fine. Check every fact it adds, and never paste anything the buyer marked confidential.</p>', ' class="full"')
    s += sec("What we build", "AI inside a process, with a person in charge.", '<div class="grid">' + cards([
        ("Compliance matrix", "Every requirement pulled out, owned and tracked."),
        ("Answer library", "Your approved answers, ready to reuse and easy to keep current."),
        ("Bid/no-bid checklist", "A scored decision, made before anyone starts writing."),
    ]) + '</div>')
    faq = [
     ("Can ChatGPT write an RFP response?", "It can draft sections, but it does not know your company, can miss requirements in long documents and can state things that are wrong. Use it for drafts, then have a person check every mandatory requirement."),
     ("Is it safe to put an RFP into ChatGPT?", "Only if the solicitation allows it and you have checked your settings. Some buyers restrict sharing their documents, so read the terms first."),
     ("What is better than ChatGPT for RFPs?", "A process that uses AI inside it: a compliance matrix, an approved answer library, a bid/no-bid checklist and a human review step. That is what Mic3 builds."),
     ("Can AI find RFPs I should bid on?", "Yes, AI can help find and score open opportunities against your strengths. A person should still confirm each one is real, open and a fit."),
    ]
    page("chatgpt-for-rfps.html", "/chatgpt-for-rfps", "ChatGPT for RFPs: What It Can and Cannot Do | Mic3 Solution Group",
        "Can ChatGPT write your RFP response? What it does well, where it fails, and what a proper RFP response system adds.",
        "Compare", "Can ChatGPT write your RFP response?", "What it does well, where it fails, and what to build around it.",
        "ChatGPT can draft RFP answers, but it can miss requirements, does not know your company and has no way to track owners or deadlines. A response system puts AI inside a process with a person checking every mandatory item.",
        s, faq, "See the system on a real RFP.", "Watch each step run on a real open solicitation, with gaps flagged for a person.", "/rfp-demo", "Watch the RFP demo",
        [("/compliance-matrix-template", "Free compliance matrix template"), ("/rfp-software-vs-mic3", "RFP software vs Mic3"), ("/bid-no-bid-checklist", "Bid/no-bid checklist")])

# ---------- Page 3: bid/no-bid ----------
CRIT = [
 ("Fit with our core services", 3, "How closely does the work match what we do best?"),
 ("Relevant past performance", 3, "Can we show recent, similar work with references?"),
 ("Can we meet every mandatory requirement", 3, "Licences, staff, equipment, certifications."),
 ("Relationship or insight into the buyer", 2, "Have we spoken to the buyer or worked with them?"),
 ("Time and people to respond well", 2, "Is there enough time and a named owner for each section?"),
 ("Price position and margin", 2, "Can we price to win and still make money?"),
 ("Contract value and size", 1, "Is it worth the effort of bidding?"),
 ("Strategic value", 1, "Does it open a market or build proof we need?"),
]
KO = ["Are we eligible (size, set-aside, location, registration)?", "Can we meet every mandatory requirement?", "Is the deadline realistic for us?"]

def build_bnb_xlsx():
    wb = Workbook(); ws = wb.active; ws.title = "Bid or no-bid"
    ink, copper = "1C1C1C", "BD9479"
    cream = PatternFill("solid", fgColor="F8F7F4"); thin = Side(style="thin", color="D9D4CE")
    for r in range(1, 5):
        for c in range(1, 5): ws.cell(row=r, column=c).fill = cream
    ws["A1"] = "Bid or No-Bid Checklist"; ws["A1"].font = Font(bold=True, size=18, color=copper)
    ws["A2"] = "Opportunity:"; ws["A3"] = "Due date:"; ws["A4"] = "Mic3 Solution Group | mic3solutionsgroup.com"
    ws["A2"].font = Font(bold=True); ws["A3"].font = Font(bold=True); ws["A4"].font = Font(italic=True, size=9, color="5B4F47")
    ws["A6"] = "Step 1. Knock-out questions. One No means do not bid."; ws["A6"].font = Font(bold=True, size=12)
    dv = DataValidation(type="list", formula1='"Yes,No"', allow_blank=True); ws.add_data_validation(dv)
    for i, q in enumerate(KO):
        ws.cell(row=7 + i, column=1, value=q); c = ws.cell(row=7 + i, column=2); dv.add(c)
    ws["A11"] = "Step 2. Score each item from 0 (very weak) to 5 (very strong)."; ws["A11"].font = Font(bold=True, size=12)
    for i, h in enumerate(["Criterion", "Weight", "Score (0-5)", "Weighted", "What to ask"], 1):
        c = ws.cell(row=12, column=i, value=h); c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor=ink)
        c.border = Border(bottom=Side(style="medium", color=copper))
    dv2 = DataValidation(type="whole", operator="between", formula1="0", formula2="5", allow_blank=True); ws.add_data_validation(dv2)
    for i, (n, w, q) in enumerate(CRIT):
        r = 13 + i
        ws.cell(row=r, column=1, value=n); ws.cell(row=r, column=2, value=w); dv2.add(ws.cell(row=r, column=3))
        ws.cell(row=r, column=4, value="=B%d*C%d" % (r, r)); ws.cell(row=r, column=5, value=q)
        for c in range(1, 6): ws.cell(row=r, column=c).border = Border(bottom=thin)
    last = 12 + len(CRIT)
    ws.cell(row=last + 2, column=1, value="Score as a percentage").font = Font(bold=True)
    ws.cell(row=last + 2, column=2, value="=IFERROR(SUM(D13:D%d)/(SUM(B13:B%d)*5),0)" % (last, last)).number_format = "0%"
    ws.cell(row=last + 3, column=1, value="Recommendation").font = Font(bold=True)
    ws.cell(row=last + 3, column=2, value='=IF(COUNTIF(B7:B9,"No")>0,"NO BID (knock-out)",IF(COUNTA(C13:C%d)<%d,"Score every item",IF(B%d>=0.7,"BID",IF(B%d>=0.5,"DISCUSS: bid only if the gaps can be closed","NO BID"))))' % (last, len(CRIT), last + 2, last + 2)).font = Font(bold=True, size=12, color="B00020")
    ws.cell(row=last + 5, column=1, value="Rule of thumb: 70% or more is a bid, 50 to 70% needs a decision from the owner, below 50% is a no-bid. Agree the rule before you look at any opportunity, so the score decides, not enthusiasm.")
    ws.cell(row=last + 5, column=1).alignment = Alignment(wrap_text=True, vertical="top"); ws.merge_cells(start_row=last + 5, start_column=1, end_row=last + 5, end_column=5); ws.row_dimensions[last + 5].height = 45
    for col, w in zip("ABCDE", (46, 14, 14, 12, 60)): ws.column_dimensions[col].width = w
    ws.sheet_properties.tabColor = copper
    wb.save("bid-no-bid-checklist.xlsx")

def p_bnb():
    dl = '<a class="btn copper" href="/bid-no-bid-checklist.xlsx" download>Download the Excel checklist</a>'
    rows = [(a, str(w), q) for a, w, q in CRIT]
    s = sec("The method", "Knock-outs first, then a weighted score.", '<p class="lead">Start with three yes or no questions. If any answer is no, stop. If all are yes, score eight factors from 0 to 5. Each factor has a weight, so what matters most counts most.</p>' +
        table(["Factor", "Weight", "Ask"], rows))
    s += sec("Knock-out questions", "One No means do not bid.", '<div class="grid">' + cards([(k, "Answer yes or no before you read further.") for k in KO]) + '</div>', ' class="full"')
    s += sec("Get the file", "Free. No sign-up.", '<p class="lead">The workbook adds the weights for you and gives a bid, discuss or no-bid result. Agree the cut-off before you look at an opportunity.</p>' + dl, ' class="center"')
    faq = [
     ("What is a bid/no-bid decision?", "A bid/no-bid decision is a structured choice, made before writing starts, about whether an RFP is worth responding to. It weighs fit, ability to meet requirements, relationships, time, price and value."),
     ("How do I score a bid or no-bid checklist?", "Give each factor a score from 0 to 5, multiply by its weight, add them up and compare the total to the maximum. In this template, 70 percent or more is a bid and below 50 percent is a no-bid."),
     ("When should I say no to an RFP?", "Say no when you cannot meet a mandatory requirement, you are not eligible, the deadline is unrealistic, or the score is low. Declining weak bids frees time for strong ones."),
     ("Is the checklist free?", "Yes. It is a free Excel file with no sign-up."),
    ]
    page("bid-no-bid-checklist.html", "/bid-no-bid-checklist", "Free Bid or No-Bid Checklist (Excel) for RFPs | Mic3 Solution Group",
        "A free bid/no-bid checklist in Excel: three knock-out questions, eight weighted factors and a clear recommendation for each RFP.",
        "Free template", "Bid or no-bid checklist.", "Decide before you write. A free Excel scorecard for every RFP.",
        "A bid/no-bid checklist scores an RFP before anyone starts writing. Three knock-out questions come first, then eight weighted factors give a bid, discuss or no-bid result. This page includes a free Excel version.",
        s, faq, "Want this built into every bid?", "We set up the decision step, the compliance matrix and the answer library around your process.", "/rfp-automation", "See RFP and Proposal Automation",
        [("/compliance-matrix-template", "Compliance matrix template"), ("/blog/why-bids-fail-is-not-a-writing-problem", "Why bids fail"), ("/rfp-demo", "Watch the RFP demo")], dl)

if __name__ == "__main__":
    build_bnb_xlsx(); p_software(); p_chatgpt(); p_bnb(); print("ok")
