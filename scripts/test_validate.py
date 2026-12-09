"""Small offline regression suite for the documentation validator."""
from pathlib import Path
import tempfile
import unittest

from validate import check_markdown, validate, ROOT


class MarkdownChecks(unittest.TestCase):
    def check(self, text, targets=()):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in targets:
                (root / name).write_text("target\n", encoding="utf-8")
            source = root / "README.md"
            source.write_text(text, encoding="utf-8")
            return check_markdown(source, root)

    def test_valid_links(self):
        self.assertEqual(self.check(
            "[local](guide.md) [external](https://example.invalid) [anchor](#x)",
            ("guide.md",)), [])

    def test_missing_link(self):
        self.assertTrue(any("missing local" in e for e in self.check("[x](missing.md)")))

    def test_escape(self):
        self.assertTrue(any("escapes" in e for e in self.check("[x](../outside.md)")))

    def test_fences(self):
        self.assertEqual(self.check("```text\n[x](not-a-link.md)\n```\n"), [])
        self.assertIn("unclosed fenced block", self.check("```text\nunfinished"))

    def test_wrong_fence_does_not_close(self):
        self.assertIn("unclosed fenced block", self.check("````text\n```\n"))

    def test_repository(self):
        errors, count = validate(ROOT)
        self.assertEqual(errors, [])
        self.assertGreater(count, 0)


if __name__ == "__main__":
    unittest.main()
