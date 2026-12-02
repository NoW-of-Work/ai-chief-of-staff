---
name: inbox-triage
description: "Cut recent mail down to what needs the person: decisions waiting, replies drafted in their voice, and a one-line count of everything left alone. Never sends. Use when someone says 'triage my inbox', 'what's in my inbox', 'anything I need to answer', or picks 8 from the setup menu."
---

# inbox-triage

The everyday job. Mail in, a short list of what needs a person out, with the replies already drafted.

## Before you start

1. Read `CLAUDE.md`, `about-me.md`, `my-voice.md`, `connections.md`. If missing, offer `setup`.
   These files live in the Chief of Staff folder on the person's computer. If you cannot reach that folder (for example in a web browser or on a phone), say: "I need your Chief of Staff folder, which is on your computer. Open Claude's desktop app, click New, and choose that folder under **Project or folder**." Then stop.
2. Mail must be `connected`. Check with one read. If you cannot see it: "Mail isn't connected. I can't see your inbox, so I can't tell you it's empty."

## The rule

**300 words plus drafts. Cut the counts before you cut the decisions.**

Window: since the last triage in `outputs/`, or the last 24 hours if there is none. Say which in one clause.

## Sort every message into one of four piles

| Pile | What goes in | What you do |
|------|-------------|-------------|
| Decide | Only the person can choose | List: who, the choice, the date it stops being a choice. Max 4 |
| Reply | Needs words back and nothing else | Draft the reply. Max 5 drafts |
| Waiting | Someone owes them, or they owe someone | One line each, only if overdue |
| Left alone | Newsletters, notifications, copied-in, already answered, and FYI mail whose only honest reply is "thanks" ("no action needed", announcements, reminders) | Count only |

Always-flag senders from `about-me.md` go to Decide or Reply, never Left alone.

## Drafts

- Only for mail that needs words back. If the honest reply is "thanks" or "noted", it is Left alone, not a draft.
- Each draft opens its entry with why it was picked, in one clause ("asks you to confirm Thursday").
- In the person's voice from `my-voice.md`, using the tone for that audience.
- Under 120 words each.
- A fact you do not have: write around it and mark `[check]`. Never fill it with something plausible.
- Save each to `outputs/drafts/YYYY-MM-DD-[sender]-[topic].md`.
- If the mail tool can save drafts into the mail app, offer to do that on a yes. Never send.

## Write

```
INBOX — 64 new since 8:00 this morning. 6 need you.

DECIDE
  1. Ana Ruiz: Q4 board date, Dec 9 or Dec 16. Needs an answer by Fri.
  2. ...

REPLY (drafted)
  Tom Ricci: wants the budget file. Draft ready. (outputs/drafts/...)
  ...

WAITING
  Halvorsen quote: promised Nov 14, still nothing.

LEFT ALONE
  58: 31 newsletters and notifications, 19 copied-in, 8 already answered.
```

Save to `outputs/YYYY-MM-DD-triage.md` (add `-pm` if a morning one already exists).

## Never

- Send, reply, forward, label, move, or mark anything read. (Filing is `inbox-cleanup`'s job, and it asks first.)
- Turn the left-alone pile into a list.
- Summarize personal, medical, legal, or HR threads. Count them and move on.
