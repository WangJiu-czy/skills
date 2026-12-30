import os
import runpy
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1] / "skills/poteto-mode/scripts/trial_cache.py"
api = runpy.run_path(str(SCRIPT))
trial_cache, clean_trial = api["trial_cache"], api["clean_trial"]
CACHES = ("plugins/cache/plugin/example", "cache/codex_apps_tools/one.json",
          "cache/codex_apps_server_info/two.json", "models_cache.json")
KEEP = ("AGENTS.md", "sessions/record.jsonl", "state.sqlite", "skills/base/SKILL.md",
        "cache/custom", "plugins/custom", "scores.json")


class TrialTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.home = self.root / "home"
        self.home.mkdir()

    def fill(self, names):
        for name in names:
            file = self.home / name
            file.parent.mkdir(exist_ok=True, parents=True)
            file.write_text(name)

    def check_result(self):
        for name in CACHES:
            self.assertFalse((self.home / name).exists())
        for name in KEEP:
            self.assertEqual((self.home / name).read_text(), name)

    def test_foreground(self):
        @clean_trial
        def run(directory, prompt, *, status):
            self.assertEqual(directory, self.root)
            self.fill(CACHES + KEEP)
            return status, prompt
        for code in (0, 1):
            self.assertEqual(run(self.root, "input", status=code), (code, "input"))
            self.check_result()

    def test_timeout(self):
        with self.assertRaises(subprocess.TimeoutExpired), trial_cache(self.home):
            self.fill(CACHES + KEEP)
            raise subprocess.TimeoutExpired("fake", 1)
        self.check_result()

    def test_preexisting(self):
        self.fill(CACHES)
        with self.assertRaises(FileExistsError), trial_cache(self.home):
            self.fail("Should not launch")
        for name in CACHES:
            self.assertEqual((self.home / name).read_text(), name)

    def test_live_home(self):
        with patch.dict(os.environ, CODEX_HOME=str(self.home)):
            with self.assertRaises(ValueError), trial_cache(self.home):
                self.fail("Should not launch")

    def test_busy(self):
        with trial_cache(self.home):
            with self.assertRaises(BlockingIOError), trial_cache(self.home):
                self.fail("Shared trial home")

    def test_redirect(self):
        target = self.root / "somewhere" / "cache"
        target.mkdir(parents=True)
        other = target / "original"
        other.write_text("keep")
        with self.assertRaises(OSError), trial_cache(self.home):
            (self.home / "plugins").symlink_to(target.parent)
        self.assertEqual(other.read_text(), "keep")

    def test_nested_symlink(self):
        other = self.root / "keep"
        other.write_text("safe")
        with self.assertRaises(ValueError), trial_cache(self.home):
            cache = self.home / "plugins" / "cache"
            cache.mkdir(parents=True)
            (cache / "bad").symlink_to(other)
        self.assertEqual(other.read_text(), "safe")
