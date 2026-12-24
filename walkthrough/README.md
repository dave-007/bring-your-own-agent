# Three people, one poster

**Fictional practice session.** Ada, Ben and Casey are made-up people. These profiles are separate from participant profiles and the repository’s example set.

They want a small market poster whose date can change. Each person answered the starter interview in order, one question at a time. The seven prompts and their short answers are below; each linked JSON file is the exact profile they reviewed.

## Ada · artist

1. **Handle and a little about you?** “ada-sketch; I make bold, hand cut paper illustrations for neighborhood events.”
2. **How comfortable with technology?** “I’m comfortable trying tools when I can see what changed.”
3. **Before agents?** “I sketched layouts on paper and asked friends to mark them up.”
4. **How do you use agents now?** “I use image generation to explore color and poster ideas, then redraw the parts I like.”
5. **Strengths to share?** “I can spot when an image feels lively but the words get lost.”
6. **What would you like to learn or try?** “writing code” and “managing feedback.”
7. **A question you’d like to explore?** “How can I invite useful critique without losing the spark in a drawing?”

[Review Ada’s exact JSON](people/ada-sketch.json).

## Ben · developer

1. **Handle and a little about you?** “ben-builds; I build small web tools for community groups.”
2. **How comfortable with technology?** “I’m at home in code, and still a beginner at visual choices.”
3. **Before agents?** “I wrote scripts, fixed bugs and learned by making tiny projects.”
4. **How do you use agents now?** “I ask agents to draft code, explain errors and suggest tests; I check each change myself.”
5. **Strengths to share?** “I can turn a vague request into a small test and explain what passed.”
6. **What would you like to learn or try?** “image direction” and “managing feedback.”
7. **A question you’d like to explore?** “How do I give an image maker enough direction without prescribing every detail?”

[Review Ben’s exact JSON](people/ben-builds.json).

## Casey · project manager

1. **Handle and a little about you?** “casey-plans; I coordinate a volunteer-run weekend market.”
2. **How comfortable with technology?** “I’m happy to experiment if the steps are clear and the result is useful.”
3. **Before agents?** “I kept meeting notes, owners and dates in shared documents.”
4. **How do you use agents now?** “I use agents to turn messy notes into action lists and follow-up questions.”
5. **Strengths to share?** “I notice when a plan has no owner, deadline or next step.”
6. **What would you like to learn or try?** “writing code” and “image direction.”
7. **A question you’d like to explore?** “Could a tiny tool make it easier to keep event details current?”

[Review Casey’s exact JSON](people/casey-plans.json).

## Ask about this group

**Fictional result, using only the three profiles above.**

Replay prompt:

```text
Use the “Ask about the group” prompt at
https://github.com/dave-007/bring-your-own-agent#ask-about-the-group
on only these fictional files: walkthrough/people/ada-sketch.json,
walkthrough/people/ben-builds.json and walkthrough/people/casey-plans.json.
```

**Distinct learners:** 3 — ada-sketch, ben-builds, casey-plans.

| Learning interest | Distinct learners | Handles |
| --- | ---: | --- |
| writing code | 2 | ada-sketch, casey-plans |
| managing feedback | 2 | ada-sketch, ben-builds |
| image direction | 2 | ben-builds, casey-plans |

**Different priorities:** Ada wants lively art with readable words. Ben wants a clear visual direction and a check he can test. Casey wants an event date volunteers can update without losing track of the next step. Together their strengths could make a poster that is inviting and stays accurate when its date changes.

**Imagined working session:** The profiles suggest these pairings; this dialogue is invented to show how a session might go.

> **Ben:** “Ada, what if the date sits in a bold paper-cut shape? I can make that field editable.”
>
> **Ada:** “A box in the corner could make the poster feel like a form.”
>
> **Casey:** “Which detail must stay readable when the date changes? I can help make that one clear check.”
>
> **Ben:** “Could we try `SAT 14 JUNE` in the shape and check that it stays inside?”
>
> **Ada:** “Yes. Keep the date bold, but make the shape part of the picture. I’ll help direct the eye toward it.”
>
> **Casey:** “Then I’ll turn that into one update task for a volunteer. Let’s try Ada’s shape idea.”

**Concrete change request:** “Move the date into a paper-cut shape at the lower right; keep it editable as `DATE` and leave clear space around it.” **Pass** if replacing `DATE` with `SAT 14 JUNE` leaves the full date legible, inside the shape, and doesn’t cover the event title. **Fail** if any part clips, overlaps the title or becomes too small to read.

### Pair ideas

- Ada and Ben: Ada practices image direction by describing the paper-cut shape; Ben practices turning that direction into an editable field. Each can ask for a revision before they test it.
- Ben and Casey: Ben practices making a small date field; Casey practices checking whether a volunteer can update it and names any missing step. Ben can adjust the field from Casey’s feedback.
- Casey and Ada: Casey practices turning a vague critique into one task; Ada practices directing the eye toward the event details. Casey can say what needs attention, and Ada can choose how to show it.

### One tiny experiment

In **10 minutes**, start with the editable paper-cut date design. Casey asks Ada to change `SAT 14 JUNE` to `SATURDAY 14 JUNE`. Ben keeps the keyboard away and offers verbal help only if asked. **Human-checkable pass:** Ada makes the change herself within 10 minutes, and Casey can read the full date inside the shape without title overlap. If either check fails, ask what to adjust; this is a proposed experiment, not a reported result.
