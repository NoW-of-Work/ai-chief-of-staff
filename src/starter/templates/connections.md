# connections.md — what {{AI}} can reach

> Written by `setup`, re-checked whenever you say "check my connections". Every skill reads this before it reports that something is empty, so it can tell "nothing there" apart from "I cannot see it".

| Capability | Status | Provider | Last checked |
|-----------|--------|----------|--------------|
{{#hook connections-mail-calendar-rows}}
| Mail | unknown | | |
| Calendar | unknown | | |
{{/hook}}
| Files | unknown | | |
| Meeting transcripts | unknown | | |
| Web search | unknown | | |

**Status values.** `connected`: a read worked today. `missing`: no tool for this. `failing`: a tool is there but the read errored or came back empty when it should not have.

## Which skills need what

| Skill | Needs |
|-------|-------|
| inbox-cleanup, inbox-triage, how-i-show-up | Mail |
| last-week, what-did-i-miss, daily-digest | Mail (Calendar and Meeting transcripts make them better) |
| scheduling | Calendar (Mail to draft the reply) |
| work-with-me | Mail or Calendar (Files helps) |
| market-intel | Web search |
| boardroom-council | Nothing |
