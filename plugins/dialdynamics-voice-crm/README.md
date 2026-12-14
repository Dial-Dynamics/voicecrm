# VoiceCRM

Talk through your calls. Claude keeps your CRM.

VoiceCRM turns voice notes and quick messages into a clean, searchable CRM that lives in a single Markdown file, `crm.md`, in storage you already own: Google Drive, Notion, or a folder on your computer. There is no account to create, no database and no dashboard. You speak to Claude, and your CRM gets updated.

## What it does

- **Log calls by voice.** "Called Sarah at Birch Logistics, she said send me an email, follow up next Tuesday." Claude pulls out the contact, company, outcome, objections and follow-up date and adds them to your file.
- **Log visits and drop-ins too.** "Walked 500 Centre St, left a letter for Tom with reception, Jenny at the front desk, office looked half empty." Claude records who you met, what you saw and the next step, so your follow-up call or email can be personal.
- **Log your follow-ups.** "Called Tom, left a voicemail, then sent the email." Each touch is recorded and the next follow-up date is set, using your default interval if you have one. Claude never sends emails or makes calls for you; it only keeps the record.
- **Search your history.** "What did I discuss with Acme?" "Who's interested?" "What did Sarah say about pricing?"
- **Track follow-ups.** "Who do I need to call this week?" lists what's due and what's overdue.
- **Update records.** "Move Acme to meeting booked." "John's follow-up is Friday, not Wednesday."
- **Prospecting stats dashboard.** "Show me my stats." An interactive page with monthly trends by type (calls, voicemails, emails, letters, visits, meetings), daily and weekly cards showing total touches and unique people, progress toward a weekly goal you set, and results (responses, meetings, opportunities, clients). Tap any bar to see the people and companies behind it. All numbers are computed by the page from your file, not estimated.
- **Weekly debrief.** "Give me my CRM debrief." See how many calls connected, where conversations stall (gatekeeper, opener, pitch, ask) and which objections come up most, with one concrete thing to work on next week.

## Where your data lives

Your CRM is a plain Markdown file in your own storage. On first use, Claude looks for an existing `crm.md` in your local folder (in the Claude desktop app) and asks where to keep it before creating anything. It only uses Google Drive, Notion or another connected app when you tell it to. You can open and edit the file yourself at any time.

You need at least one place Claude can write files: a folder added in the Claude desktop app, or a Google Drive, Notion, Dropbox, OneDrive or Box connector. Without one, Claude shows the formatted entry but cannot save it, and says so.

## What it runs and sends

VoiceCRM is one skill, a format reference, a starter template and a self-contained HTML stats page. The stats page runs only in your browser on the CRM text Claude places in it; it loads nothing from the internet and sends nothing anywhere. There is no MCP server and no network call. It reads and writes `crm.md` only through the storage connectors or folders you have already given Claude access to, and it sends your data nowhere else. The plugin's authors never see your CRM.

## Example prompts

- "Log this: left a voicemail for Dan at Northwind, try again Thursday."
- "Spoke with Priya from Halcyon Health. Interested in the enterprise plan, budget around 20k, wants a proposal by Friday."
- "Who do I need to follow up with this week?"
- "What objections did I hear most this month?"
- "Give me my CRM debrief."

## File format

The file has a Contacts table (one row per person) and an append-only Log (one entry per interaction). The full format is in `skills/voice-crm/references/crm-format.md`.

## About

VoiceCRM is made by [DialDynamics](https://getdialdynamics.com). Licensed under MIT.
