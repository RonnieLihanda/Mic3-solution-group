#!/usr/bin/env python3
"""One-off: shift posts dated 21 Dec or later by one day, then insert the Why Bids Fail post on 21 Dec."""
import re, datetime, json, os

p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "posts_extra.py")
s = open(p, encoding="utf-8").read()
if "why-bids-fail-is-not-a-writing-problem" in s:
    raise SystemExit("already inserted")

def bump(m):
    d = datetime.date.fromisoformat(m.group(1))
    if d >= datetime.date(2026, 12, 21):
        d += datetime.timedelta(days=1)
    return '"date": "%s"' % d.isoformat()

s = re.sub(r'"date": "(\d{4}-\d{2}-\d{2})"', bump, s)

body = [
 "Ask a company why it lost or missed a bid and you will hear about the writing: not enough time, not enough writers. Look closer and the real cause is usually earlier. The information the bid needed was not where the team could find it.",
 "In many firms, management holds the facts: registrations, past projects, key staff, pricing limits, whether to bid at all. The bid team holds the pen. When the two do not talk clearly, the team waits, guesses, or works on a bid the company should never have chased.",
 "The pattern repeats. A firm that wants to enter a new market bids on everything it sees. Nobody checks the requirements on day one. Mandatory forms surface on the last day. A requirement is missed and the bid is rejected, however good the writing.",
 "Fix it in three parts. First, a go/no-go checklist, so you only bid on work you can win and deliver. Second, a requirements checklist for every bid, with an owner and a status against each line. Third, one company data sheet that management keeps current, so the team never has to ask for the basics.",
 "Then set the communication rules. Every request to management has a name and a due date. The internal deadline sits two days before the real one. Someone other than the main writer knows how the process works.",
 "None of this needs new software. It needs agreement on who supplies what, and when.",
]
entry = '{\n"slug": "why-bids-fail-is-not-a-writing-problem",\n"date": "2026-12-21",\n"title": "Why most bids fail before anyone starts writing",\n"desc": "Missed requirements and missed deadlines usually trace back to one thing: information that never reached the bid team. How to fix the flow.",\n"body": %s,\n"close": "If your bids run on one person\'s memory, a workflow audit is a good first step. We have helped teams cut proposals from weeks to days with exactly this kind of system.",\n},\n' % json.dumps(body, ensure_ascii=False)

i = s.index("EXTRA = [") + len("EXTRA = [\n")
s = s[:i] + entry + s[i:]
open(p, "w", encoding="utf-8").write(s)
print("inserted; dates:", sorted(set(re.findall(r'"date": "([\d-]+)"', s)))[-12:])
