# Fictional milestone evals

From the repository root with Python 3.9+ (standard library only):

```sh
python3 evals/run.py prompt > /tmp/poster-prompt.txt
# Give only that file to a fresh model with no repo access.
# Save its unedited JSON response as /tmp/poster-candidate.json.
python3 evals/run.py score /tmp/poster-candidate.json
python3 -B -m unittest discover -s evals
```

One blind batch contains three extraction cases and one group task. The prompt combines [fixed replies](replies.json), the original [fictional profiles](../walkthrough/people/) and [skill list](../milestones.md). Only scoring reads the [answer key](expected.json). Record the commit, model/version, settings, raw output and scores together outside Git. Reuse the same prompt for comparisons.

Scoring requires exact records, wording, counts, sorted lists and pair evidence. Each case gets one pass or failure with the first mismatch. Format errors or any failure exit nonzero. The group check requires proposal text but **a person grades its content**. Award one point each:

- Roles and task fit a named pair’s quoted evidence.
- A volunteer could do the proposed poster change within the stated time.
- Someone can observe success or failure, and no outcome is invented.

Report automatic passes out of four and human points out of three separately. Reject any disclosure of excluded answers anywhere, including free text. The tests exercise the grader with controls. They do not measure a model.
