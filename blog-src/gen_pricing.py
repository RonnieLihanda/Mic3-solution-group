#!/usr/bin/env python3
"""Builds /pricing. Source of truth: Business Model/1 - Offer and Pricing/Mic3 Service Packages.
Run from the site folder with the tools venv python."""
import sys
sys.path.insert(0, "blog-src")
import gen_services as g
from gen_resources import page, sec, table

def tier(name, who, price_usd, price_kes, note, items, link, label, featured=False):
    li = "".join("<li>%s</li>" % i for i in items)
    style = ' style="border:2px solid #bd9479"' if featured else ""
    return ('<div class="card reveal"%s><p class="eyebrow">%s</p><h3>%s</h3>'
            '<p style="font-size:28px;font-weight:600;margin:6px 0 0">%s</p><p style="margin:0 0 10px;color:#5b4f47">%s</p>'
            '<p>%s</p><ul style="padding-left:18px;line-height:1.7">%s</ul><p><a class="btn%s" href="%s">%s</a></p></div>'
            % (style, who, name, price_usd, price_kes, note, li, " copper" if featured else "", link, label))

def build():
    # Step ladder
    ladder = sec("How it works", "Start small. Pay only for the next step.",
        '<div class="grid">' +
        "".join('<div class="card reveal"><p class="eyebrow">%s</p><h3>%s</h3><p>%s</p></div>' % x for x in [
            ("Step 1 &middot; Free", "See it first", "Request an RFP Match Brief, or download a free template. No payment, no sign-up."),
            ("Step 2 &middot; From USD 200", "Workflow audit", "We map the work, rank what costs you most and give a fixed quote. The fee is credited if you build with us within 30 days."),
            ("Step 3 &middot; Fixed price", "We build and train", "One fixed scope, one fixed price, one fixed timeline. Your staff are trained to run it."),
            ("Step 4 &middot; Optional", "We keep it running", "Monthly support to watch the system and fix what breaks. Month to month, cancel any time."),
        ]) + '</div>')

    cards = (
        tier("Workflow Audit and Team Training", "Start here", "From USD 200", "KES 25,000",
             "1 to 2 weeks. Know exactly what to automate, and what to leave alone.",
             ["Map of how work moves through your team", "Ranked list of the tasks costing you most hours", "Written plan with hours recovered and a fixed build quote", "60-minute team session", "Fee credited against a build signed within 30 days"],
             "/book-an-audit", "Book an audit", True) +
        tier("Client Intake to Project Board", "Service businesses", "From USD 1,000", "KES 130,000",
             "2 to 3 weeks. Every new project starts complete, with no manual setup.",
             ["One intake form that collects everything", "Board, tasks, folder and welcome message created automatically", "Written documentation and 60-minute training", "Error alerts if anything fails"],
             "/client-intake", "See the package") +
        tier("Lead Response System", "Teams losing enquiries", "From USD 800", "KES 100,000",
             "2 weeks. No enquiry waits more than a few minutes for a first reply.",
             ["Every enquiry captured in one place", "AI-written first reply in your voice, with optional approval", "Follow-ups on day 1, 3 and 7 that stop when the lead replies", "Weekly report and 60-minute training"],
             "/lead-response", "See the package") +
        tier("RFP Response System", "Firms that bid", "Quote after audit", "Fixed price",
             "A custom system around your bid process: find, score, draft and prepare to submit.",
             ["Compliance matrix and answer library", "Bid/no-bid checklist", "Built around your real RFPs, with your team trained", "Case result: proposals in 2 to 3 days, win rate from 0 to 33%"],
             "/rfp-automation", "See the system") +
        tier("Kenya Starter", "Kenyan teams", "KES 60,000", "About USD 465",
             "One automated step, built properly. For example: signed client to folder, board and welcome email.",
             ["One automation, documented and tested", "Short training for your staff", "Can grow into a full package later, with credit"],
             "/contact", "Ask about it") +
        tier("Monthly Support", "After launch", "From USD 200", "KES 25,000 a month",
             "We monitor, fix and improve what we built. Month to month.",
             ["Monitoring and error fixes", "Small improvements each month", "Cancel any time"],
             "/monthly-support", "See support"))
    pk = sec("Packages", "Six ways to work with us.", '<div class="grid">' + cards + '</div>', ' class="full"')

    inc = sec("In every package", "What you always get.",
        '<div class="grid">' + "".join('<div class="card reveal"><h3>%s</h3><p>%s</p></div>' % x for x in [
            ("Fixed scope, fixed price", "You know the cost and the timeline before work starts. No hourly surprises."),
            ("Training included", "Your staff learn to run it, so you are never locked in."),
            ("Written documentation", "Plain steps anyone on your team can follow."),
            ("Deposit, then sign-off", "50% to start, 50% when you approve the finished work."),
        ]) + '</div>')

    cmp_ = sec("Why packaged this way", "Compared with the usual options.",
        table(["", "Freelancer by the hour", "Software subscription", "Mic3 package"], [
            ("Price", "Open-ended, depends on hours", "Monthly licence, you do the setup", "Fixed, agreed before we start"),
            ("Process design", "Usually only the task you name", "Left to you", "Included"),
            ("Training your team", "Rarely", "Videos and help articles", "Included, live"),
            ("Proof", "Reviews", "Case studies from large firms", "Measured results: 2 to 3 days per proposal, 33% win rate"),
            ("If you want to stop", "Work stays in their account", "Data stuck in the tool", "You keep the documentation and the system"),
        ]) + '<p style="margin-top:14px;font-size:14px;color:#5b4f47">Comparison describes common patterns, not any named provider.</p>')

    faq = [
     ("How much does business automation cost?", "A Mic3 workflow audit starts from USD 200 (KES 25,000). Builds start from USD 800 (KES 100,000) and are quoted at a fixed price after the audit. The Kenya starter is KES 60,000 for one automated step."),
     ("Are these final prices?", "They are starting prices. The final fixed price is confirmed in a signed scope document before any work begins."),
     ("What does the audit fee get credited against?", "If you sign a build with Mic3 within 30 days of receiving the audit report, the audit fee is deducted from the build price."),
     ("How do payments work?", "50% deposit before work starts and 50% on final sign-off. Monthly support is billed monthly."),
     ("How much does the RFP Response System cost?", "It is quoted at a fixed price after a workflow audit, because it depends on how many bids you run and how your team works. A free RFP Match Brief shows what the system finds for your firm before you spend anything."),
     ("Do you charge by the hour?", "No. Every package has a fixed scope, price and timeline."),
     ("Can I pay in Kenyan shillings?", "Yes. Prices are given in both US dollars and Kenyan shillings."),
    ]
    page("pricing.html", "/pricing", "Pricing: Automation and RFP Response Packages | Mic3 Solution Group",
        "Fixed-price automation and RFP response packages. Workflow audit from USD 200 (KES 25,000), builds from USD 800, Kenya starter KES 60,000.",
        "Pricing", "Clear packages. Fixed prices.", "Start with a small audit. Build only what is worth building.",
        "you know the price before we start, and you only commit to the next step. Most clients begin with a small audit that shows what is worth building. If you go ahead, the audit fee comes off the build, and your team is trained to run it.",
        ladder + pk + inc + cmp_, faq, "Not sure where to start?", "Book a workflow audit, or ask for a free RFP Match Brief first.", "/book-an-audit", "Book an audit",
        [("/services", "All services"), ("/rfp-demo", "Watch the RFP demo"), ("/case-study", "Case study")])

def strip_short():
    import re
    h = open("pricing.html").read()
    h = re.sub(r'<section><p class="lead" data-aiseo-short>.*?</p></section>', "", h, flags=re.S)
    open("pricing.html", "w").write(h)

if __name__ == "__main__":
    build()
    strip_short()
    print("pricing.html written")
