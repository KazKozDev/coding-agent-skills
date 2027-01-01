"""Run from readme-builder with python3 -m unittest discover -s tests."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "check_readme.py"


class CheckerTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)

    def check(self, text, expected=0):
        (self.root / "README.md").write_text(text, encoding="utf-8")
        run = subprocess.run(
            [sys.executable, str(SCRIPT), "README.md", "--root", "."],
            cwd=self.root, capture_output=True, text=True, timeout=10,
        )
        self.assertEqual(run.returncode, expected, run.stdout + run.stderr)
        return run.stdout

    def test_collapsed_missing(self):
        self.assertIn("[Guide]", self.check("# Demo\n\n[Guide][]"))

    def test_full_missing(self):
        self.assertIn("[missing]", self.check("# Demo\n\n[Guide][missing]"))

    def test_valid_refs_and_code(self):
        result = self.check("# Demo\n\n[User Guide][] [Read][user guide]\n\n"
                            "[USER   GUIDE]: #demo\n\n`[Example][]`\n\n```md\n[x](bad)\n```")
        self.assertEqual(len(result.splitlines()), 1, result)

    def test_missing_file(self):
        self.assertIn("lost.md", self.check("# Demo\n[link](lost.md)", 1))

    def test_escaped_closing_bracket_is_not_a_link(self):
        self.check("# Demo\n" + r"\[guide\](missing.md)")
        self.check("# Demo\n" + r"[guide\\\](missing.md)")

    def test_even_backslashes_leave_the_link_active(self):
        result = self.check("# Demo\n" + r"\[guide\](ignored.md) [link\\](lost.md)", 1)
        self.assertIn("lost.md", result)
        self.assertNotIn("ignored.md", result)

    def test_duplicate_headings(self):
        self.check("# Demo\n[link](#step-1)\n## Step\nOne\n## Step\nTwo")
        self.check("# Demo\n[link](#step-2)\n## Step\nOne\n## Step\nTwo", 1)

    def test_other_document(self):
        (self.root / "Guide.md").write_text("# First Steps\n")
        self.check("# Demo\n[link](Guide.md#first-steps)")
        self.check("# Demo\n[link](Guide.md#lost)", 1)

    def test_fence(self):
        self.check("# Demo\n```sh\nls", 1)

    def test_nested_fence(self):
        self.check("# Demo\n> - 1. ```md\n> [x](bad)\n> ```")

    def test_comment_markers_in_inline_code(self):
        self.assertIn("lost.md", self.check(
            "# Demo\nUse `<!--` to open, see [guide](lost.md), and `-->` to close.", 1))
        self.assertIn("lost.md", self.check(
            "# Demo\nWrite `<!-- note -->` in [this file](lost.md).", 1))

    def test_real_comments_stay_hidden(self):
        self.check("# Demo\n<!-- [old](lost.md) -->\nText")
        self.check("# Demo\n<!-- `[old](lost.md) -->\nText <!-- [old](lost.md)` -->")

    def test_backtick_in_comment_does_not_hide_text(self):
        for text in ("<!-- a ` b --> [guide](lost.md) <!-- c ` d -->",
                     "A stray ` mark\n<!-- c ` d [old](old.md) -->\n[guide](lost.md)"):
            with self.subTest(text=text):
                result = self.check("# Demo\n" + text, 1)
                self.assertIn("lost.md", result)
                self.assertNotIn("old.md", result)

    def test_repeated_markers_finish_quickly(self):
        for marker in (" >", "  *", "  9)"):
            with self.subTest(marker=marker):
                self.check("# Demo\n" + marker * 5000 + " x")

    def test_redact(self):
        sample = "ghp_" + "Z" * 36
        self.assertNotIn(sample, self.check("# Demo\n" + sample, 1))

    def test_empty_file(self):
        self.check("", 1)

    def test_alt(self):
        self.assertIn("alt", self.check("# Demo\n![](https://example.org/img.png)"))
