"""Test the public CLI from a directory outside the Skill."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


sys.path.insert(0, str(ROOT / "scripts"))
from check import check, revision


class ContractTest(unittest.TestCase):
    def setUp(self):
        self.rows = json.loads((ROOT / "assets/results.json").read_text(encoding="utf-8"))
        for row in self.rows:
            row.update(status="pass", evidence="test fixture", reviewer="test reviewer")

        contract = json.loads((ROOT / "assets/contract.json").read_text(encoding="utf8"))
        self.rows[1].update(role="human", reviewedAt="2026-12-25T10:00:00Z",
                            revision=revision(contract, self.rows, ROOT / "assets"))

    def test_traceability(self):
        contract = json.loads((ROOT / "assets/contract.json").read_text(encoding="utf8"))
        contract["cases"][0]["story"] = "unknown"
        with self.assertRaisesRegex(ValueError, "unknown story"):
            check(contract, self.rows, ROOT / "assets")
        contract["stories"].append(dict(contract["stories"][0], id="unknown"))
        contract["cases"][1]["story"] = "unknown"
        with self.assertRaisesRegex(ValueError, "without acceptance"):
            check(contract, self.rows, ROOT / "assets")

    def test_changed_file(self):
        contract = json.loads((ROOT / "assets/contract.json").read_text(encoding="utf8"))
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "review.md"
            path.write_text("before")
            self.rows[1]["revision"] = revision(contract, self.rows, Path(tmp))
            path.write_text("after")
            self.assertEqual(check(contract, self.rows, Path(tmp))[0], ["A2: stale review"])

    def test_manual(self):
        for field, value in (("role", "agent"), ("reviewer", "AI 自测"), ("reviewedAt", "bad")):
            with self.subTest(field=field):
                before = self.rows[1][field]
                self.rows[1][field] = value
                self.verify(2)
                self.rows[1][field] = before

    def test_stale_evidence(self):
        self.rows[0]["evidence"] = "changed"
        self.verify(1)

    def test_rejected(self):
        self.rows[1]["status"] = "fail"
        self.verify(1)

    def verify(self, expected):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "records.json"
            path.write_text(json.dumps(self.rows), encoding="utf-8")
            run = subprocess.run([sys.executable, str(ROOT / "scripts/check.py"),
                                  str(ROOT / "assets/contract.json"), str(path)],
                                 cwd=tmp, capture_output=True)
            self.assertEqual(run.returncode, expected, run.stderr)

    def test_complete(self):
        self.verify(0)

    def test_failed_or_pending(self):
        for status in ("fail", "pending"):
            self.rows[0]["status"] = status
            self.verify(1)

    def test_missing_case(self):
        self.rows.pop()
        self.verify(2)

    def test_duplicate_case(self):
        self.rows.append(self.rows[0])
        self.verify(2)

    def test_unexpected_case(self):
        self.rows[0]["id"] = "A9"
        self.verify(2)

    def test_missing_evidence(self):
        self.rows[1]["evidence"] = " "
        self.verify(2)

    def test_missing_reviewer(self):
        for row in self.rows:
            with self.subTest(case=row["id"]):
                name = row.pop("reviewer")
                self.verify(2)
                row["reviewer"] = name


if __name__ == "__main__":
    unittest.main()
