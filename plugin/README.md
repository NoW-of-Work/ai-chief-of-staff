# AI Chief of Staff

An AI chief of staff for one leader, by [The NoW of Work](https://www.nowofwork.com). It writes a morning brief, preps you for the meetings that matter, turns recorded calls into action items, triages your inbox, keeps a ledger of open promises and a record of closed decisions, and runs a Monday review. Everything it knows lives in plain text files you own.

It drafts. It never sends. Every reply and follow-up waits in a file until you copy it out yourself.

## Get started

In Claude Code:

```bash
/plugin install ai-chief-of-staff --marketplace NoW-of-Work/ai-chief-of-staff
```

Once it's installed, say **"run onboarding"**. It reads your calendar and mail, drafts a picture of who you are and what you're working on, then asks only what no tool can tell it. Setup takes about ten minutes.

## What it does

| Skill | When | What you get |
|---|---|---|
| `welcome` | First run | What the system does, what it needs, what it will never do |
| `onboarding` | Once, at setup | A filled-in workspace, built from your calendar and mail rather than a questionnaire |
| `morning-brief` | Every morning | Under 400 words: priorities, meetings that need something, open loops, drafts waiting on a yes |
| `meeting-prep` | Before a meeting that matters | Who, why, what happened last time, what's open both ways, three questions, the risks |
| `transcript-to-actions` | After a recorded call | Decisions, action items with owners, commitments for the ledger |
| `daily-transcript-sweep` | Daily | Yesterday's recorded meetings turned into actions without being asked |
| `end-of-day-close` | End of day | What moved, what came in, and a draft of tomorrow for you to approve |
| `weekly-review` | Monday | What slipped, where the time went, drift against what you said you're not doing |
| `inbox-triage` | Twice a working day | Mail cut to what needs a person, with replies drafted |
| `chase` | Weekly | What you're owed and haven't been given, with at most three drafted nudges |
| `decision-brief` | When a decision is due | The options and their costs, your own filters, a recommendation |
| `recall` | On demand | An answer from your own record, with the file it came from |
| `connection-check` | Weekly | Which tools are connected, and which quietly broke |
| `health-check` | Monthly | Whether the workspace is actually set up, with one honest verdict |

## What it reads, writes and sends

- **Reads:** only the tools you have already connected to Claude yourself, such as your mail, calendar, files and meeting transcripts. It has no connectors, servers or network calls of its own.
- **Writes:** plain text (Markdown) files in a workspace folder you choose: briefs, the promises ledger, decision records, person notes and drafts.
- **Sends:** nothing. It does not send mail, accept or move calendar events, or change anything in a connected account. No data leaves your Claude session except through the tools you connected.

## Where it runs

Claude Cowork, Claude Code and claude.ai. It works best where it can read and write a folder of files (Cowork or Claude Code). A ChatGPT edition is built from the same source: see the [full repository](https://github.com/NoW-of-Work/ai-chief-of-staff).

## Licence

MIT. See the repository's `LICENSE` file.
