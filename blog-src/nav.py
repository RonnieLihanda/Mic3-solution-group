"""Single source of truth for the site header and its dropdown menus."""

def _menu(label, href, groups):
    out = '<div class="dd"><a href="%s">%s</a><div class="dd-menu">' % (href, label)
    for title, items in groups:
        if title:
            out += '<em>%s</em>' % title
        for h, name, desc in items:
            out += '<a href="%s"><b>%s</b><span>%s</span></a>' % (h, name, desc)
    return out + '</div></div>'

SERVICES = [(None, [
    ("/workflow-audit", "Workflow Audit and Team Training", "Find what costs you the most hours"),
    ("/client-intake", "Client Intake to Project Board", "One form sets up the whole project"),
    ("/lead-response", "Lead Response System", "Every enquiry answered within minutes"),
    ("/rfp-automation", "RFP and Proposal Automation", "Compliance matrix, answers, bid or no-bid"),
    ("/rfp-match", "RFP Match Brief", "Real open RFPs that fit your firm"),
    ("/monthly-support", "Monthly Support", "We watch it and keep improving it")])]

CASES = [("Workflow automation", [
            ("/case-study", "Tenders from weeks to days", "2 to 3 days per proposal, 33% win rate")]),
         ("RFP response", [
            ("/rfp-demo", "Watch the RFP system work", "A live walkthrough on a real open bid")])]

BLOG = [(None, [
    ("/blog/why-bids-fail-is-not-a-writing-problem", "Why most bids fail before anyone writes", "RFP and bids"),
    ("/blog/what-to-automate-first", "What should you automate first?", "Workflow automation"),
    ("/blog/do-you-need-an-operations-hire-or-a-system", "An operations hire, or a system?", "Operations"),
    ("/blog/lead-response-time", "Your leads are cooling", "Lead response"),
    ("/blog", "All articles", "Read the full blog")])]

RESOURCES = [("Free templates", [
            ("/compliance-matrix-template", "Compliance matrix template", "Free Excel file and guide"),
            ("/bid-no-bid-checklist", "Bid or no-bid checklist", "Free Excel scorecard")]),
         ("Compare", [
            ("/rfp-software-vs-mic3", "RFP software vs Mic3", "A tool, or a system built for you"),
            ("/chatgpt-for-rfps", "ChatGPT for RFPs", "What it can and cannot do")]),
         ("Learn", [
            ("/rfp-glossary", "RFP glossary", "Ten terms in plain English"),
            ("/rfp-demo", "RFP demo", "Watch the system on a real bid")])]

def header(prefix=""):
    return ('<header><a href="/"><img src="%sassets/logo-black.png" alt="Mic3 Solution Group"></a><nav>' % prefix +
        '<a href="/">Home</a>' + _menu("Services", "/services", SERVICES) +
        _menu("Case studies", "/case-studies", CASES) + _menu("Blog", "/blog", BLOG) + _menu("Resources", "/resources", RESOURCES) +
        '<a href="/pricing">Pricing</a><a href="/about">About</a><a href="/contact">Contact</a><a class="btn" href="/book-an-audit">Book an audit</a></nav></header>')
