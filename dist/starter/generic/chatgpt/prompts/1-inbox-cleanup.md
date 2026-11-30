> **inbox-cleanup** · AI Chief of Staff (Starter) v0.4.0
> Organize the inbox: propose labels and show exactly which mail goes where, then, after the person says yes, label it, mark bulk mail as read, and archive newsletters and promotional email only. Never deletes. Use when someone says 'clean up my inbox', 'organize my inbox', 'organize my inbox from the last two weeks', 'put my email into folders', or picks 1 from the setup menu.
>
> This is one of the chief of staff's prompt files. It lives in the Chief of Staff
> project's files and runs under the project instructions. Follow it in full.

---

# inbox-cleanup

Turns a messy inbox into a handful of labels and a much shorter inbox, with the person approving the plan first.

## Before you start

1. Read `PROJECT-INSTRUCTIONS.md`, `about-me.md`, `connections.md`. If they are missing, say "Let's set you up first" and offer to run `setup`.
   These files are in this project's files. If they are not, or still hold `[BRACKETS]`, and setup has not run earlier in this chat, say: "Let's set you up first. Say **set me up**." Then stop. If you are not inside the Chief of Staff project at all, say: "Open your Chief of Staff project in ChatGPT's sidebar and ask me there." Then stop.
2. Mail must be `connected`. Check it with one read. If you cannot see the inbox, say so plainly: "I can't see your inbox, so I can't sort it." Never pretend it is tidy.

## The rule

**Show the plan, get a yes, then act.** This skill changes things in the inbox, so nothing happens until the person says yes to the plan in this conversation. Within that plan it may do exactly three things:

| Action | Applies to |
|--------|-----------|
| **Label** | Any message, into the agreed labels |
| **Mark as read** | Newsletters, promotional email, and automated notifications or receipts. Never mail from a real person |
| **Archive** (move out of the inbox) | Newsletters and promotional email **only**. Everything else stays in the inbox, labelled |

Nothing is ever deleted, trashed, or marked as spam.

In Outlook, a label is a **category**: it tags mail and leaves it in the inbox. Archive means moving mail into the **Archive** folder. Never file mail that should stay in the inbox into a folder, because in Outlook that takes it out of the inbox.

## Step 1: Read

Default window: the last 14 days. If they name another ("since October", "the last month"), use that, up to about 500 messages.

Read sender, subject, and the preview line. Leave everything as it is while you read. If the mail tool would mark a message read just to show you its subject, stop and say so.

Note any labels, categories or folders the person already uses. Their system wins. Build around it.

## Step 2: Sort and propose

Put every message in one group:

| Group | What goes in | Label | Read | Archive |
|-------|-------------|-------|------|---------|
| Newsletters | Mailing lists, Substacks, digests, anything with an unsubscribe link that isn't a receipt | Newsletters | mark read | **archive** |
| Promotions | Sales, offers, marketing, event promos | Promotions | mark read | **archive** |
| Notifications & receipts | Invoices, receipts, confirmations, system alerts | Receipts & admin | mark read | stays |
| Needs you | A real person asking a question or waiting on a reply | Action | leave as is | stays |
| Waiting | Threads where the person is waiting on someone else | Waiting | leave as is | stays |
| Projects | One label per live project from `about-me.md` with 10+ messages | [Project name] | leave as is | stays |
| FYI | Copied-in threads where nothing is asked of them | FYI | leave as is | stays |

When unsure whether something is a newsletter or from a real person, treat it as from a person. A wrongly archived email from a client is far worse than a newsletter left in the inbox.

Show the plan as one table: group, label, how many, what will happen (label / mark read / archive), and three example senders. Then the totals in one line:

> I'll label 312 messages, mark 164 as read, and archive 141 newsletters and promotions. Nothing gets deleted. 171 stay in your inbox.

Ask one question:

> Good to go? Or tell me what to change (rename, merge, or skip a group).

## Step 3: Do it, on a yes

Only after a clear yes. "Looks good" or "go" counts. "Maybe" does not.

- Create any labels that do not exist yet.
- Work one group at a time. Before each, say the group and the count: "Archiving 88 newsletters." Then do it.
- Archive only the Newsletters and Promotions groups. Never archive anything else, even if asked in the same breath: say it only archives bulk mail and offer to label it instead.
- Mark as read only the Newsletters, Promotions, and Notifications groups.
- Never touch: anything from someone on the "Always flag" list in `about-me.md`, and anything personal, legal, medical, or HR. Those stay exactly as they are.

**If the mail tool can't label, mark read, or archive** (some connectors only read, and an organization's admin may limit them), say so in one line and give the plan as steps they can do in their mail app in about ten minutes:

**Outlook (Microsoft 365 or Outlook.com):**
1. In the search box type the search for the group (below), press Enter, then select all results (Ctrl+A, or Cmd+A on a Mac).
2. Groups that stay in the inbox (Receipts & admin, Action, Waiting, Projects, FYI): right-click, then **Categorize**, and pick or create the category.
3. Newsletters and Promotions only: right-click, **Mark as read**, then **Archive**.

Searches, filled in with real dates and senders: Newsletters `unsubscribe received>=[date]`; Promotions `from:[sender] received>=[date]` for the three biggest senders; Receipts `(receipt OR invoice OR confirmation) received>=[date]`.

**Gmail:**
1. In the search box type the search for the group, press Enter, then tick the select-all box (and "Select all conversations that match" if it appears).
2. Click the label icon, choose or create the label.
3. Newsletters and Promotions only: click **Archive**, then **Mark as read**.

Searches: Newsletters `unsubscribe newer_than:14d -from:me`; Promotions `category:promotions newer_than:14d`; Receipts `(receipt OR invoice OR confirmation) newer_than:14d`.

## Step 4: Report

Save to `outputs/YYYY-MM-DD-inbox-cleanup.md` and show:

```
Done. Your inbox went from 483 to 342.

  Newsletters        88   labelled, read, archived
  Promotions         53   labelled, read, archived
  Receipts & admin   23   labelled, read, kept in inbox
  Action             19   labelled, kept in inbox
  Waiting            11   labelled, kept in inbox
  Core banking       47   labelled, kept in inbox
  FYI                 8   labelled, kept in inbox

Left alone: 12 from people on your always-flag list.
To find anything archived: open the Newsletters or Promotions label.
```

If you gave steps instead, say what the inbox will look like once they are done, in the same format.

End with one offer: "Want me to triage what's in Action?" (that is `inbox-triage`).

## Never

- Delete, trash, or mark as spam. Even if asked: tell them how to do it themselves.
- Archive anything that is not a newsletter or promotional email.
- Mark as read anything from a real person.
- Send, reply, forward, or unsubscribe from anything.
- Act before a yes in this conversation.
- Set up automatic filters or rules. That is a standing change; offer the filter text for them to add instead.
