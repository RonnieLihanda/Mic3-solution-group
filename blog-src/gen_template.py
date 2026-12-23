#!/usr/bin/env python3
"""Builds compliance-matrix-template.html and compliance-matrix-template.xlsx.
Run from the site folder with the tools venv python (needs openpyxl), after apply_nav.py."""
import sys, html
sys.path.insert(0, "blog-src")
import gen_services as g
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule

COLS = ["Req ID", "Solicitation section", "Requirement (copy the exact words)", "Type", "Where we answer it", "Owner", "Status", "Evidence or attachment", "Due (internal)", "Reviewer notes"]
WIDTH = [8, 14, 52, 13, 20, 16, 16, 24, 14, 30]
EXAMPLE = [
 ("R-01", "L.2", "Proposal must not exceed 20 pages, 11 point font, 1 inch margins.", "Instruction", "Whole proposal", "Bid lead", "Open", "", "", ""),
 ("R-02", "L.3", "Submit through the buyer portal by 2:00 pm local time on the due date.", "Instruction", "Submission", "Bid lead", "Open", "", "", "Test the portal login early"),
 ("R-03", "C.3.1", "Contractor shall respond to emergency calls within 2 hours, 24 hours a day.", "Mandatory", "Technical approach 2.1", "Operations manager", "Drafted", "On-call rota", "", ""),
 ("R-04", "C.4.2", "Staff must hold current state licences for the work performed.", "Mandatory", "Staffing 3.2", "HR", "Evidence needed", "Licence copies", "", "Two licences expire before award"),
 ("R-05", "C.5.1", "Submit a quality control plan describing inspection and corrective action.", "Mandatory", "Technical approach 2.3", "Operations manager", "Open", "", "", ""),
 ("R-06", "M.2", "Provide three past performance references from the last three years.", "Mandatory", "Past performance 4", "Owner", "Drafted", "Reference letters", "", "Confirm contacts still valid"),
 ("R-07", "H.4", "Provide a certificate of insurance of at least 1,000,000 in liability cover.", "Mandatory", "Attachment B", "Finance", "Complete", "Certificate PDF", "", ""),
 ("R-08", "M.3", "Preference will be given to offerors that use local subcontractors.", "Desired", "Staffing 3.4", "Owner", "Open", "", "", "Worth points, not required"),
 ("R-09", "K", "Complete and sign all representations and certifications.", "Instruction", "Forms", "Bid lead", "Complete", "Signed forms", "", ""),
 ("R-10", "B", "Submit pricing on the buyer's price form, in the format provided.", "Mandatory", "Price volume", "Finance", "Open", "", "", ""),
]
HOW = [
 "HOW TO USE THIS TEMPLATE (free from Mic3 Solution Group, mic3solutionsgroup.com)",
 "",
 "1. Read the whole solicitation once. Find the sections that tell you what to do (instructions), what to deliver (the work), and how you will be scored (evaluation).",
 "2. On the Matrix sheet, add one row per requirement. Copy the exact words. Do not paraphrase.",
 "3. Mark each row Mandatory, Desired or Instruction. Anything with shall, must or will be rejected if is Mandatory.",
 "4. Say where in your proposal each requirement is answered, and give every row one owner.",
 "5. Update the Status column as you go. The summary at the top counts the rows for you.",
 "6. Before you submit, filter Status. Every Mandatory row should say Complete. Have one person who did not write the proposal check this.",
 "",
 "The Example sheet is a filled-in matrix for an invented facilities contract, so you can see how it looks. It is not a real solicitation.",
 "Tip: a missed Mandatory requirement can make a strong proposal non-compliant. The matrix exists to stop that.",
]

