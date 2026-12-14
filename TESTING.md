# Testing VoiceCRM on yourself

You can use the plugin privately for as long as you want before submitting it. Nothing here is public.

## 1. Install it on your account (about 2 minutes)

**Claude web or desktop app**

1. Go to **Customize > Plugins**.
2. Choose **Add > Upload plugin** and pick `dialdynamics-voice-crm.zip`.
3. Turn the plugin on.

Later changes: edit the files, zip the `plugins/dialdynamics-voice-crm` folder again and upload it again.

**Claude Code (optional)**

```
claude --plugin-dir ./plugins/dialdynamics-voice-crm
```

## 2. Give it somewhere to save

You need at least one of these, or it can't save anything:

- **Desktop app:** add a folder to the chat (the + menu, then **Add folder**). Best for testing, because you can open `crm.md` and watch it change.
- **Google Drive connector:** works from your phone too, which matches how you'll actually use it between calls.
- **Notion connector.**

Test on the phone with Drive at least once. That's the real use case: voice mode, walking out of a meeting.

## 3. Run the test script

Work through `tests/sample-notes.md` in order. It lists six voice notes, four questions and three failure checks, with what a correct result looks like for each.

To check the file it wrote:

```
python3 tests/check_crm.py path/to/crm.md --since 2026-12-07
```

It reports format problems (wrong column count, made-up status values, duplicate contacts, IDs out of order) and prints the debrief numbers, so you can compare them with what Claude told you. `tests/expected-crm.md` is what a correct run of the sample notes produces.

## 4. Use it for real for a week or two

Log your actual calls. Things to watch for:

- Did it ever invent a detail you didn't say?
- Did it create a duplicate of someone already in the file?
- Did an entry go missing after a write? (This is the important one, especially with Google Drive.)
- Was the Friday debrief right when you counted it yourself, and was the "focus for next week" useful?

When something goes wrong, note the exact thing you said and what it wrote. Most fixes are a sentence in `skills/voice-crm/SKILL.md`.

## 5. Before you submit

- Replace `.claude-plugin/icon.png` with the real DialDynamics icon (square PNG, 512 to 2048 px). The directory takes the icon only the first time you save the submission.
- Bump `version` in `plugin.json` for every change after the first submission.
- Push to a GitHub repo, run `claude plugin validate ./plugins/dialdynamics-voice-crm`, then submit at claude.ai/directory/manage with the plugin path `plugins/dialdynamics-voice-crm`.
