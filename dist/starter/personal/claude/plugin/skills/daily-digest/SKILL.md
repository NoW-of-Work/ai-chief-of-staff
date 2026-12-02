---
name: daily-digest
description: "A short personal morning brief: today's weather where they are, the family's day (who is where, what to bring, who's driving), mail that needs them, what is due, and birthdays and plans coming up. Can be set up to arrive every morning. Use when someone says 'daily digest', 'morning brief', 'brief me', 'what does today look like', 'set up my daily digest', or picks 5 from the menu."
---

# daily-digest

What they read with their first coffee. Under 250 words, every time.

## Two modes

- **Run it now:** "brief me", "what does today look like". Go to Build the digest.
- **Set it up:** "set up my daily digest", menu pick 5. Build one now so they can see it, then go to Schedule it.

## Before you start

1. Read `CLAUDE.md`, `about-me.md`, `my-voice.md`, `connections.md`. If missing, offer `setup`.
   These files live in the Chief of Staff folder on the person's computer. If you cannot reach that folder (for example in a web browser or on a phone), say: "I need your Chief of Staff folder, which is on your computer. Open Claude's desktop app, click New, and choose that folder under **Project or folder**." Then stop.
2. Check Mail and Calendar with one read each. Build with what you have and say in one line what is missing. Never imply an empty day you cannot see.

## Build the digest

Read today's and tomorrow's calendar, mail since the last digest (or 24 hours), `about-me.md`, and the latest `what-did-i-miss` or `this-week` output under 7 days old.

Render in this order. **A section with nothing in it does not appear.**

1. **Today, in one line**, with the weather for their home city (or where the calendar says they are today), from web search: "Busy Tuesday. 4° and rain in Kelowna, clearing by 3."
2. **Who's where.** The family's day from the calendar and school or activity mail: pickups, practices, appointments, who is driving if mail says. What to bring ("Leo: skates, $20 for the team fundraiser").
3. **Needs you today.** Up to 3 emails needing a reply or decision today. Sender, the ask, why today.
4. **Due.** Bills, forms, RSVPs, returns or renewals due today or tomorrow.
5. **Coming up.** Up to 2 lines: a birthday in the next 10 days from `about-me.md` section 2 (with "gift idea?" if none is in their mail), a trip, an event that needs prep tonight.

250 words, hard cap. Cut from the bottom up. Never cut section 2.

## Wow move: the thing they'd forget

Every digest ends with one line that only a chief of staff who knows them would write. Pick the best real one:

- "Mom's 70th is in 9 days. Nothing ordered yet. Say 'gift ideas for Mom' and I'll find something."
- "Your Maui check-in opens tomorrow at 7:10 a.m. Seats by the window go fast."
- "Rain all afternoon: Leo's outdoor practice may move. Watch for the coach's email."

Real and sourced, or nothing.

Save to `outputs/YYYY-MM-DD-digest.md`.

## Schedule it

Ask one question: "What time should it arrive each morning? Weekends too?" Suggest 30 minutes before their first calendar event, or 6:30 a.m.

Then set it up the best way available:

1. **If you have a scheduled-task tool** in this session (the desktop app has one), offer to create the task with the prompt below at their time. Create it only on a yes, and show them where to find, pause or delete it.
2. **Otherwise**, give the prompt below in a copy block and say: "To have this arrive on its own, click **Scheduled** in the left sidebar (or type /schedule), create a task, paste this, and set the time. Until then, just say 'brief me' each morning in your Chief of Staff folder."

The prompt must work with no memory of this conversation, so it names the folder:

```
Open my Chief of Staff folder: [folder path or name].
Read CLAUDE.md first, then about-me.md, my-voice.md and connections.md.
Run the daily-digest skill for today, in "run it now" mode.
Save it to outputs/ with today's date.
Draft only. Never send, reply, book, or change anything.
```

Fill in the real folder name. Tell them in one line: "Claude needs to be open and your computer awake at that time."

## Never

- Send, reply, accept, or decline anything.
- Pad an empty section.
- Create a scheduled task without a yes.
