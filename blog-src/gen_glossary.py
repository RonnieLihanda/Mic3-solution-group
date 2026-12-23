#!/usr/bin/env python3
"""Builds /rfp-glossary and ten 'what-is-...' term pages. Run after gen_resources.py."""
import sys
sys.path.insert(0, "blog-src")
import gen_services as g
from gen_resources import page, sec, cards

T = [
 dict(slug="what-is-an-rfp", name="RFP", full="Request for Proposal",
  short="An RFP, or request for proposal, is a document a buyer publishes to invite suppliers to propose how they would do a piece of work, and at what price. Proposals are scored against stated criteria, and the best overall offer wins, not always the cheapest.",
  why="An RFP is used when the buyer wants to compare approaches as well as price. That makes the quality of your response, and its compliance with every instruction, decide the result.",
  todo=[("Read it all once", "Instructions, requirements and evaluation criteria are often in different sections."), ("Build a compliance matrix", "List every requirement so nothing mandatory is missed."), ("Decide whether to bid", "Score fit and ability before you spend days writing.")],
  rel=["what-is-an-rfq", "what-is-an-rfi", "what-is-a-solicitation", "what-is-a-compliance-matrix"],
  faq=[("What does RFP stand for?", "RFP stands for request for proposal."), ("What is the difference between an RFP and an RFQ?", "An RFP asks for a proposed approach and price and is scored on several criteria. An RFQ asks mainly for a price on a well-defined need."), ("How long does an RFP response take?", "It depends on the size of the RFP and your preparation. With a ready answer library and a compliance matrix, a response takes far less time than starting from a blank page.")]),
 dict(slug="what-is-an-rfq", name="RFQ", full="Request for Quotation",
  short="An RFQ, or request for quotation, is a buyer's request for prices on goods or services that are already clearly defined. Because the need is specific, price often decides the award, and the response is usually shorter than an RFP.",
  why="RFQs are common for smaller purchases. They are quick to answer, so a firm with a clear process can respond to many of them, but one missed requirement or a late quote can still disqualify you.",
  todo=[("Check the specification", "Quote exactly what is asked, with the same quantities and terms."), ("Confirm the deadline and method", "Late or wrongly submitted quotes are often rejected."), ("Keep a quote template", "Reuse your standard terms so each RFQ takes minutes, not hours.")],
  rel=["what-is-an-rfp", "what-is-a-statement-of-work", "what-is-a-solicitation"],
  faq=[("What does RFQ stand for?", "RFQ stands for request for quotation."), ("Is an RFQ the same as an RFP?", "No. An RFQ focuses on price for a defined need. An RFP asks suppliers to propose an approach and is scored on more than price.")]),
 dict(slug="what-is-an-rfi", name="RFI", full="Request for Information",
  short="An RFI, or request for information, is a buyer's early step to learn what suppliers can offer. It does not lead directly to a contract, but a good answer can put you on the buyer's radar and shape the RFP that follows.",
  why="Many firms ignore RFIs because nothing is awarded. That is a missed chance: buyers often write the later RFP using what they learned, and suppliers who answered are known to them.",
  todo=[("Answer clearly and briefly", "Describe what you do and where you have done it before."), ("Point out what would help you compete", "Realistic timelines or clearer requirements can influence the RFP."), ("Note the contact and dates", "Follow up when the RFP is released.")],
  rel=["what-is-an-rfp", "what-is-a-solicitation"],
  faq=[("What does RFI stand for?", "RFI stands for request for information."), ("Should I respond to an RFI?", "Usually yes if the work fits you. It costs little and can help you be ready, and known, when the RFP appears.")]),
 dict(slug="what-is-a-solicitation", name="solicitation", full="Solicitation",
  short="A solicitation is the full package a buyer issues to ask for offers. It can be an RFP, an RFQ or another type, and it includes the instructions, requirements, evaluation criteria, forms and any later amendments.",
  why="Bids are lost because someone read only part of the package. Instructions to submit, the scope of work and the scoring rules are often in different places, and amendments can change them.",
  todo=[("Download every attachment", "Forms, price sheets and the scope of work are often separate files."), ("Track amendments", "A change to the deadline or a requirement can arrive after you start."), ("Put every requirement in a matrix", "One list for instructions, requirements and scoring.")],
  rel=["what-is-an-rfp", "what-is-an-rfq", "what-is-a-compliance-matrix", "what-is-a-statement-of-work"],
  faq=[("What is a solicitation in government contracting?", "It is the official document or package a government buyer issues to request offers, including its terms, requirements and how offers will be evaluated."), ("Do solicitations change after they are published?", "Yes. Buyers issue amendments that can change dates, requirements or questions and answers, so check regularly until the deadline.")]),
 dict(slug="what-is-a-compliance-matrix", name="compliance matrix", full="RFP compliance matrix",
  short="A compliance matrix is a table that lists every requirement in a solicitation, says where your proposal answers it, and tracks who owns it and whether it is done. It helps make sure nothing mandatory is missed.",
  why="A proposal can be well written and still be rejected as non-compliant. The matrix is the simplest defence, and it also shows early where you have gaps.",
  todo=[("Use a ready template", "Our free Excel compliance matrix template has statuses and a count of open mandatory items."), ("Give each row one owner", "Shared ownership means nobody checks."), ("Have someone else check it", "A reader who did not write the proposal catches what the writer cannot see.")],
  rel=["what-is-a-solicitation", "what-is-an-rfp", "what-is-a-bid-no-bid-decision"],
  faq=[("What is a compliance matrix in an RFP?", "It is a requirement-by-requirement table that maps the solicitation to your proposal and tracks progress."), ("Is there a free compliance matrix template?", "Yes. Mic3 offers a free Excel compliance matrix template with a worked example, with no sign-up.")], extra=("/compliance-matrix-template", "Get the free compliance matrix template")),
 dict(slug="what-is-a-bid-no-bid-decision", name="bid/no-bid decision", full="Bid or no-bid decision",
  short="A bid/no-bid decision is a structured choice, made before writing starts, about whether an RFP is worth responding to. It weighs fit, ability to meet requirements, relationships, time, price and value.",
  why="Every bid costs time you could spend on a better one. Firms that qualify opportunities first bid on fewer RFPs and tend to win a higher share.",
  todo=[("Ask knock-out questions first", "Eligibility, mandatory requirements and a realistic deadline."), ("Score the rest", "Weight the factors that matter most to you, then compare the total to a cut-off agreed in advance."), ("Record the decision", "Write down why, so you learn from wins and losses.")],
  rel=["what-is-an-rfp", "what-is-a-compliance-matrix", "what-is-past-performance"],
  faq=[("What is a go/no-go decision?", "It is another name for a bid/no-bid decision: the choice whether to pursue an opportunity."), ("Is there a free bid/no-bid checklist?", "Yes. Mic3 offers a free Excel bid/no-bid checklist with knock-out questions and a weighted score.")], extra=("/bid-no-bid-checklist", "Get the free bid/no-bid checklist")),
 dict(slug="what-is-an-rfp-answer-library", name="answer library", full="RFP answer library",
  short="An RFP answer library is an organised store of approved, reusable answers to questions that appear in many bids, such as company background, security, quality, staffing and insurance, each with an owner and a review date.",
  why="Most RFP questions repeat. A maintained library turns days of searching old proposals into a short edit, and keeps your facts consistent across every bid.",
  todo=[("Start with your last three bids", "Pull out the answers you reused or rewrote."), ("Give each answer an owner and a review date", "Old facts in a new bid cause errors."), ("Keep it simple first", "A well-organised folder or sheet beats an unused platform.")],
  rel=["what-is-a-compliance-matrix", "what-is-past-performance", "what-is-an-rfp"],
  faq=[("What is a content library in proposal management?", "It is another name for an answer library: a store of approved content used to build proposals faster."), ("Do I need software for an answer library?", "No. Many small firms begin with an organised set of files or a spreadsheet and add a tool only when volume demands it.")]),
 dict(slug="what-is-past-performance", name="past performance", full="Past performance",
  short="Past performance is the evidence of similar work you have done, usually shown as short project descriptions and references. Buyers use it to judge whether you can deliver what the RFP asks for.",
  why="For many RFPs, past performance is scored as heavily as the technical approach. Firms with strong work but weak write-ups lose to firms that present their evidence clearly.",
  todo=[("Pick the closest matches", "Choose projects similar in scope, size and type of buyer."), ("Check the rules", "The solicitation says how recent the work must be and how many references are needed."), ("Warn your references", "Confirm contacts are current and ready to answer.")],
  rel=["what-is-an-rfp", "what-is-an-rfp-answer-library", "what-is-a-bid-no-bid-decision"],
  faq=[("What is past performance in an RFP?", "It is evidence of relevant work you have completed, with references, that shows you can do the job."), ("What if I have no past performance?", "Use related work, the experience of your team and any subcontractor or partner experience, and be clear about how each applies. Check whether the buyer allows it.")]),
 dict(slug="what-is-a-set-aside", name="set-aside", full="Contract set-aside",
  short="A set-aside is a contract reserved for a particular group of businesses, such as small businesses. In US federal contracting there are programmes for categories like small business, 8(a), HUBZone, service-disabled veteran-owned and women-owned small businesses.",
  why="A set-aside shrinks the field to firms like yours, which can raise your chances. It also has eligibility rules, so check them before you invest in a bid.",
  todo=[("Check eligibility early", "Size standard, registration and certification are knock-out questions."), ("Read the solicitation", "It states which set-aside applies."), ("Plan the next bid", "A first win on a set-aside is easier to repeat with a ready process.")],
  rel=["what-is-a-solicitation", "what-is-a-bid-no-bid-decision", "what-is-an-rfp"],
  faq=[("What is a small business set-aside?", "It is a contract reserved for businesses that meet the small business size standard for the work."), ("How do I know if I qualify?", "The solicitation states the programme and the size standard. Check your registration and certifications against it, and ask the buyer or a local procurement assistance centre if unsure.")]),
 dict(slug="what-is-a-statement-of-work", name="statement of work", full="Statement of work (SOW)",
  short="A statement of work, or SOW, is the part of a solicitation that describes the work to be done: tasks, deliverables, standards and timeline. Some buyers call it a performance work statement or a scope of work.",
  why="The SOW tells you what you are promising. Every task in it becomes an obligation, so each one belongs in your compliance matrix and your pricing.",
  todo=[("Break it into tasks", "One row per task or deliverable in your matrix."), ("Flag anything unclear", "Submit questions before the buyer's question deadline."), ("Price from the SOW", "Cost each task so the price matches the promise.")],
  rel=["what-is-a-solicitation", "what-is-a-compliance-matrix", "what-is-an-rfq"],
  faq=[("What is the difference between a SOW and a PWS?", "A SOW describes the tasks to be done. A performance work statement focuses on the results the buyer wants and leaves the method to the supplier."), ("Where is the SOW in an RFP?", "It may be a section of the RFP or a separate attachment, so check every file in the solicitation.")]),
]
def art(n):
    if n == "past performance": return n
    return ("an " if n[0].lower() in "aeiou" or n in ("RFP", "RFQ", "RFI") else "a ") + n

