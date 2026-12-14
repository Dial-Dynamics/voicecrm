"""Check a crm.md file against VoiceCRM format v1 and print debrief counts.

Usage: python3 check_crm.py path/to/crm.md [--since YYYY-MM-DD] [--until YYYY-MM-DD]

Not part of the plugin. A tool for testing what the skill wrote.
"""
import re, sys, datetime as dt
from collections import Counter

STATUS = {"New", "Attempting", "Connected", "Interested", "Meeting booked", "Proposal", "Won", "Lost", "Nurture", "Not a fit", "Gatekeeper", "Opportunity"}
TYPE = {"Cold call", "Follow-up call", "Voicemail", "Email", "Drop-in visit", "Letter", "Meeting", "Event", "Text", "LinkedIn",
        "Referral", "Other", "Unknown"}
OUTCOME = {"No answer", "Voicemail", "Gatekeeper block", "Hung up", "Not interested", "Call back later", "Send info",
           "Interested", "Meeting booked", "Deal progressed", "Won", "Lost", "Other", "Unknown"}
STAGES = ["No contact", "Gatekeeper", "Opener", "Discovery", "Pitch", "Ask", "Booked"]
OBJ = {"Send me an email", "Not interested", "No time", "Already have someone", "Price", "Not the decision maker",
       "Call back later", "Timing", "Trust", "Other"}
HEADER = "| Contact | Company | Role | Phone | Email | Status | Next step | Follow-up | Last touch |"
CALLS = {"Cold call", "Follow-up call", "Voicemail"}


def date(s):
    return dt.date.fromisoformat(s)


def main():
    args = sys.argv[1:]
    path = args[0]
    since = until = None
    if "--since" in args:
        since = date(args[args.index("--since") + 1])
    if "--until" in args:
        until = date(args[args.index("--until") + 1])
    text = open(path, encoding="utf-8").read()
    errs = []

    if "## Contacts" not in text or "## Log" not in text:
        errs.append("missing ## Contacts or ## Log heading")
    contacts_part, _, log_part = text.partition("## Log")

    # Contacts table
    lines = [l for l in contacts_part.splitlines() if l.startswith("|")]
    if not lines or lines[0].strip() != HEADER:
        errs.append("contacts table header changed")
    contacts = {}
    for l in lines[2:]:
        cells = [c.strip() for c in re.split(r"(?<!\\)\|", l)[1:-1]]
        if len(cells) != 9:
            errs.append(f"contact row has {len(cells)} cells: {l}")
            continue
        name, co, _, _, _, status, _, fu, last = cells
        if status and status not in STATUS:
            errs.append(f"{name}: unknown status '{status}'")
        for label, v in (("Follow-up", fu), ("Last touch", last)):
            if v:
                try:
                    date(v)
                except ValueError:
                    errs.append(f"{name}: bad {label} date '{v}'")
        key = (name.lower(), co.lower())
        if key in contacts:
            errs.append(f"duplicate contact row: {name}, {co}")
        contacts[key] = cells

    # Log entries
    entries = []
    for block in re.split(r"\n(?=### )", log_part):
        if not block.startswith("### "):
            continue
        head, *body = block.strip().splitlines()
        m = re.match(r"### (L-\d{4}) · (\d{4}-\d{2}-\d{2}) · (.+?) · (.+)$", head)
        if not m:
            errs.append(f"bad entry heading: {head}")
            continue
        e = {"id": m[1], "date": date(m[2]), "contact": m[3], "company": m[4]}
        for b in body:
            fm = re.match(r"- (\w[\w -]*): (.*)$", b)
            if fm:
                e[fm[1]] = fm[2]
        for f, allowed in (("Type", TYPE), ("Outcome", OUTCOME)):
            if e.get(f) not in allowed:
                errs.append(f"{e['id']}: {f} '{e.get(f)}' not allowed")
        if e.get("Reached") not in STAGES + ["Unknown"]:
            errs.append(f"{e['id']}: Reached '{e.get('Reached')}' not allowed")
        for o in filter(None, (x.strip() for x in e.get("Objections", "").split(";"))):
            cat = o.split(" (")[0].split(' "')[0].strip()
            if cat not in OBJ:
                errs.append(f"{e['id']}: unknown objection category '{cat}'")
        if (e["contact"].lower(), e["company"].lower()) not in contacts:
            errs.append(f"{e['id']}: {e['contact']} / {e['company']} has no contact row")
        entries.append(e)

    ids = [int(e["id"][2:]) for e in entries]
    if ids != list(range(1, len(ids) + 1)):
        errs.append(f"IDs not sequential from L-0001: {[e['id'] for e in entries]}")

    # Last touch should equal latest entry date per contact
    latest = {}
    for e in entries:
        k = (e["contact"].lower(), e["company"].lower())
        latest[k] = max(latest.get(k, e["date"]), e["date"])
    for k, cells in contacts.items():
        if k in latest and cells[8] and date(cells[8]) != latest[k]:
            errs.append(f"{cells[0]}: Last touch {cells[8]} but latest entry {latest[k]}")

    print(f"{len(contacts)} contacts, {len(entries)} log entries")
    print("FORMAT OK" if not errs else "FORMAT PROBLEMS:\n  " + "\n  ".join(errs))

    # Debrief counts
    period = [e for e in entries if (not since or e["date"] >= since) and (not until or e["date"] <= until)]
    calls = [e for e in period if e.get("Type") in CALLS]
    stage = lambda e: STAGES.index(e["Reached"]) if e.get("Reached") in STAGES else -1
    connects = [e for e in calls if stage(e) >= 2]
    convos = [e for e in calls if stage(e) >= 3]
    meetings = [e for e in period if e.get("Outcome") == "Meeting booked"]
    visits = [e for e in period if e.get("Type") == "Drop-in visit"]
    pct = lambda a, b: f"{a} of {b}, {round(100 * a / b)}%" if b else f"{a} of 0"
    print(f"\nDebrief ({since or 'start'} to {until or 'end'}):")
    print(f"  touches {len(period)}, calls {len(calls)}, connects {len(connects)}, conversations {len(convos)}, meetings {len(meetings)}, visits {len(visits)}")
    print(f"  connect rate {pct(len(connects), len(calls))}; meetings per connect {pct(len(meetings), len(connects))}")
    print("  ended at:", dict(Counter(e.get("Reached") for e in calls)))
    oc = Counter()
    for e in period:
        for o in filter(None, (x.strip() for x in e.get("Objections", "").split(";"))):
            oc[o.split(" (")[0].split(' "')[0].strip()] += 1
    print("  objections:", dict(oc))
    sys.exit(1 if errs else 0)


if __name__ == "__main__":
    main()
