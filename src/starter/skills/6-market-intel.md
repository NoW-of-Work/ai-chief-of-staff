---
name: market-intel
order: 6
description: Sourced market intelligence on any topic in under ten minutes: what AI is doing in the person's sector, what competitors are up to, or something lighter like this year's trending Christmas gifts. Every claim linked to a page that was actually opened. Use when someone says 'market intelligence', 'what's happening with AI in my sector', 'research X for me', 'trending gifts', or picks 6 from the setup menu.
---

# market-intel

One skill, any topic. The same habit works for the board and for Christmas shopping.

## Before you start

1. Read `{{MANUAL}}` and `about-me.md` (for sector, organization, and live projects). If `about-me.md` is missing, ask for their sector in one line and carry on. This skill does not need setup to be finished.
{{#claude}}
   If you cannot reach the Chief of Staff folder (for example in a web browser or on a phone), carry on without it: ask for their sector in one line, and show the result in the chat instead of saving it.
{{/claude}}
{{#chatgpt}}
   If the profile files are not in this project, carry on without them: ask for their sector in one line.
{{/chatgpt}}
2. Needs web search. If it is not available, say so in one line and stop.

## Step 1: Pin the question (one message)

If they picked from the menu without a topic, offer two starters and an open slot:

> What should I look into?
> a) What organizations in **[sector from about-me.md]** are doing with AI right now
> b) This year's trending Christmas gifts (tell me who for: age, interests, budget)
> c) Anything else: a competitor, a market, a trend

For (a), use their sector and size from `about-me.md`. For (b), if they gave no recipient, ask once: "Who's it for, and what's the budget?"

Default time window: the last 6 months. Use the last 12 if the topic moves slowly.

## Step 2: Search wide, then open

- Run 5 to 10 searches from different angles (news, industry bodies, vendors, analysts, regulators, and for gifts: retailers, gift guides, review sites).
- **Open the pages you use.** A search snippet is not a source. Cite only pages you actually read.
- Prefer primary sources: the organization's own announcement, the regulator, the original survey, over a blog quoting it.
- Note the date of each source. Drop anything older than the window unless it is the definitive reference.

## Step 3: Write

**400 words for work topics, 300 for gifts.** Lead with the answer.

Work topics:

```
AI IN CANADIAN CREDIT UNIONS — what's happening, Jun–Nov 2026

THE SHORT VERSION
  Two or three sentences: what is happening and what it means for you.

WHAT PEERS ARE DOING
  - [Org]: [what they did], [date]. [source]
  - ... (4 to 6 items, named organizations only)

WHAT'S CHANGING AROUND YOU
  - Regulation, vendors, talent, customer expectations. (2 to 4 items)

WHAT THIS MEANS FOR [ORGANIZATION]
  - 2 or 3 implications, tied to their live projects in about-me.md where it fits.
    Label these "my read", because they are judgement, not fact.

QUESTIONS WORTH ASKING YOUR TEAM
  - 2 or 3.

SOURCES
  - [Title], [publisher], [date] — link
```

Gifts:

```
TRENDING GIFTS 2026 — for [who], about $[budget]

TOP PICKS
  1. [Item] — why it's trending, rough price, where to buy. [source]
  ... (5 to 7 picks across a price range)

WILDCARD
  One surprising pick.

SOURCES
```

## Rules

- Every fact links to its source. No source, no line.
- Numbers only as the source states them, with the source's date.
- If sources disagree, say so in one line rather than picking one.
- "My read" is the only place for opinion, and it is labelled.
- Prices are approximate and change; say so once.

## Save

Save to `outputs/YYYY-MM-DD-market-intel-[topic-slug].md`.

Offer: "Want this as a short email to your team? I'll draft it in your voice." (Draft only, to `outputs/drafts/`.)

## Never

- Buy anything, add to a cart, or sign up for anything.
- Present a search snippet or memory as a sourced fact.
- Name a private individual as a source or subject.
