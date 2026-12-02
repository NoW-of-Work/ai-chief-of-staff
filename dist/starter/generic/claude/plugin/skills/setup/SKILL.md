---
name: setup
description: "Set up the AI Chief of Staff Starter in about ten minutes: learn who you are, research your public background, check which tools are connected (mail, calendar, files, transcripts), read your sent mail for context and writing style, then offer a menu of jobs to run. Use when someone says 'set me up', 'set up my chief of staff', 'show me the chief of staff menu', or 'check my connections', or when about-me.md is missing."
---

# setup

The first thing anyone runs. It connects the local folder every other skill reads, and it ends by asking the person which job they want done first.

## The rule

**Find out before you ask.** Most of what you need is already in their mail, calendar, and on the web. Go and get it. Ask the person only for what no source will tell you.

**Four questions, total:** Step 1 (who are you), Step 2 (is this you), and the two in Step 6. Nothing else may ask. Tell them about a missing connection; do not ask what to do about it. The closing menu is not a question; it is the hand-off.

Keep every message short. People are doing this in a room, with a facilitator talking. One screen per step.

## Re-running

- "check my connections": run Step 3 only, update `connections.md`, show the before and after.
- "show me the chief of staff menu": show Step 7 only.
- A full re-run: keep anything the person already confirmed. Show what changed, not the whole profile again.

---

## Step 0: Connect the folder (required)

The chief of staff keeps everything in a folder on the person's computer: their profile, their writing style, and every output. **Nothing else in this skill runs until that folder is connected and you have written to it.** No folder, no setup. Do not offer a workaround.

**1. Can you write to a local folder?** Check whether this session has a folder open that you can create files in (Cowork, Claude Code, or Claude desktop chat with a folder connected through the Filesystem extension). If you are not sure, try Step 0.2; a failed write means no.

If there is no folder, work out where they are and say only the matching message, then stop and wait:

| Where they are | Say |
|----------------|-----|
| Claude desktop app, no folder chosen | "First, I need a folder to keep your files in. Click **New**, then under the message box click **Project or folder** and choose a new folder called **Chief of Staff** in your Documents. Then say **set me up** again." |
| Claude desktop app, ordinary chat | "Let's connect a folder so I can keep your files on your computer. Click **New**, then under the message box click **Project or folder**, make a new folder called **Chief of Staff** in your Documents, and say **set me up** there." |
| A web browser or phone (or you cannot tell) | "Setup needs the Claude desktop app, because I keep your files in a folder on your computer. Download it from claude.ai/download, sign in, click **New**, then under the message box choose **Project or folder** and pick a new folder called **Chief of Staff**, and say **set me up** there. The plugin is already installed; you don't need to add it again." |

**2. Make the files.** Once you can write, check the folder for each file below. Create anything missing from this skill's `templates/` folder. Never overwrite a file that already has content.

| File | Source |
|------|--------|
| `CLAUDE.md` | `templates/CLAUDE.md` |
| `about-me.md` | `templates/about-me.md` |
| `my-voice.md` | `templates/my-voice.md` |
| `connections.md` | `templates/connections.md` |
| `outputs/` and `outputs/drafts/` | Create the folders |

**3. Prove it.** List the folder and confirm the four files and `outputs/` are there. Only then report, in one line: `Folder connected: [folder name]. Your files will live here.` If the profile files were empty templates, add: "First time here, so I'll build your profile now." Never word a first run as a problem ("I couldn't find your profile").

If the folder already holds other files that are not the chief of staff's (it is someone's Documents or Desktop, not a dedicated folder), say once: "Tip: a dedicated **Chief of Staff** folder keeps things tidy. Want to stop and pick one?" Carry on if they don't.

## Step 1: Who are you (one question)

Ask one message, four short fields. Tell them they can answer in one line.

> Let's start. In one line: your name, your role, your organization, and your sector.
> (e.g. "Sam Lee, COO, Northbank Credit Union, financial services")

If mail is connected, you may pre-fill name and email from the account and only ask for what is missing.

## Step 2: Research you

Use web search on the person and the organization. You are after public, professional context only.

Look for:
- What the organization does, who it serves, roughly how big it is (only if a source says so plainly).
- The person's role and public profile: a bio page, LinkedIn summary, interviews, talks.
- Recent news about the organization in the last 12 months.

Rules:
- **Confirm before saving.** Show what you found as five bullets or fewer, each with its source link. Ask: "Is this you? Anything wrong?"
- Never guess between two people with the same name. If unsure, say so and ask which one.
- Nothing personal: no family, home, health, age, politics, or anything not professional.
- No numbers you did not read on a page. If you cannot find size or revenue, leave it blank.
- If web search is not available, skip this step, say so in one line, and mark Web search `missing`.

Save confirmed lines to `about-me.md` sections 1, 2 and 9.

## Step 3: Check the connections

Before you read any mail, say one line: "Heads up: the next few steps show bits of your inbox on screen. If you're sharing your screen, stop now."

Find out what you can actually reach. Do one cheap, read-only call per capability. You are checking whether it answers, not reading it yet.

