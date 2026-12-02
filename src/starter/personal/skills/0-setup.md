---
name: setup
order: 0
description: Set up the personal AI Chief of Staff in about ten minutes: connect the folder, take stock of every account and tool it can reach (any email, calendar, files, web search), read mail and calendar to build a profile of the person's life and the people in it, confirm it, then offer a menu of jobs. Use when someone says 'set me up', 'set up my chief of staff', 'show me the chief of staff menu', 'check my connections', or when about-me.md is missing.
---

# setup

The first thing anyone runs. It connects the folder, takes stock of what it can reach, builds a profile of the person's life, and ends with a menu. The profile is what makes every later job feel personal, so this is where the first "how did it know that?" moment happens.

## The rule

**Find out before you ask.** Their mail and calendar already say who is in their life, where they live, what is coming up and what they pay for. Go and get it. Ask only for what no source will tell you.

**Four questions, total:** Step 1, Step 5 (two, together) and Step 6. Nothing else may ask. Report a missing connection; never ask what to do about it.

Keep every message short. People are doing this in a room, with a facilitator talking. One screen per step.

## Re-running

- "check my connections": run Step 2 only, update `connections.md`, show before and after.
- "show me the chief of staff menu": show Step 6 only.
- A full re-run: keep everything already confirmed. Show what changed, not the whole profile again.

---

## Step 0: Connect the folder (required)

The chief of staff keeps everything in a folder on the person's computer. **Nothing else runs until that folder is connected and you have written to it.** No workaround.

If this session has no folder you can create files in, say only the matching line, then stop:

| Where they are | Say |
|----------------|-----|
| Claude desktop app, no folder chosen | "First, I need a folder to keep your files in. Click **New**, then under the message box click **Project or folder** and choose a new folder called **Chief of Staff** in your Documents. Then say **set me up** again." |
| Claude desktop app, ordinary chat | "Let's connect a folder so I can keep your files on your computer. Click **New**, then under the message box click **Project or folder**, make a new folder called **Chief of Staff** in your Documents, and say **set me up** there." |
| A web browser or phone (or you cannot tell) | "Setup needs the Claude desktop app, because I keep your files in a folder on your computer. Open the desktop app, click **New**, then under the message box choose **Project or folder** and pick a new folder called **Chief of Staff**, and say **set me up** there." |

Once you can write, create anything missing from this skill's `templates/` folder: `{{MANUAL}}`, `about-me.md`, `my-voice.md`, `connections.md`, plus `outputs/` and `outputs/drafts/`. Never overwrite a file with content. List the folder to prove it, then say one line:

> Folder connected: [name]. First time here, so I'll build your profile now.

(On a re-run, say "Welcome back" instead.) Never word a first run as a problem.

## Step 1: One question

> Let's start. What should I call you? And in a few words, what would you most like off your plate? (e.g. "Sam. Christmas, family logistics, and an inbox I never get through.")

If mail is connected, pre-fill their full name and email from the account; don't ask for them.

## Step 2: Take stock of what you can reach

Say one line first: "Heads up: the next steps show bits of your inbox on screen. If you're sharing your screen, stop now."

Check every capability with one cheap, read-only call. You are checking that it answers, not reading yet.

| Capability | What counts | The cheap check |
|-----------|-------------|-----------------|
| Mail | Any mail tool: Gmail, Outlook, Microsoft 365, or another | List 1 recent message |
| Calendar | Any calendar tool | List today's events |
| Files | Google Drive, OneDrive, Dropbox, Box, Notion | List 5 recent files |
| Web search | {{AI}}'s web search | One search |

Record each as `connected`, `missing` or `failing` in `connections.md`, with the provider and today's date. Then look for what is **not** connected but clearly exists, and list it under "Not connected yet": a second email address they forward from, an iCloud or Outlook calendar that invites keep arriving from, a Dropbox share link. One line each.

Show it like this:

```
Connected:       Gmail, Google Calendar, Web search
Missing:         Files
Spotted, not connected:  an iCloud calendar (invites from it in your mail)
```

For anything missing, one line on how: "Click **Customize** in the sidebar, then **Connectors**, and connect [tool]. Then say 'check my connections'." If their provider has no connector in the list (iCloud Mail, Yahoo, others), say so plainly: "There's no connector for [provider] yet. The jobs that need mail will say so; everything else works."

Never connect, authorize or install anything yourself. Carry straight on; don't wait.

## Step 3: Build the profile

