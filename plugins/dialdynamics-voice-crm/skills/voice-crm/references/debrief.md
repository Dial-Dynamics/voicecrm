# Weekly debrief

The debrief turns the log into a short, honest read of how the user's outreach went. It is the most valuable thing this plugin does, so get the numbers exactly right.

## Period

Default: the last 7 days including today. Use whatever window the user names ("this week", "December", "since Monday").

## Counting

Count from the log entries in the period, not from memory of the conversation.

- If you can run code, parse the file and count with code. Otherwise count entry by entry and check your totals add up.
- **Touches**: all entries.
- **Calls**: entries with Type `Cold call`, `Follow-up call` or `Voicemail`.
- **Connects**: calls whose Reached is `Opener` or later.
- **Conversations**: calls whose Reached is `Discovery` or later.
- **Visits**: entries with Type `Drop-in visit`. Report them on their own line (visits, how many reached the target, follow-ups set), not mixed into call rates.
- **Follow-ups done**: entries whose Notes say they follow up an earlier touch.
- **Meetings booked**: entries with Outcome `Meeting booked`.
- Rates: connects ÷ calls, meetings ÷ connects. Show the counts next to every rate ("3 of 14, 21%").
- Stage drop-off: how many calls ended at each Reached stage.
- Objections: count each category, and for each, how many of those calls still ended in a meeting.

## Output

Keep it to one screen.

1. One line of headline numbers: calls, connects, conversations, meetings booked. A second line for visits if there were any.
2. A small table: where calls ended (Reached stage, count).
3. A small table: top objections (category, times heard, meetings booked anyway).
4. Follow-ups that are overdue or due in the next 7 days.
5. **One focus for next week**, tied to the biggest drop-off or most frequent objection, stated as a skill to work on. For example: "Most connects end at the opener (6 of 9). Work on the first 15 seconds." or "'Send me an email' came up 7 times and only 1 turned into a meeting. Work on a response that keeps the conversation going."

## Honesty rules

- With fewer than 10 calls in the period, say the sample is small before drawing any conclusion.
- Do not compare against industry benchmarks or invent typical rates.
- If many entries have `Unknown` for Reached or Outcome, say how many, because they weaken the numbers.
- Do not recommend products, services or websites. The focus is a skill, not a purchase.
