import contextlib
import io
import json
import unittest
from datetime import date

import run


class EvalTests(unittest.TestCase):
    def setUp(self):
        self.batch = json.loads((run.HERE / "expected.json").read_text())
        self.group = self.batch["group-poster"]
        self.group["experiment"] = "Try a longer date."

    def check_score(self, code, message):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            self.assertEqual(run.score(self.batch), code)
        self.assertIn(message, output.getvalue())

    def test_blind_inputs(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            run.prompt()
        prompt = output.getvalue()
        self.assertNotIn('"learners": 3', prompt)
        ids = [line.split("|")[2].strip() for line in prompt.splitlines() if line.startswith("|")]
        areas = "ask context discern create delegate collaborate teach".split()
        self.assertCountEqual(ids, [f"{area}-{i}" for area in areas for i in range(1, 4)])
        for name, case in run.inputs().items():
            self.assertEqual(case["handle"], case["profile"]["handle"])
            self.assertNotIn("milestones", case["profile"])
            for row in self.batch[name]:
                self.assertIn(row["id"], ids)
                date.fromisoformat(row["date"])

    def test_reference_and_history(self):
        latest = {}
        for name, case in run.inputs().items():
            for row in sorted(self.batch[name], key=lambda r: r["date"]):
                latest[case["handle"], row["id"]] = row
        goals = {}
        for (handle, skill), row in latest.items():
            if "want-to-learn" in row:
                goals.setdefault(skill, []).append(handle)
        self.assertEqual(goals, self.group["by_skill"])
        self.assertEqual(len(set().union(*goals.values())), self.group["learners"])
        for pair in self.group["pairs"]:
            self.assertEqual(latest[pair["helper"], pair["id"]]["comfortable"], pair["example"])
            self.assertEqual(latest[pair["learner"], pair["id"]]["want-to-learn"], pair["goal"])
        self.check_score(0, "4/4")

    def test_negative_controls(self):
        self.batch["extract-ada"].pop(1)
        self.batch["extract-ben"].append({"id": "teach-1"})
        self.batch["extract-casey"].append({"id": "ask-1"})
        self.group["by_skill"]["create-2"].append("casey-plans")
        self.check_score(1, "0/4")

    def test_missing_goal_is_unknown(self):
        self.batch["extract-casey"][-1]["want-to-learn"] = "A guess"
        self.check_score(1, "extract-casey FAIL")

    def test_unsupported_evidence(self):
        self.group["pairs"][0]["example"] = "Invented"
        self.check_score(1, "group-poster FAIL")

    def test_missing_proposal(self):
        del self.group["experiment"]
        self.check_score(1, "missing experiment")
