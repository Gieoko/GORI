import unittest
from pathlib import Path
from relay import split, collect, read


class TestRelay(unittest.TestCase):
    def setUp(self):
        self.note = read(Path(__file__).with_name("issue-1.json"))
        tasks = split(self.note)
        self.a, self.b = [dict(t, reviewer="demo-" + r, decision="support",
                               reasoning="Synthetic test only") for r, t in tasks.items()]

    def test_two(self):
        self.assertEqual(collect(self.note, [self.b, self.a])["status"], "maintainer_check")

    def test_missing(self):
        self.assertEqual(collect(self.note, [self.a])["missing"], ["reader"])

    def test_objection(self):
        for decision in ("change", "uncertain"):
            result = collect(self.note, [dict(self.a, decision=decision), self.b])
            self.assertEqual(result["status"], "needs_attention")
            self.assertEqual(result["reviews"]["source"]["decision"], decision)

    def test_revision(self):
        with self.assertRaises(ValueError):
            collect(dict(self.note, body="Updated"), [self.a])

    def test_invalid(self):
        for change in [dict(reviewer="gieoko"), dict(reviewer="DEMO-READER"),
                       dict(role="reader"), dict(reasoning=" "), dict(minutes=-1),
                       dict(decision="accept"), dict(prompt="different")]:
            with self.subTest(change=change), self.assertRaises(ValueError):
                collect(self.note, [self.b, dict(self.a, **change)])
