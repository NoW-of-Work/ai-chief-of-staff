> **work-with-me** · AI Chief of Staff (Starter) v0.5.0
> Build a one-page 'Work with me' user manual for the person: how to reach them, when they are at their best, how they like decisions brought to them, what they value, and what frustrates them, drafted from their mail and calendar and confirmed with them. Use when someone says 'build my work with me page', 'user manual for me', 'how to work with me', or picks 5 from the setup menu.
>
> This is one of the chief of staff's prompt files. It lives in the Chief of Staff
> project's files and runs under the project instructions. Follow it in full.

---

# work-with-me

A one-page user manual the person can hand to a new hire, a new boss, or an assistant. Drafted from evidence, finished by them.

## Before you start

1. Read `PROJECT-INSTRUCTIONS.md`, `about-me.md`, `my-voice.md`, `connections.md`. If missing, offer `setup`.
   These files are in this project's files. If they are not, or still hold `[BRACKETS]`, and setup has not run earlier in this chat, say: "Let's set you up first. Say **set me up**." Then stop. If you are not inside the Chief of Staff project at all, say: "Open your Chief of Staff project in ChatGPT's sidebar and ask me there." Then stop.
2. Best with Mail and Calendar. Works with either. With neither, say so and offer to build it from five quick questions instead.
3. If `outputs/` already holds a `how-i-show-up` file, read it. It is good evidence.

## The rule

**Draft it from what they actually do, then let them make it theirs.** A manual that describes the person they wish they were is useless to the people reading it. One page, about 350 words, written in first person in their voice from `my-voice.md`.

## Gather the evidence

| Section | Where it comes from |
|---------|---------------------|
| Best way to reach me | Which channels they reply to fastest; how they reply to calendar invites |
| When I'm at my best | Calendar: protected blocks, meeting-free mornings, hard stop |
| How I like to get information | Sent mail: do they reply to short or long messages faster? Do they ask for bullet points, decks, calls? |
| How to bring me a decision | Mail where they approved or pushed back: what made the difference |
| What I value | Words they repeat, what they praise in others |
| What frustrates me | Patterns where they chase, repeat themselves, or push back |
| What people get wrong about me | Leave blank. Only they can answer this |

Label every line you drew from evidence `(from your mail)` or `(from your calendar)` in the draft, so they can see why you wrote it.

## Draft, then ask two questions

Show the draft. Then ask, in one message:

> 1. What's wrong or missing?
> 2. What do people often get wrong about you?

Fold the answers in. Remove the evidence labels from the final version.

## Final format

```
# Working with [Name]
[Role], [Organization]

## How to reach me
## When I'm at my best
## How I like information
## How to bring me a decision
## What I value
## What frustrates me
## What people sometimes get wrong about me
## How to give me feedback
```

Two or three bullets per section. Plain words. No clichés ("I'm a people person").

## Save

Save to `outputs/work-with-me.md` (no date: this is a living page). If one already exists, show what would change and ask before overwriting.

Offer: "Want a version you can paste into Slack, Teams, or an email signature link?"

## Never

- Publish, share, or send it anywhere.
- Include anything about other people beyond "my team" or "my EA".
- Keep a line the person said is wrong.
