# CRM file format (v1)

The file may begin with an optional `## Settings` section of `- Key: value` lines holding the user's standing preferences, for example:

```
## Settings
- Default follow-up: 4 months
- Weekly goal: 100 unique people
- Week starts: Monday
```

`Weekly goal` and `Week starts` are used by the stats dashboard. `Won` means the contact became a client; `Opportunity` and `Proposal` mean a live deal.

After that, the file has two sections. **Contacts** is a table with one row per person, updated in place. **Log** is an append-only list with one entry per interaction, newest at the bottom.

## Contacts table

```
## Contacts

| Contact | Company | Role | Phone | Email | Status | Next step | Follow-up | Last touch |
|---|---|---|---|---|---|---|---|---|
| John Smith | Acme Corp | Ops Manager | | | Meeting booked | Send deck before meeting | 2026-12-16 | 2026-12-13 |
```

- **Contact**: full name as the user said it. First name only is fine if that is all you have.
- **Company**: as the user said it. Keep one spelling per company across the file.
- **Status**: one of the values below. Use the user's own word if they consistently use another.
- **Next step**: the single next action, a few words.
- **Follow-up**: YYYY-MM-DD, or blank.
- **Last touch**: date of the most recent log entry for this contact.
- Escape a `|` inside a cell as `\|`. Keep each row on one line.

Status values: `New`, `Attempting`, `Connected`, `Interested`, `Meeting booked`, `Opportunity`, `Proposal`, `Won`, `Lost`, `Nurture`, `Not a fit`, `Gatekeeper`.

Use `Gatekeeper` for receptionists, assistants and colleagues you keep only so you can mention them later. They never appear in follow-up or lost-track lists.

## Log entries

```
### L-0007 · 2026-12-13 · John Smith · Acme Corp
- Type: Cold call
- Outcome: Meeting booked
- Reached: Booked
- Objections: Send me an email ("just send me something")
- Interest: Consulting services
- Budget: ~$15,000
- Notes: Expanding to a second office in Q2. Wants case studies.
- Next step: Send deck before meeting
- Follow-up: 2026-12-16
```

A visit, with the fields that in-person touches add:

```
### L-0008 · 2026-12-13 · Tom Reyes · Northwind
- Type: Letter
- Outcome: Other
- Reached: Gatekeeper
- Location: 500 Centre St S, 12th floor
- People: Jenny (reception, unsure of name) received the letter; Tom Reyes (facilities manager) makes the real estate decisions
- Observations: About half the desks empty midday. Boxes stacked by the boardroom.
- Notes: Letter addressed to Tom left with reception. Jenny mentioned they might consolidate floors next year.
- Next step: Call Tom, then email; mention Jenny
- Follow-up: 2026-12-15
```

Leave out any line whose value is blank, except Type, Outcome and Reached, which every entry has (use `Unknown` if the user gave no hint).

- **Location**: address, building, floor or suite, as the user said it.
- **People**: everyone the user spoke to or heard about on this touch, with their role and what they did or said.
- **Observations**: what the user saw, kept separate from what people said.
- **Next step**: the action, including the method: `Call`, `Email`, `Call, then email`, `Visit`, and anything to mention.
- Mark anything the user was unsure of with `(unsure)` right after it.

**Type**: `Cold call`, `Follow-up call`, `Voicemail`, `Email`, `Drop-in visit`, `Letter`, `Meeting`, `Event`, `Text`, `LinkedIn`, `Referral`, `Other`. Use `Letter` whenever a letter or package was delivered, by hand on a building walk or by mail; record the visit details (Location, People, Observations) on the same entry. Use `Drop-in visit` for an in-person stop where nothing was left.

**Outcome**: `No answer`, `Voicemail`, `Gatekeeper block`, `Hung up`, `Not interested`, `Call back later`, `Send info`, `Interested`, `Meeting booked`, `Deal progressed`, `Won`, `Lost`, `Other`.

**Reached**, the furthest stage the conversation got to:

1. `No contact`: no answer, voicemail, bounced
2. `Gatekeeper`: spoke to someone other than the target
3. `Opener`: target on the line, call ended in the first moments
4. `Discovery`: real back-and-forth about their situation
5. `Pitch`: you presented what you offer
6. `Ask`: you asked for the meeting, sale or next step
7. `Booked`: the ask landed (meeting set, deal moved)

For visits, use the same scale: `Gatekeeper` if only reception or a colleague, `Opener` or later if the target came out to talk. For emails, letters and other one-way touches, use `No contact` until there is a reply, then the closest stage, or `Unknown`.

**Objections**: zero or more, separated by `; `. Use the category name, then the user's words in quotes when they gave them.

| Category | Typical wording |
|---|---|
| Send me an email | "send me something", "email me the info" |
| Not interested | "we're good", "not for us" |
| No time | "I'm busy", "bad time", "in a meeting" |
| Already have someone | "we have a provider", "we use X" |
| Price | "too expensive", "no budget" |
| Not the decision maker | "talk to my boss", "not my call" |
| Call back later | "try me next quarter", "after the holidays" |
| Timing | "not looking right now", "lease isn't up for years" |
| Trust | "how did you get my number", "never heard of you" |
| Other | anything else, in the user's words |

Record an objection only if the prospect raised it. If the user says how they handled it, put that in Notes.

## Starting a new file

Copy the `crm-template` file in the `assets` folder. Keep the heading names and the table header exactly, so the file stays readable by future versions of this plugin. Users may add their own sections below `## Log`; leave them untouched.
