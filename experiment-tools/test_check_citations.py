"""Offline checks for check_citations.py. Run with unittest discover -s experiment-tools."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import check_citations


def link(target):
    return f"[source](https://github.com/org/repo/blob/main/{target})"


class CitationTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.repo = Path(temp.name) / "repo"
        self.repo.mkdir()
        self.wiki = self.repo.parent / "wiki.json"
        self.source = self.repo / "example.txt"
        self.source.write_text("alpha\n" + "beta\n" * 6, encoding="utf-8")

    def pages(self, **contents):
        pages = {key: {"content": text} for key, text in contents.items()}
        self.wiki.write_text(json.dumps({"generated_pages": pages}), encoding="utf-8")

    def test_pinned_objects_ignore_worktree(self):
        def git(*args):
            return subprocess.check_output(["git", "-C", self.repo, *args]).decode().strip()

        git("init", "-q")
        git("add", "example.txt")
        git("-c", "user.name=test", "-c", "user.email=test@example.org",
            "commit", "-qm", "fixture", "--no-gpg-sign")
        sha = git("rev-parse", "HEAD")
        self.source.write_text("changed\n", encoding="utf-8")
        self.pages(**{"fn-a": "\n".join("`alpha` " + link(f"example.txt#L{i}") for i in [1, 6, 7]),
                      "page-1": link("example.txt#L8"), "fn-empty": ""})
        result = check_citations.audit(self.wiki, self.repo, sha[:8])
        self.assertEqual(result["commit"], sha)
        fn = result["profiles"]["functional"]
        self.assertEqual(fn["totals"]["pages_without_citation"], 1)
        self.assertEqual(fn["rates"]["names_supported_exact"], 0.3333)
        self.assertEqual(fn["rates"]["names_supported"], 0.6667)
        self.assertEqual(result["profiles"]["developer-v1"]["totals"]["bad_range"], 1)
        self.assertEqual(check_citations.audit(self.wiki, self.repo)["totals"]["bad_range"], 3)

    def test_invalid_pin_fails_closed(self):
        self.pages()
        for ref in ["", "--help", "HEAD"]:
            with self.assertRaises(ValueError):
                check_citations.audit(self.wiki, self.repo, ref)

    def test_unsafe_paths(self):
        paths = ["%2e%2e/wiki.json", "..%5cwiki.json", "%2Fwiki.json", "C%3A/x", "%00", ".git/config"]
        self.pages(page=" ".join(map(link, paths)))
        result = check_citations.audit(self.wiki, self.repo)
        self.assertEqual(result["totals"]["missing_file"], len(paths))
        self.assertIsNone(result["rates"]["names_supported_exact"])

    def test_checkout_resolved_path_escape(self):
        self.pages(page=link("outside"))
        # Windows may require elevated privileges to create an actual symlink.
        with patch.object(Path, "resolve", side_effect=[self.repo, self.wiki]):
            result = check_citations.audit(self.wiki, self.repo)
        self.assertEqual(result["totals"]["missing_file"], 1)

    def test_legacy_command(self):
        self.pages(page=link("example.txt") + "\n```\n" + link("missing") + "\n```")
        out = self.wiki.with_name("report.json")
        subprocess.check_output([sys.executable, check_citations.__file__, self.wiki, self.repo, out])
        result = json.loads(out.read_text(encoding="utf-8"))
        self.assertEqual(result["totals"]["no_range"], 1)
        self.assertEqual(result["problems"], [])
        self.assertEqual(result["rates"]["file_exists"], 1.0)
        self.assertIsNone(result["commit"])