BY = {t["slug"]: t for t in T}

def build():
    for t in T:
        rel = [("/" + r, "What is " + BY[r]["full"].lower().replace("rfp compliance matrix", "a compliance matrix") if False else BY[r]["full"]) for r in t["rel"]]
        links = rel + [("/rfp-glossary", "RFP glossary")]
        s = sec("Why it matters", "Why it matters.", '<p class="lead">%s</p>' % t["why"])
        s += sec("What to do", "What to do with it.", '<div class="grid">' + cards(t["todo"]) + '</div>', ' class="full"')
        extra = t.get("extra")
        cta_link, cta_label = (extra if extra else ("/rfp-demo", "Watch the RFP demo"))
        hero = '<a class="btn copper" href="%s">%s</a>' % (cta_link, cta_label) if extra else ""
        page(t["slug"] + ".html", "/" + t["slug"],
            ("What Is Past Performance? Explained | Mic3 Solution Group" if t["slug"] == "what-is-past-performance" else "What Is %s? %s Explained | Mic3 Solution Group" % (art(t["name"]), t["full"])),
            (t["short"].split(". ")[0] + ".") if len(t["short"].split(". ")[0]) < 158 else t["full"] + " explained in plain English: what it means, why it matters in a bid, and what to do about it.",
            "RFP glossary", "What is %s?" % art(t["name"]), t["full"] + ", explained for small firms that bid.",
            t["short"], s, t["faq"], "Want the process built for you?", "We build a custom system around how you bid, and train your team to run it.", "/rfp-automation", "See RFP and Proposal Automation", links, hero)
    grid = cards([(t["full"], '%s <a href="/%s">Read more</a>' % (t["short"].split(". ")[0] + ".", t["slug"])) for t in T])
    s = sec("Ten terms", "The words bids are written in.", '<div class="grid">' + grid + '</div>')
    faq = [("What are the most important RFP terms?", "The core terms are RFP, RFQ, RFI, solicitation, statement of work, compliance matrix, bid/no-bid decision, past performance, set-aside and answer library."),
           ("Is this glossary only for US government bids?", "Most terms apply to any tender or bid. A few, such as set-asides, describe US federal programmes and are marked as such.")]
    page("rfp-glossary.html", "/rfp-glossary", "RFP Glossary: Plain-English Definitions for Bidders | Mic3 Solution Group",
        "Plain-English definitions of RFP, RFQ, RFI, solicitation, compliance matrix, bid/no-bid, past performance, set-aside and more.",
        "Glossary", "RFP glossary.", "Plain-English definitions for firms that bid.",
        "This glossary defines ten terms that bidders meet in every RFP, from RFP, RFQ and RFI to compliance matrix, past performance and set-aside, with practical steps for each.",
        s, faq, "Want the process built for you?", "We build a custom system around how you bid, and train your team to run it.", "/rfp-automation", "See RFP and Proposal Automation",
        [("/compliance-matrix-template", "Free compliance matrix template"), ("/bid-no-bid-checklist", "Bid/no-bid checklist"), ("/rfp-demo", "Watch the RFP demo")])

