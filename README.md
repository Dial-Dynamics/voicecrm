# DialDynamics plugins for Claude

This repository is a Claude plugin marketplace with one plugin:

- **[VoiceCRM](plugins/dialdynamics-voice-crm/)**: talk through your calls and Claude keeps your CRM in a `crm.md` file in your own Google Drive, Notion or local folder. It logs calls by voice, tracks follow-ups and gives you a weekly debrief of where your calls stall.

## Install

In Claude (web or desktop), find **VoiceCRM** in the plugin directory once it is listed.

In Claude Code:

```
/plugin marketplace add Dial-Dynamics/voicecrm
/plugin install dialdynamics-voice-crm@dialdynamics
```


## Repository layout

```
.claude-plugin/marketplace.json      marketplace catalog (for Claude Code installs)
plugins/dialdynamics-voice-crm/      the plugin submitted to the Claude directory
tests/                               test notes, expected output and a format checker (not shipped)
```

Made by [DialDynamics](https://getdialdynamics.com).
