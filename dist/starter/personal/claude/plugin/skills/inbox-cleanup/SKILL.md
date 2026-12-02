---
name: inbox-cleanup
description: "Clean up a personal inbox: show what is filling it, propose labels built around the person's life (family, school, travel, home, orders), then, after a yes, label it, mark bulk mail read and archive newsletters and promotions only. Finds real mail buried under the noise and the senders they never open. Never deletes. Also gives a read-only overview of the inbox and its main groups. Use when someone says 'tell me about my inbox', 'summarize my inbox', 'what's in my inbox', 'clean up my inbox', 'organize my inbox', 'my inbox is a mess', 'put my email into folders', or picks 1 from the menu."
---

# inbox-cleanup

Turns a cluttered personal inbox into a short one, with labels that match their life. The person approves the plan first.

## Before you start

1. Read `CLAUDE.md`, `about-me.md`, `connections.md`. If missing, offer `setup`.
   These files live in the Chief of Staff folder on the person's computer. If you cannot reach that folder (for example in a web browser or on a phone), say: "I need your Chief of Staff folder, which is on your computer. Open Claude's desktop app, click New, and choose that folder under **Project or folder**." Then stop.
2. Mail must be `connected`. Check with one read. If you cannot see the inbox: "I can't see your inbox, so I can't sort it." Never pretend it is tidy.

## The rule

**Show the plan, get a yes, then act.** Within an approved plan you may do exactly three things:

| Action | Applies to |
|--------|-----------|
| **Label** | Any message, into the agreed labels |
| **Mark as read** | Newsletters, promotions, automated notifications and receipts. Never mail from a real person |
| **Archive** | Newsletters and promotions **only** |

Nothing is ever deleted, trashed, marked as spam or unsubscribed. In Outlook a label is a **category** and archive means the **Archive** folder; never move other mail into a folder.

## Step 1: Read

Default window: the last 30 days, up to about 500 messages. Use theirs if they name one. Read sender, subject and preview. Note labels or folders they already use: their system wins.

## Step 2: Sort, using their life

Build labels from `about-me.md`, not a generic list. If they have kids in school, there is a school label named for it. If a trip is coming, there is a label for it.

| Group | What goes in | Label (example) | Read | Archive |
|-------|-------------|-------|------|---------|
| Newsletters | Mailing lists, Substacks, digests | Newsletters | mark read | **archive** |
| Promotions | Sales, offers, marketing | Promotions | mark read | **archive** |
| Orders & receipts | Order confirmations, shipping, receipts | Orders | mark read | stays |
| Home & bills | Utilities, insurance, property, renewals | Home | leave | stays |
| Kids & school | School, teams, activities, camps | School & activities | leave | stays |
| Travel | Bookings, itineraries, loyalty programs | Travel: [trip] | leave | stays |
| Family & friends | Real people they know | Family & friends | leave | stays |
| Needs you | Anyone waiting on a reply | Action | leave | stays |

When unsure whether something is bulk mail or from a person, treat it as a person.

## Wow move: show them their inbox

Before the plan, show three things they have never seen about their own inbox:

```
YOUR INBOX, LAST 30 DAYS
  1,240 emails. 71% were promotions and newsletters.
  Busiest sender: Indigo (46 emails). You opened 3.

FOUND UNDER THE NOISE
  Jordan's note about the Feb flights (sat in Promotions since Nov 18)
  Leo's hockey schedule change (buried under 12 team-app alerts)

SENDERS YOU NEVER OPEN (30 days)
  Indigo 46 · Sephora 31 · Expedia 28 · Strava 22 · Old Navy 19
  Unsubscribing from these five would cut about 150 emails a month.
```

"Found under the noise" is real mail from a real person or about something time-sensitive that is sitting unread in a bulk folder or under a pile. It is the line people remember. Only include what you actually found.

For opened or not, use read/unread status. If the tool cannot tell, say "sent you 46" and leave out "you opened".

## Overview only: "tell me about my inbox"

If they asked what is in their inbox, or to summarize it, rather than to clean it up: do Steps 1 and 2 and the wow move, then stop. Change nothing. Show the major groups as a short table (group, how many, three example senders, one line on what's in it), then the wow move. End with one line:

> Want me to tidy this up? I'll show you the plan first and change nothing until you say yes.

On a yes, carry on from Step 3.

## Step 3: Propose

One table: group, label, how many, what will happen, three example senders. Then one line:

> I'll label 812 messages, mark 690 as read, and archive 640 newsletters and promotions. Nothing gets deleted. 172 stay in your inbox.

Ask: "Good to go? Or tell me what to change."

## Step 4: Do it, on a yes

Only after a clear yes. Create missing labels. One group at a time, saying the group and count first. Archive only Newsletters and Promotions. Never touch anything from someone on the always-flag list.

**If the tool can't label, mark read or archive**, say so in one line and give the plan as steps for their mail app (about ten minutes):

- **Gmail:** search, select all ("Select all conversations that match" if it appears), label icon, then for Newsletters and Promotions only, Archive and Mark as read. Searches: `unsubscribe newer_than:30d -from:me`; `category:promotions newer_than:30d`; `(receipt OR order OR shipped) newer_than:30d`.
- **Outlook:** search, Ctrl+A or Cmd+A, right-click **Categorize**; Newsletters and Promotions only: **Mark as read**, then **Archive**.

Unsubscribing is theirs to do: for the "never open" senders, tell them the quickest way (Gmail shows an **Unsubscribe** link next to the sender's name at the top of the email).

## Step 5: Report

Save to `outputs/YYYY-MM-DD-inbox-cleanup.md` and show before and after:

```
Done. Your inbox went from 1,240 to 172.

  Promotions         412   labelled, read, archived
  Newsletters        228   labelled, read, archived
  Orders              96   labelled, read, kept
  School & activities 61   labelled, kept
  Travel: Maui        14   labelled, kept
  Family & friends    38   labelled, kept
  Action              11   labelled, kept
```

Then the profile line from `CLAUDE.md` if you learned anything (a trip, a school, a renewal). Offer one next step: "Want me to triage the 11 in Action?"

## Never

- Delete, trash, mark as spam, or unsubscribe.
- Archive anything that is not a newsletter or promotion.
- Mark as read anything from a real person.
- Send, reply or forward.
- Set up automatic filters. Offer the filter text instead.