def build_resources():
    sub = lambda items: '<div class="grid">' + cards(items) + '</div>'
    def lk(path, label, txt): return (label, '%s <a href="%s">Open</a>' % (txt, path))
    s = sec("Free templates", "Download and use today.", sub([lk("/compliance-matrix-template", "Compliance matrix template", "A free Excel file, a six-step guide and a worked example."), lk("/bid-no-bid-checklist", "Bid or no-bid checklist", "A free Excel scorecard with knock-out questions and a weighted score.")]))
    s += sec("Compare", "Tool, chatbot or system?", sub([lk("/rfp-software-vs-mic3", "RFP software vs Mic3", "A plain comparison for firms without a proposal team."), lk("/chatgpt-for-rfps", "ChatGPT for RFPs", "What it does well, where it fails, and what to build around it.")]), ' class="full"')
    s += sec("Learn", "Plain-English guides.", sub([lk("/rfp-glossary", "RFP glossary", "Ten terms every bidder meets, with practical steps."), lk("/rfp-demo", "RFP demo", "Watch each step run on a real open RFP."), lk("/blog/why-bids-fail-is-not-a-writing-problem", "Why bids fail", "Most bids are lost before anyone writes.")]))
    faq = [("Are the resources free?", "Yes. The templates are free Excel files with no sign-up."), ("Who are these resources for?", "Small contractors, consultancies and other firms that respond to RFPs and RFQs without a dedicated proposal team.")]
    page("resources.html", "/resources", "Free RFP Resources: Templates, Guides and Comparisons | Mic3 Solution Group",
        "Free RFP resources for small firms: a compliance matrix template, a bid/no-bid checklist, a glossary and comparisons.",
        "Resources", "Free RFP resources.", "Templates, guides and comparisons for firms that bid.",
        "Mic3 offers free RFP resources for small firms: a compliance matrix template, a bid/no-bid checklist, a plain-English glossary and two comparisons. All downloads are free with no sign-up.",
        s, faq, "Want it built into every bid?", "We build a custom system around how you bid, and train your team to run it.", "/rfp-automation", "See RFP and Proposal Automation",
        [("/rfp-match", "Free RFP Match Brief"), ("/blog", "Blog")])

if __name__ == "__main__":
    build(); build_resources(); print("ok", len(T) + 1)