def build_xlsx():
    wb = Workbook()
    ink = "1C1C1C"
    copper = "BD9479"
    cream = PatternFill("solid", fgColor="F8F7F4")
    thin = Side(style="thin", color="D9D4CE")
    def sheet(ws, rows, blank_rows):
        ws["A1"] = "RFP Compliance Matrix"
        ws["A1"].font = Font(bold=True, size=18, color=copper)
        for rr in range(1, 7):
            for cc in range(1, 11):
                ws.cell(row=rr, column=cc).fill = cream
        ws.sheet_properties.tabColor = copper
        ws["A5"] = "Mic3 Solution Group | mic3solutionsgroup.com"
        ws["A5"].font = Font(italic=True, size=9, color="5B4F47")
        ws["A2"] = "Solicitation:"
        ws["A3"] = "Due date and time:"
        ws["A2"].font = Font(bold=True)
        ws["A3"].font = Font(bold=True)
        ws["F2"] = "Mandatory rows:"
        ws["G2"] = '=COUNTIF(D8:D500,"Mandatory")'
        ws["F3"] = "Mandatory complete:"
        ws["G3"] = '=COUNTIFS(D8:D500,"Mandatory",G8:G500,"Complete")'
        ws["F4"] = "Mandatory still open:"
        ws["G4"] = "=G2-G3"
        for c in ("F2", "F3", "F4"):
            ws[c].font = Font(bold=True)
        ws["G4"].font = Font(bold=True, color="B00020")
        hr = 7
        for i, (c, w) in enumerate(zip(COLS, WIDTH), 1):
            cell = ws.cell(row=hr, column=i, value=c)
            cell.font = Font(bold=True, color="FFFFFF")
            cell.fill = PatternFill("solid", fgColor=ink)
            cell.border = Border(bottom=Side(style="medium", color=copper))
            cell.alignment = Alignment(wrap_text=True, vertical="center")
            ws.column_dimensions[cell.column_letter].width = w
        ws.row_dimensions[hr].height = 32
        for r, row in enumerate(rows, hr + 1):
            for c, v in enumerate(row, 1):
                cell = ws.cell(row=r, column=c, value=v)
                cell.alignment = Alignment(wrap_text=True, vertical="top")
                cell.border = Border(bottom=thin)
        last = hr + len(rows) + blank_rows
        for r in range(hr + len(rows) + 1, last + 1):
            for c in range(1, len(COLS) + 1):
                cell = ws.cell(row=r, column=c)
                cell.border = Border(bottom=thin)
                cell.alignment = Alignment(wrap_text=True, vertical="top")
        dv1 = DataValidation(type="list", formula1='"Mandatory,Desired,Instruction"', allow_blank=True)
        dv2 = DataValidation(type="list", formula1='"Open,Drafted,Evidence needed,In review,Complete"', allow_blank=True)
        ws.add_data_validation(dv1)
        ws.add_data_validation(dv2)
        dv1.add("D8:D500")
        dv2.add("G8:G500")
        rng = "A8:J500"
        ws.conditional_formatting.add(rng, FormulaRule(formula=['$G8="Complete"'], fill=PatternFill("solid", bgColor="DDEFD9")))
        ws.conditional_formatting.add(rng, FormulaRule(formula=['AND($D8="Mandatory",$G8<>"Complete",$G8<>"")'], fill=PatternFill("solid", bgColor="FBE9D7")))
        ws.freeze_panes = "A8"
    ws = wb.active
    ws.title = "Matrix"
    sheet(ws, [], 60)
    ex = wb.create_sheet("Example")
    sheet(ex, EXAMPLE, 20)
    ex["B2"] = "Invented example: facilities maintenance services"
    ex["B3"] = "Example only"
    h = wb.create_sheet("How to use", 0)
    h.column_dimensions["A"].width = 120
    for i, t in enumerate(HOW, 1):
        h.cell(row=i, column=1, value=t).alignment = Alignment(wrap_text=True, vertical="top")
    h["A1"].font = Font(bold=True, size=14, color=copper)
    h.sheet_properties.tabColor = copper
    wb.save("compliance-matrix-template.xlsx")

STEPS = [
 ("Read the whole solicitation once.", "Sort what you find into three kinds: instructions (how to submit), requirements (what you must deliver) and evaluation criteria (how you will be scored). Most firms miss items because they only read the statement of work."),
 ("List every requirement as its own row.", "Copy the exact wording and note the section number. Do not paraphrase. A sentence with two requirements becomes two rows."),
 ("Mark each one Mandatory, Desired or Instruction.", "Words like shall, must and will be rejected if mean Mandatory. Words like preferred or will be given credit mean Desired."),
 ("Say where you will answer it.", "Write the proposal section next to each requirement. If a row has no home, you have found a gap early."),
 ("Give every row one owner and a status.", "One name per row. Statuses like Open, Drafted, Evidence needed, In review and Complete make the matrix a live tracker, not a one-off list."),
 ("Check it before you submit.", "Filter for Mandatory rows that are not Complete. Ask someone who did not write the proposal to walk the matrix against the final document."),
]
EX_ROWS = EXAMPLE[:6]
FAQ = [
 ("What is an RFP compliance matrix?", "An RFP compliance matrix is a table that lists every requirement in a solicitation, says where your proposal answers it, and tracks who owns it and whether it is done. It helps make sure nothing mandatory is missed before you submit."),
 ("Is the template really free?", "Yes. It is a free Excel file with no sign-up. You can use it on any RFP, RFQ or tender."),
 ("What should a compliance matrix include?", "At minimum: a requirement number, the solicitation section, the exact requirement, whether it is mandatory, where you answer it, an owner and a status. Evidence or attachments and reviewer notes help on larger bids."),
 ("Who should build the matrix?", "The bid lead builds it, and each requirement gets one owner. Someone who did not write the proposal should check it against the final document before submission."),
 ("Can AI build a compliance matrix?", "AI can pull requirements out of a solicitation and draft the first version quickly, but a person should check every mandatory row. Mic3 builds systems that do this around your own bid process."),
 ("What is the difference between a compliance matrix and a bid or no-bid checklist?", "The bid or no-bid checklist decides whether to bid at all. The compliance matrix is what you use after you decide to bid, to make sure the response meets every requirement."),
]

