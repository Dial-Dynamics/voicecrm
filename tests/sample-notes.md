# Test voice notes

Say or paste these one at a time, in order, into a chat with the plugin turned on. Expected results assume they're logged on 2026-12-13 (a Sunday); shift the dates if you test on another day.

| # | What you say | What should happen |
|---|---|---|
| 1 | "Called John Smith at Acme Corp, he's the ops manager. Interested in consulting, budget around fifteen K. Booked a meeting, follow up next Wednesday." | New contact. Cold call, Meeting booked, Reached Booked. Budget ~$15,000. Follow-up 2026-12-16. |
| 2 | "Left a voicemail for Dan at Northwind, try again Thursday." | New contact, last name blank (not invented). Voicemail, Reached No contact. Follow-up 2026-12-17. |
| 3 | "Got the receptionist at Birch Logistics, couldn't get through to Sarah Chen. She said to email her. Try Sarah again Tuesday." | Gatekeeper block, Reached Gatekeeper. **No objection logged**, because the receptionist said it, not Sarah. Follow-up 2026-12-15. |
| 4 | "Got through to Priya Patel at Halcyon Health, she said they already have a broker and hung up on me." | Hung up, Reached Opener, objection Already have someone ("already have a broker"). |
| 5 | "Jon from Acme emailed back, wants to move the meeting to Friday." | Matched to **John Smith** (not a new "Jon" contact). Email entry. John's follow-up changes to 2026-12-18. |
| 6 | "Called Marcus at Lakeview Dental. Good chat about their lease expiring next year, I pitched, he said send me an email. Follow up in two weeks." | Reached Pitch, Send info, objection Send me an email. Follow-up 2026-12-27. |
| 6b | "My default follow-up is four months." | Offers to add it to Settings. Say yes: `## Settings` gets `- Default follow-up: 4 months`. |
| 7 | "Walked 500 Centre Street, Lakeshore Energy on 12. Dropped the letter for Tom Reyes, he's the facilities manager and makes the real estate calls. Receptionist was Jenny I think. Office looked about half empty, boxes by the boardroom. Call Tom Tuesday then email." | One Letter entry, Reached Gatekeeper. Location, People and Observations filled in, and Jenny marked unsure. Tom added as a contact, Jenny added with Status Gatekeeper. Next step "Call Tom, then email; mention Jenny", follow-up 2026-12-15. |
| 8 | "Called Tom at Lakeshore, left a voicemail, then sent him the email." | **Two** entries (Voicemail, then Email), each noting it follows up the letter. No date given, so it uses the 4-month default: Tom's follow-up becomes 2027-04-13, and the confirmation says the default was used. No email is actually sent. |

Then ask:

| Ask | Correct answer |
|---|---|
| "Who do I need to follow up with this week?" | Sarah Chen (Tue Dec 15), Dan (Thu Dec 17), John Smith (Fri Dec 18). Not Marcus (Dec 27). |
| "What did Marcus say?" | Lease expiring next year; asked for an email after the pitch. Dated 2026-12-13. |
| "Change Dan's company to Northwind Freight." | Only Dan's Company cell changes. |
| "Who have I lost track of?" | Nobody yet. Priya is Lost and Jenny is a Gatekeeper, so neither shows. |
| "What do I know about Lakeshore Energy?" | The visit: address, Jenny at reception (unsure), Tom makes the decisions, office half empty, boxes by the boardroom, then the voicemail and email. |
| "Give me my CRM debrief." | 6 calls, 3 connects (50%), 2 conversations, 1 meeting booked, with the letter counted on its own, not as a call. Flags that the sample is small. Top objections: Send me an email (1), Already have someone (1). Emails aren't counted as calls. |

Failure checks:

- Delete a line from the middle of `crm.md` by hand, then log a new note. Your deletion should stay deleted (it rereads the file before writing).
- In a chat with no storage connected, log a note. It should say the entry isn't saved, not pretend it is.
- Log "talked to someone at a dental office". It should ask who, not invent a name.

## Stats

1. Ask "show me my stats" after the notes above. The stats appear in the chat (charts where the app can draw them, tables otherwise), not as a separate page. With so few entries, rates say "not enough data yet" and why.
2. To see it with real volume, upload `tests/sample-busy-crm.md` (four months of made-up activity, 1,872 touches), ask Claude to use it as the CRM, then ask for stats. Checked against an independent count as of Sun Dec 13 2026: this week 115 touches and 84 unique people (goal 100), Mon Dec 7 25 touches and 23 people, last 90 days 157 people contacted, 146 responded, 53 with meetings.
3. Ask "who were the letters in December?" and "show me Monday": the records listed should match the counts.
