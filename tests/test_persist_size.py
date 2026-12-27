"""Exercise the persist size check with real, disposable Git histories."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

CHECK = Path(__file__).resolve().parents[1] / "skills/persist/scripts/check_size.py"


class SizeCheckTest(unittest.TestCase):
    def setUp(self):
        sandbox = tempfile.TemporaryDirectory()
        self.addCleanup(sandbox.cleanup)
        self.repo = Path(sandbox.name)
        self.git("init", "-q", "-b", "main")
        self.git("config", "core.hooksPath", "unused-hooks")
        self.git("config", "commit.gpgSign", "false")
        self.git("commit", "-qm", "Start", "--allow-empty")
        self.git("switch", "-qc", "feature")

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.repo)

    def stage(self, filename, lines, text="line"):
        (self.repo / filename).write_text((text + "\n") * lines)
        self.git("add", "--", filename)

    def check(self, *args, base="main", status=0):
        result = subprocess.run(
            [sys.executable, str(CHECK), base, *args],
            cwd=self.repo, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, status, result.stderr + result.stdout)
        return result.stdout

    def test_accumulated_small_commits_and_next_staged_change(self):
        for i in range(4):
            self.stage(f"part {i}", 150)
            self.git("commit", "-qm", f"Part {i}")
        self.stage("one more", 1)
        before = self.git("status", "--porcelain")
        self.assertIn("Committed PR: 600 changed lines", self.check())
        self.assertIn("601", self.check("--staged", status=1))
        self.assertEqual(before, self.git("status", "--porcelain"))
        self.git("commit", "-qm", "Cross the limit")
        self.stage("one more", 0)
        self.assertIn("601", self.check(status=1))
        self.assertIn("Proposed PR: 600 changed lines", self.check("--staged"))

    def test_commit_and_pr_warnings_precede_the_limit(self):
        for lines in (199, 200, 399, 400, 10000):
            with self.subTest(lines=lines):
                self.stage("feature", lines)
                output = self.check("--staged", status=1 if lines > 600 else 0)
                self.assertEqual("independently reversible" in output, lines >= 200)
                self.assertEqual("lines remaining" in output, 400 <= lines <= 600)

    def test_renames_and_binary_files(self):
        self.stage("original", 1000)
        self.git("commit", "-qm", "Shared content")
        self.git("branch", "-f", "main")
        self.git("mv", "original", "renamed file")
        self.stage("binary", 750, text="\x00")
        output = self.check("--staged")
        self.assertIn("Proposed PR: 0 changed lines", output)
        self.assertIn("1 binary", output)

    def test_count_additions_and_deletions_once_against_the_merge_base(self):
        self.stage("old", 301)
        self.git("commit", "-qm", "Shared content")
        self.git("branch", "-f", "main")
        self.stage("old", 300, text="replacement")
        (self.repo / "old").write_text("unstaged\n")
        self.assertIn("601", self.check("--staged", status=1))

    def test_base_advances_and_stacked_branch_has_its_own_limit(self):
        self.stage("part", 450)
        self.git("commit", "-qm", "First part")
        self.git("branch", "first")
        self.stage("other", 200)
        self.git("commit", "-qm", "Second part")
        self.git("switch", "-q", "main")
        self.stage("unrelated", 700)
        self.git("commit", "-qm", "Advance base")
        self.git("switch", "-q", "feature")
        self.assertIn("650", self.check(status=1))
        self.assertIn("200", self.check(base="first"))

    def test_unknown_base_is_an_error(self):
        self.check(base="missing", status=2)
