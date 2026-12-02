---
name: daily-digest
order: 7
description: A short morning digest: today's meetings that need something, mail that needs the person, what is due, and one line on what the day is for. Can be set up to run every weekday morning. Use when someone says 'daily digest', 'morning brief', 'what does today look like', 'brief me', 'set up my daily digest', or picks 7 from the setup menu.
---

# daily-digest

The thing they read with their first coffee. Under 300 words, every time.

## Two modes

- **Run it now:** "brief me", "what does today look like". Go to Build the digest.
- **Set it up to run every morning:** "set up my daily digest", menu pick 7. Build one now so they can see it, then go to Schedule it.

## Before you start

1. Read `{{MANUAL}}`, `about-me.md`, `my-voice.md`, `connections.md`. If missing, offer `setup`.
{{> folder-check}}
2. Check Mail and Calendar with one read each. Build with what you have and say in one line what is missing: "Calendar isn't connected, so meetings aren't in here." Never imply an empty day you cannot see.

## Build the digest

Read today's calendar, mail since the last digest (or the last 24 hours), and the most recent `what-did-i-miss` or `last-week` output in `outputs/` if one is under 7 days old.

Render in this order. **A section with nothing in it does not appear.**

1. **Today, in one line.** What the day is for, from the meetings and live projects in `about-me.md`.
2. **Meetings that need something.** Time, who, and the one thing that would make it go better (read this, decide that, bring this). Skip meetings that need nothing. Flag anything that eats a protected block from `about-me.md` section 4.
3. **Needs you.** Up to 5 emails that need a reply or decision today. Sender, the ask, and why today.
4. **Due.** Anything due today or tomorrow that mail or calendar states.
5. **Heads up.** Up to 2 lines: something from the always-flag list in `about-me.md`, or a meeting tomorrow that needs prep tonight.

300 words, hard cap. Cut from the bottom up. Never cut section 2.

Save to `outputs/YYYY-MM-DD-digest.md`.

## Schedule it

Ask one question: "What time should it arrive on weekdays?" Suggest 30 minutes before their usual first meeting, from the calendar.

{{#claude}}
Then set it up the best way available, in this order:

1. **If you have a scheduled-task tool** in this session (the desktop app has one), offer to create the task with the prompt below, weekdays at their time. Create it only on a yes, and show them where to find, pause, or delete it.
2. **Otherwise**, give them the prompt below in a copy block and tell them: "To have this arrive on its own, open the Claude desktop app, click Scheduled in the left sidebar (or type /schedule), create a task, paste this, and set it to weekdays at [time]. Until then, just say 'brief me' each morning in your Chief of Staff folder."

The prompt must work with no memory of this conversation, so it names the folder:

```
Open my Chief of Staff folder: [folder path or name].
Read {{MANUAL}} first, then about-me.md, my-voice.md and connections.md.
Run the daily-digest skill for today, in "run it now" mode.
Save it to outputs/ with today's date.
Draft only. Never send, reply, book, or change anything.
```

Fill in the real folder name before showing it. Tell them in one line: "If the folder is on this computer, Claude needs to be open and the computer awake at that time."
{{/claude}}
{{#chatgpt}}
Then set it up, only on a yes:

1. **Offer to schedule it from this chat.** On paid plans ChatGPT can run a task on a schedule. Create one for weekdays at their time, using the prompt below. Show them where it lives: the **Scheduled** page (click your name, then Tasks or Scheduled), where they can pause or delete it.
2. **If you cannot create it here**, give the prompt below in a copy block and say: "Start a new chat, paste this, and add: 'Run this every weekday at [time].' ChatGPT will set it up."

A scheduled run cannot read this project's files, only connected apps. So the prompt carries the profile itself. Fill in every bracket from `about-me.md` before you show it, and keep it under 1,500 characters:

```
You are the AI Chief of Staff for [Name], [Role] at [Organization]. Time zone: [time zone].
Protected time: [section 4]. Always flag: [section 7, names and topics only].
Using my connected mail and calendar, write today's digest in under 300 words:
1. Today in one line. 2. Meetings that need something (time, who, the one thing to do first).
3. Up to 5 emails that need a reply or decision today. 4. What is due today or tomorrow.
5. Heads up: always-flag items, or a meeting tomorrow that needs prep tonight.
Skip any empty section. If mail or calendar can't be reached, say so in one line; never imply an empty day.
Draft only. Never send, reply, book, or change anything.
{{CLIENT_RULES_SHORT}}
```

Tell them in one line: "It runs in ChatGPT's cloud, so your computer can be off. If your plan caps scheduled tasks, this uses one."
{{/chatgpt}}

## Never

- Send, reply, accept, or decline anything.
- Pad an empty section with "Nothing today".
- Create a scheduled task without a yes.
