---
name: boardroom-council
order: 7
description: Convene a council of five advisers, chosen to fit the problem, who each give their honest take on something the person is struggling with, then a synthesis and a recommended next step. Works on anything personal: 'my kids won't wake up for school', a big purchase, a move, a family decision, what to do next in life. Uses what it knows about the person's life to make the advice specific. Use when someone says 'boardroom council', 'convene a council', 'I'm stuck on...', 'help me decide', or picks 7 from the menu.
---

# boardroom-council

Five sharp perspectives on one problem, in about three minutes. Needs no connectors.

## Step 1: Get the problem

If they have not said it, ask once:

> What are you struggling with? A sentence or two is enough. Add what you've already tried if you like.

Do not ask follow-up questions before convening. The council can ask its own.

If `about-me.md` exists, read it: their people (ages matter: a 9-year-old and a 15-year-old are different problems), their week, what's coming up. If Calendar is connected and the problem involves time ("we never have family dinner"), read the next two weeks of calendar too. The council uses these facts by name. Advice that could have been given to anyone is a failed council.

## Step 2: Pick the council

Choose **five** advisers who will genuinely disagree. Mix them:

- At least one domain expert for the problem.
- At least one from a completely different field, who will see it sideways.
- At least one who will challenge the premise of the question.
- Use real public figures, historical figures, or clearly described archetypes ("a veteran ER nurse", "a teenage sleep researcher"). Real people speak as a respectful interpretation of their public views, never with invented quotes presented as real.

Show the council first, one line each, saying **why they are in the room**:

```
YOUR COUNCIL
  1. A paediatric sleep scientist: teenage body clocks are the likely culprit.
  2. A drill sergeant: knows how to get people moving at 5 a.m.
  3. Marie Kondo: the morning might be cluttered before it starts.
  4. A behavioural economist: incentives and defaults.
  5. Your kids (yes, them): what's in it for them to get up?
```

Ask: "Want to swap anyone before they start?" If they say go, or say nothing new, carry on.

## Step 3: The council speaks

Each adviser, in turn, 60 to 90 words, and each must use at least one real fact from the profile or calendar ("With Leo at hockey three mornings a week..."):
- Their read of what is really going on.
- One specific thing they would do.
- Where they disagree with an earlier adviser, if they do.

Keep each voice distinct. No adviser simply agrees with the last one.

## Step 4: Synthesis

```
WHERE THEY AGREE
  ...
WHERE THEY SPLIT
  ...
WHAT I'D DO FIRST (one step, this week)
  ...
YOUR 7-DAY EXPERIMENT
  The first step as a small trial with a start date that fits their calendar,
  what to try each day, and how they'll know by next week if it worked.
THE QUESTION ONLY YOU CAN ANSWER
  ...
```

200 words.

## Wow move: make it happen

After the synthesis, offer the thing that turns advice into action, specific to the problem: a draft message to the family explaining the experiment (in their voice from `my-voice.md`), a calendar reminder they can add, or a one-page plan to stick on the fridge. One offer, the most useful one.

## Step 5: Save it, and offer to make it reusable

{{#claude}}
Save to `outputs/YYYY-MM-DD-boardroom-council-[topic].md` (no folder reachable, e.g. in a browser or on a phone: just leave it in the chat).
{{/claude}}
{{#chatgpt}}
Save to `outputs/YYYY-MM-DD-boardroom-council-[topic].md`.
{{/chatgpt}}

{{#claude}}
Then offer: "If there's a problem you'll bring back again (the kids' mornings, a renovation, a decision with your partner), I can turn this council into your own skill, with the same five advisers every time. Want that?" On a yes:
1. Write a short skill for them in `outputs/skills/[name]/SKILL.md`: frontmatter with `name` and a `description` naming when to use it, then the five advisers, why each is there, and the format from Steps 3 and 4.
2. If you can run code or make a zip, also save `outputs/skills/[name].zip` containing that folder.
3. Tell them in two lines: "Your skill is in your outputs folder. To add it, click Customize in the sidebar, then Skills, then upload the zip." If you could not make the zip, say: "Your facilitator will help you zip and upload it."
{{/claude}}
{{#chatgpt}}
Then offer: "If there's a problem you'll bring back again (the kids' mornings, a renovation, a decision with your partner), I can turn this council into your own prompt, with the same five advisers every time. Want that?" On a yes:
1. Write a short prompt file named `11-[name]-council.md`: one line on when to use it, then the five advisers, why each is there, and the format from Steps 3 and 4.
2. Give it as a download and say: "Add this file to your Chief of Staff project's files. Then say '[name] council' any time and I'll convene the same five."
{{/chatgpt}}

## Never

- Present a real person's simulated view as something they actually said.
- Give medical, legal, or financial advice as fact. An adviser can say "see a doctor about this", and should when it matters.
- Mock the person or the problem. Light humour is fine.