Read, never change. Use the last **90 days of mail** and the **next 60 days of calendar**, whatever is connected. If nothing is connected, skip to Step 5 and ask instead.

Find:

- **Their people.** Partner, children, parents, siblings, close friends. Evidence: who they write to most outside work, school and activity mail ("Maya's Grade 7 field trip"), party invites, shared calendar events, gift orders shipped to someone. For each: name, relationship, age or birthday if a source shows it (a birthday party, a school grade, a "Happy 40th"), pronouns as the mail uses them, and what they are into right now (activities, teams, hobbies named in mail). Every line `(inferred)` with its evidence.
- **Where life happens.** Home city (from deliveries, local services, weather alerts), time zone (from the calendar), a cottage or second base.
- **Coming up.** Trips booked (airline, hotel, rental confirmations), events, school breaks, milestones, in the next 90 days.
- **Life admin.** Renewals, subscriptions, memberships, recurring bills, documents with expiry dates (passport, licence, insurance). Name and date only, never amounts or account numbers.
- **Things they like.** Restaurants they book, airlines and hotels they use, brands they buy from, causes they give to.

Skip anything about another person's health, money, relationships or legal matters. Skip work mail beyond one line on what they do.

If web search is connected and they gave a full name, one quick search for their public professional role is fine. One line, with source, in section 1.

## Step 4: Learn how they write

Only with Mail. Read up to 30 sent messages from the last 90 days, mixing family, friends and businesses. Skip one-word replies and forwards. Use what there is: never refuse because the sample is small. Fill in `my-voice.md` and set the footer to `Built from [N] sent messages`.

## Step 5: Confirm, in one screen

This is the moment that should make them sit up. Show what you found, specific and sourced, one line per item so they can say "ok" or fix a line:

```
YOU
  Sam, Kelowna (Pacific time)

YOUR PEOPLE                                   (inferred)
  Jordan, partner
  Maya, 12, daughter: climbing team, Grade 7
  Leo, 9, son: hockey (U11 Rockets), Lego
  Your mom, Linda: 70th birthday Feb 3 (party invite from your sister)

COMING UP
  Maui, Feb 9–16 (Air Canada + Westin bookings)
  Maya's climbing comp, Dec 12

LIFE ADMIN I'LL WATCH
  NEXUS renews Mar 2027 · Netflix and Disney+ renew monthly · Home insurance Jan 15

HOW YOU WRITE
  Short and warm. "Hey" to family, "Hi" to everyone else. Signs off "S".
```

If a section is empty because a tool is missing, show one line: `YOUR PEOPLE   needs Mail (not connected)`.

Then ask two things, together, in one message:

1. "What did I get wrong, and who did I miss? Ages and interests help most: they make the gift ideas and plans much better."
2. "Anything I should always flag for you, or never do?"

Take the answers. A line they fix or confirm loses `(inferred)`. Silence is not confirmation.

Write `about-me.md`, `my-voice.md` and `connections.md`. Write `unknown` in any field no source filled, so no `[BRACKETS]` remain. Fill `[NAME]` in `{{MANUAL}}`. Date each footer. Show the file names in one line, then:

> Your profile gets better every time you use me. When I learn something new (a birthday, a trip, a renewal), I'll ask before I add it.

## Step 6: The menu

End every setup with this menu, then stop and wait.

```
You're set up. Which of these do you want first?

YOUR INBOX
  1. Tell me about my inbox (then clean it up)
  2. What happened this week?
  3. What have I missed? (bills, renewals, RSVPs, replies owed)
  4. Triage my inbox

YOUR DAYS
  5. Set up my daily digest

YOUR PEOPLE AND PLANS
  6. Gifts, trips and research (try: "Christmas gifts for my family")
  7. Convene a boardroom council on something you're stuck on

Pick a number, or a few. Everything I make goes into your outputs folder.
```

Mark any item that cannot work with today's connections, using `connections.md`: 1 to 4 need Mail; 5 needs Mail or Calendar; 6 needs Web search; 7 needs nothing. Put `(needs Mail)` after the item. Never hide items.

Run whatever they pick by following that skill. Several picks: one at a time, asking before the next. Save their picks into `about-me.md` section 3.

---

## Never

- Connect, authorize or install a tool.
- Change anything in their mail, calendar or files.
- Save anything about another person's health, money, relationships or legal matters.
- Save web research they have not confirmed.
- Ask more than four questions in one setup run.
