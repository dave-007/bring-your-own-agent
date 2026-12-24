# Three people, one poster

**Fictional practice session.** Ada, Ben and Casey are made-up people; these profiles are separate from participant profiles and the repository’s example set.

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

Replay prompt: `Apply the repository’s group prompt to only walkthrough/people/*.json.`

**Distinct learners:** 3 — ada-sketch, ben-builds, casey-plans.

| Learning interest | Distinct learners | Handles |
| --- | ---: | --- |
| writing code | 2 | ada-sketch, casey-plans |
| managing feedback | 2 | ada-sketch, ben-builds |
| image direction | 2 | ben-builds, casey-plans |

**Strengths to combine:** Ada catches when lively art makes the words hard to read; Ben can turn requests into checks; Casey makes sure the date and next step have an owner. Together they can make a poster that looks inviting and stays accurate when its date changes.

**A bit of back-and-forth:** Ben suggests a large date in the corner. Ada worries it will feel like a form pasted over the art. Casey asks which information must stay readable if the date moves. Ada changes her mind: “Let’s keep the date bold, but tuck it into a paper-cut shape that belongs in the picture.” Ben sketches a date field that can change without moving the rest of the layout.

**Concrete change request:** “Move the date into a paper-cut shape at the lower right; keep it editable as `DATE` and leave clear space around it.” **Pass** if replacing `DATE` with `SAT 14 JUNE` leaves the full date legible, inside the shape, and doesn’t cover the event title. **Fail** if any part clips, overlaps the title or becomes too small to read.

### Pair ideas

- Ada and Ben: Ada describes a visual feeling; Ben turns it into a quick readability check.
- Ben and Casey: Ben makes the date field; Casey checks whether a volunteer can update it without disturbing the layout.
- Casey and Ada: Casey brings the event essentials; Ada shows how to fit them into an image with a clear focal point.

### One tiny experiment

In **10 minutes**, Ada and Ben make two poster sketches: one with a fixed date and one with the editable paper-cut date. Casey swaps in `SAT 14 JUNE` on both. **Observable test:** pass if the whole date stays readable and inside its shape on the editable sketch, with no title overlap; otherwise fail. Ask each other what to adjust, then stop at the timer.
