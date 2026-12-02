# connections.md — what Claude can reach

> Written by `setup`, re-checked whenever you say "check my connections". Every skill reads this before it reports that something is empty, so it can tell "nothing there" apart from "I cannot see it".

| Capability | Status | Provider | Last checked |
|-----------|--------|----------|--------------|
| Mail | unknown | | |
| Calendar | unknown | | |
| Files | unknown | | |
| Web search | unknown | | |

**Status values.** `connected`: a read worked today. `missing`: no tool for this. `failing`: a tool is there but the read errored or came back empty when it should not have.

## Not connected yet

[Accounts setup found evidence of but cannot reach, e.g. a second email address, iCloud calendar. With one line on how to add each, where that is possible.]

## Which skills need what

| Skill | Needs |
|-------|-------|
| inbox-cleanup, inbox-triage, what-did-i-miss, last-week | Mail |
| daily-digest | Mail or Calendar (both is best) |
| gifts-and-research | Web search (Mail makes it personal) |
| boardroom-council | Nothing |
