#!/usr/bin/env python3
"""Synthetic tests for make_packs.py and tally.py. No real arm output."""

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import make_packs
import tally

ARMS = ["arm-one", "arm-two", "arm-three", "arm-four"]
ITEMS = ["item-a", "item-b"]


def write_fixture(root):
    corpus, outputs = root / "corpus", root / "outputs"
    corpus.mkdir()
    for item in ITEMS:
        (corpus / f"{item}.md").write_text(
            "---\n"
            f"id: {item}\n"
            "genre: test note\n"
            'writer_intent: "test"\n'
            "facts:\n"
            '  - fact: "The meeting is on Monday."\n'
            "    certainty: certain\n"
            "    actor: writer\n"
            "---\n\n"
            "We are thrilled to confirm the meeting is on Monday.\n",
            encoding="utf-8")
    for arm in ARMS:
        (outputs / arm).mkdir(parents=True)
        for item in ITEMS:
            header = f"Output from {arm}\n" if arm == "arm-one" else ""
            (outputs / arm / f"{item}.txt").write_text(
                f"{header}The meeting is on Monday. ({item})\n", encoding="utf-8")
    return corpus, outputs


def label_for(mapping, arm):
    return next(label for label, name in mapping.items() if name == arm)


class PackTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        self.corpus, self.outputs = write_fixture(root)
        self.out = root / "packs"
        self.key = make_packs.build(self.outputs, self.corpus, self.out,
                                    seed=42, judges=2, auditors=2)

    def tearDown(self):
        self.tmp.cleanup()

    def test_packs_hide_arm_names_and_record_removed_lines(self):
        for pack in self.out.glob("*.md"):
            text = pack.read_text(encoding="utf-8")
            for arm in ARMS:
                self.assertNotIn(arm, text, pack.name)
        self.assertEqual(
            self.key["removed_lines"]["arm-one"]["item-a"],
            ["Output from arm-one"])

    def test_same_seed_reproduces_key(self):
        again = make_packs.build(self.outputs, self.corpus,
                                 Path(self.tmp.name) / "packs2",
                                 seed=42, judges=2, auditors=2)
        self.assertEqual(self.key, again)

    def test_every_item_maps_all_arms_once(self):
        for judge in self.key["judges"].values():
            for question in judge.values():
                for mapping in question.values():
                    self.assertEqual(sorted(mapping.values()), sorted(ARMS))
                    self.assertEqual(sorted(mapping), ["A", "B", "C", "D"])


class TallyTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        corpus, outputs = write_fixture(root)
        self.key = make_packs.build(outputs, corpus, root / "packs",
                                    seed=7, judges=1, auditors=1)
        self.ballots = []
        for item in ITEMS:
            send = self.key["judges"]["judge-1"]["would_send"][item]
            read = self.key["judges"]["judge-1"]["reads_human"][item]
            self.ballots.append({"item": item, "judge": "judge-1",
                                 "question": "would_send",
                                 "pick": label_for(send, "arm-one")})
            self.ballots.append({"item": item, "judge": "judge-1",
                                 "question": "reads_human", "pick": "tie"})
        self.ballots[2]["pick"] = "none"  # second would_send ballot
        self.audits = []
        for item in ITEMS:
            mapping = self.key["auditors"]["auditor-1"][item]
            for arm in ARMS:
                row = {"item": item, "auditor": "auditor-1",
                       "label": label_for(mapping, arm),
                       "dropped": 0, "changed_strength": 0,
                       "added_invented": 0, "actor_changed": 0}
                if arm == "arm-two":
                    row["added_invented"] = 1
                    row["dropped"] = 2
                self.audits.append(row)

    def tearDown(self):
        self.tmp.cleanup()

    def test_counts_shares_and_categories(self):
        results = tally.tally(self.key, self.ballots, self.audits)
        one = results["arms"]["arm-one"]
        two = results["arms"]["arm-two"]
        self.assertEqual(one["would_send_picks"], 1)
        self.assertEqual(one["would_send_share"], 0.5)
        self.assertEqual(one["meaning_total"], 0)
        self.assertEqual(one["rewrites_zero_changes"], 2)
        self.assertEqual(two["meaning_total"], 6)
        self.assertEqual(two["meaning_per_rewrite"], 3.0)
        self.assertEqual(two["categories"]["added_invented"], 2)
        self.assertEqual(two["rewrites_with_invented"], 2)
        self.assertEqual(results["ballot_totals"]["would_send"]["none"], 1)
        self.assertEqual(results["ballot_totals"]["reads_human"]["ties"], 2)
        table = tally.markdown_table(results)
        self.assertIn("| arm-one | 1/2 (50.0%) |", table)
        self.assertIn("No detector was run", table)
        json.dumps(results)  # results must stay JSON serialisable

    def test_bad_pick_rejected(self):
        bad = [dict(self.ballots[0], pick="Z")]
        with self.assertRaises(ValueError):
            tally.tally(self.key, bad, self.audits)

    def test_duplicate_ballot_rejected(self):
        with self.assertRaises(ValueError):
            tally.tally(self.key, self.ballots + [self.ballots[0]], self.audits)

    def test_missing_audit_rejected(self):
        with self.assertRaises(ValueError):
            tally.tally(self.key, self.ballots, self.audits[:-1])

    def test_negative_count_rejected(self):
        bad = [dict(row) for row in self.audits]
        bad[0]["dropped"] = -1
        with self.assertRaises(ValueError):
            tally.tally(self.key, self.ballots, bad)


if __name__ == "__main__":
    unittest.main()