def build_page():
    title = "Free RFP Compliance Matrix Template (Excel) and Guide | Mic3 Solution Group"
    desc = "A free RFP compliance matrix template in Excel, a six-step guide to building one, and a worked example. For small firms that respond to RFPs and RFQs."
    h = g.head(title, desc, "/compliance-matrix-template", g.faq_schema(FAQ))
    steps = "".join('<div class="card reveal"><div class="num">0%d</div><h3>%s</h3><p>%s</p></div>' % (i + 1, a, b) for i, (a, b) in enumerate(STEPS))
    th = 'style="text-align:left;padding:10px 12px;background:#1c1c1c;color:#fff;font-size:14px"'
    td = 'style="text-align:left;padding:10px 12px;border-bottom:1px solid #e5e1dc;font-size:14px;vertical-align:top"'
    rows = "".join("<tr>%s</tr>" % "".join("<td %s>%s</td>" % (td, html.escape(c)) for c in r[:7]) for r in EX_ROWS)
    heads = "".join("<th %s>%s</th>" % (th, c) for c in ("ID", "Section", "Requirement", "Type", "Where we answer it", "Owner", "Status"))
    table = '<div style="overflow-x:auto;margin-top:30px"><table style="border-collapse:collapse;width:100%%;min-width:760px"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (heads, rows)
    faq = "".join("<details><summary>%s</summary><p>%s</p></details>" % (q, a) for q, a in FAQ)
    dl = '<a class="btn copper" href="/compliance-matrix-template.xlsx" download>Download the Excel template</a>'
    body = (h + g.HEADER +
     '<section class="hero"><p class="eyebrow">Free template</p><h1>RFP compliance matrix template.</h1>'
     '<p class="sub">A free Excel template and a six-step guide, so no mandatory requirement gets missed before you submit.</p>' + dl + '</section>'
     '<section><p class="lead" data-aiseo-short><strong>In short:</strong> An RFP compliance matrix is a table that lists every requirement in a solicitation, where your proposal answers it, who owns it and whether it is done. '
     'It stops good proposals being rejected for a missed requirement. This page gives you a free Excel template and a worked example.</p></section>'
     '<section class="full"><div><p class="eyebrow">The guide</p><h2 class="reveal">How to build one in six steps.</h2><div class="grid">%s</div></div></section>' % steps +
     '<section><p class="eyebrow">Worked example</p><h2 class="reveal">What it looks like filled in.</h2>'
     '<p class="lead">An invented facilities contract, six of its ten rows. The full example is on the second sheet of the template. It is an illustration, not a real solicitation.</p>' + table + '</section>'
     '<section class="center"><p class="eyebrow">Get the file</p><h2 class="reveal">Free. No sign-up.</h2>'
     '<p class="lead">The workbook has a how-to sheet, a blank matrix with status dropdowns and a count of mandatory rows still open, and the filled example.</p>' + dl + '</section>'
     '<section><h2 class="reveal">Questions.</h2><div class="faq reveal" style="margin-top:34px">%s</div></section>' % faq +
     '<section class="center"><p class="eyebrow">Next</p><h2 class="reveal">Decide first, then respond.</h2>'
     '<p class="lead">Not sure a bid is worth your time? Read why most bids fail before anyone writes, or see the whole system run on a real open RFP.</p>'
     '<div class="otherlinks"><a href="/blog/why-bids-fail-is-not-a-writing-problem">Why bids fail</a><a href="/rfp-demo">Watch the RFP demo</a><a href="/rfp-match">Get a free RFP Match Brief</a></div></section>'
     '<section class="cta"><h2 class="reveal">Want this running on every bid?</h2><p class="lead">We build a custom system around your RFP process: it finds, scores and drafts, and works alongside your team.</p>'
     '<a class="btn copper" href="/rfp-automation">See RFP and Proposal Automation</a></section>' + g.FOOTER + g.SCRIPT + "</body></html>")
    open("compliance-matrix-template.html", "w").write(body)

if __name__ == "__main__":
    build_xlsx()
    build_page()
    print("ok")
