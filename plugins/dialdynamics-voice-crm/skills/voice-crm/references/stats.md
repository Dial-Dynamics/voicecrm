# Stats

Show stats right in the chat, worked out fresh each time from the current `crm.md`. The counting rules below are fixed: follow them exactly so the numbers mean the same thing every week.

## Counting rules

Parse every log entry (heading `### L-#### · YYYY-MM-DD · Contact · Company`, then `- Field: value` lines) and the Contacts table.

- **Person**: the contact and company in the entry heading, compared case-insensitively. Leave out contacts whose Status is `Gatekeeper`.
- **Touch**: one log entry. Every touch counts toward gross totals.
- **Unique people**: distinct persons among the touches in the period. Several touches to one person in the same period count once.
- **Categories** by Type: Calls = `Cold call`, `Follow-up call`; Voicemails = `Voicemail`; Emails = `Email`; Letters = `Letter`; Visits = `Drop-in visit`; Meetings = `Meeting`; Other = everything else.
- **Week**: starts Monday, or Sunday if `## Settings` says `Week starts: Sunday`. **Weekly goal**: the number in `Weekly goal:` under `## Settings`, counted in unique people. If none is set, say so and show no goal.
- **Responded**: a person with at least one touch in the period where Reached is `Opener` or later, or Outcome is one of `Not interested`, `Call back later`, `Send info`, `Interested`, `Meeting booked`, `Deal progressed`, `Won`, `Lost`.
- **Meetings**: persons with a touch in the period whose Outcome is `Meeting booked` or whose Type is `Meeting`.
- **Opportunities**: contacts whose current Status is `Opportunity` or `Proposal`. **Clients**: Status `Won`. These are current counts, not limited to the period.
- **Rates** (responded ÷ people contacted, meetings ÷ people contacted): show only when at least 20 people were contacted in the period and no more than 25% of them have only `Unknown` or blank Reached. Otherwise show "not enough data yet" and say why.

**Count with code** whenever you can run it: parse the file and compute every number in a script, then show the results. Never estimate. If you can't run code, count entry by entry and say the figures were counted by hand.

## What to show in the chat

Lead with the headline in one line: this week's unique people against the goal, and the busiest category this month. Then:

1. **This week**: touches, unique people, touches per category, and goal progress (people so far, % of goal, how many to go).
2. **Daily**: each day of this week, touches and unique people.
3. **Unique people per week** for the last 12 weeks, with the goal.
4. **Monthly activity** for the last 12 months, by category.
5. **Results** for the last 90 days: people contacted, responded, meetings, opportunities, clients, and the rates under the rule above, with a short note on how each is defined.

When the app has an inline visual or chart tool, show one polished visual in the chat:
- a large headline number (this week's unique people) with a goal progress bar under it and "N to go"
- a row of small stat tiles: touches and the main categories this week
- unique people per week as bars, with the goal as a dashed line labelled with its value
- monthly activity as stacked bars, one consistent color per category with a legend
- clicking a bar or segment asks for the records behind it (for example "Who were the letters in Nov?") when the tool can send a message

Keep it clean: no gradients or shadows, readable in light and dark mode, readable on a phone. Without such a tool, use compact tables. Show 2 and 5 as short tables under the visual. Don't create a separate page, file or artifact unless the user asks for one.

If the user asked for something narrower ("how many letters this month", "am I on track this week"), answer just that, with the same rules.

## Records behind a number

When the user asks what's behind a number ("who were the letters in November", "show me Tuesday"), list those touches: date, person, company, type, outcome, and a few words of notes, newest first. End a full stats reply by mentioning once that they can ask this.