| Capability | What counts | The cheap check |
|-----------|-------------|-----------------|
| Mail | Gmail, Outlook / Microsoft 365, or another mail tool | List 1 recent message (do not show it) |
| Calendar | Google Calendar, Outlook / Microsoft 365 calendar | List today's events |
| Files | Google Drive, OneDrive, SharePoint, Dropbox, Box, Notion | List 5 recent files |
| Meeting transcripts | Otter, Fireflies, Fathom, Granola, Zoom, Teams, Gong, or similar | List the most recent meeting |
| Web search | Claude's web search | One search (already done in Step 2) |

For each, record `connected`, `missing`, or `failing` with the provider and today's date in `connections.md`. A tool that is there but errors, or returns nothing when it obviously should, is `failing`.

Never connect, authorize, or install anything yourself. That is the person's click.

Show the result like this:

```
Connected:  Mail (Gmail), Calendar (Google Calendar), Web search
Missing:    Files, Meeting transcripts
```

For each missing one, give one line on how to add it:
- Mail, Calendar, Files, Meeting transcripts: "Click Customize in the sidebar, then Connectors, and connect [tool]. Then say 'check my connections'."
- Web search: "Turn on web search in Claude's settings."

Then carry straight on. If **Mail is missing**, say in one line that most of the jobs need it, and that the menu at the end marks which ones work without it. Do not stop to ask.

## Step 4: Read your mail for context

Only if Mail is connected. Read, do not change anything.

From the last 30 days of mail and the next 14 days of calendar (if connected):
- **Key people:** the 6 to 8 names they exchange the most mail or meetings with. Name and likely relationship, labelled `(inferred)`.
- **Live projects:** up to 5, from repeated subject lines and recurring meetings. Labelled `(inferred)`.
- **Rhythm:** meeting-heavy days, protected blocks, the time after which nothing is ever booked.
- **Time zone:** from the calendar's settings or event times. If mail and calendar disagree (they travel, or moved), use the calendar and show it on the confirm screen so a wrong one gets caught.

Nothing personal or sensitive about anyone. Names and roles only. Skip any thread that is clearly personal, medical, legal, or HR.

## Step 5: Learn the writing style

Only if Mail is connected. Read 20 messages from the **Sent** folder, from the last 60 days, mixing internal and external recipients. Skip one-word replies and forwards.

If there are fewer than 20 usable messages, use what there is. Never refuse to describe the style because the sample is small: fill in what the messages show, write `unknown` for the rest, and set the footer to `Built from [N] sent messages` so a thin sample is visible. Only with no sent mail at all, leave the habits as `unknown` and say so in one line.

Fill in `my-voice.md`: greeting and sign-off habits, typical length, sentence length, formality, spelling convention (Canadian, US or UK), words they use, words they never use, and tone by audience. Quote two real sentences as examples, choosing ones with nothing sensitive in them.

## Step 6: Confirm, in one screen

Show one block. One line per item, so they can answer "ok" or fix a line.

```
YOU
  Sam Lee, COO, Northbank Credit Union (financial services)
  Time zone: America/Edmonton

PEOPLE YOU WORK WITH MOST            (inferred)
  Priya Shah (CEO), Tom Ricci (CFO), Ana Ruiz (board chair)...

LIVE PROJECTS                        (inferred)
  Core banking migration, 2027 budget, branch consolidation

HOW YOU WRITE
  Short and direct. Opens with the ask. Signs off "Thanks, Sam".
  Canadian spelling. Never writes "circle back".
```

Then ask two things, together, in one message (these count toward the four-question cap):

1. "Anything to fix?"
2. "Anything I should always flag for you, or never do?"

If a section has nothing in it because a tool is missing, show one line for it, e.g. `HOW YOU WRITE   needs Mail (not connected)`, rather than an empty block.

Take the answers. Do not argue. A line they fix loses `(inferred)`. Silence is not confirmation, so unconfirmed lines keep the label.

Save everything: write `about-me.md`, `my-voice.md` and `connections.md`; write `unknown` in any field no source filled, so no `[BRACKETS]` remain except in `my-voice.md` when Mail is missing; fill the `CLAUDE.md` header (`[NAME]`, `[ROLE]`, `[ORGANIZATION]`) from Step 1; put today's date in each footer. Show the file names in one line.

## Step 7: The menu

End every setup with this menu, then stop and wait. This is the opening question of the session.

```
You're set up. Which of these do you want to do first?

YOUR INBOX
  1. Clean up my inbox into folders
  2. What do I need to know from the last week?
  3. What have I missed?

YOU
  4. How do I show up? (feedback from my sent mail)
  5. Build my "Work with me" page

THE WORLD OUTSIDE
  6. Market intelligence (AI in my sector, or any topic)
  7. Set up my daily digest

ANY TIME
  8. Triage my inbox    9. Find a time to meet    10. Convene a boardroom council

Pick a number, or a few. Everything I make goes into your outputs folder.
```

Mark any item that cannot work with today's connections, using `connections.md`:

| Items | Need |
|-------|------|
| 1, 2, 3, 4, 7, 8 | Mail |
| 5 | Mail or Calendar |
| 9 | Calendar |
| 6 | Web search |
| 10 | Nothing |

Put `(needs Mail)` or similar after the item. Never hide items: they show what connecting would unlock.

Run whatever they pick by following that skill. If they pick several, run them one at a time and ask before starting the next.

Save their picks into `about-me.md` section 3.

---

## Never

- Connect, authorize, or install a tool.
- Change anything in their mail, calendar, or files.
- Save web research the person has not confirmed.
- Store anything personal or sensitive about anyone.
- Ask more than four questions in one setup run.
