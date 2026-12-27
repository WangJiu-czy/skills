import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


RUNNER = Path(__file__).resolve().parents[1] / "skills/local-automation/scripts/task_run.py"


class LocalAutomationTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name).resolve()

    def cli(self, *args, runner=RUNNER, code=0):
        result = subprocess.run(
            [sys.executable, "-B", runner, *args], text=True, capture_output=True,
            cwd=self.root, env={**os.environ, "PATH": str(self.root)},
        )
        self.assertEqual(result.returncode, code, result.stderr)
        self.assertNotIn(str(self.root), result.stdout + result.stderr)
        return result

    def test_inventory_is_local_and_skips_links(self):
        root = self.root / "skills"
        scripts = root / "local-automation/scripts"
        scripts.mkdir(parents=True)
        runner = scripts / "task_run.py"
        shutil.copyfile(RUNNER, runner)
        (scripts.parent / "SKILL.md").write_bytes(b"private content\xff")
        (scripts / "alias.py").symlink_to(runner)
        (root / "alias").symlink_to(scripts.parent, target_is_directory=True)
        (root / "other").mkdir()
        (root / "other/SKILL.md").touch()
        (root / "other/scripts").symlink_to(scripts, target_is_directory=True)
        (root / "linked").mkdir()
        (root / "linked/SKILL.md").symlink_to(scripts.parent / "SKILL.md")
        summary = self.cli("system-check", runner=runner)
        self.assertEqual(json.loads(summary.stdout), {"skills": 2, "scripts": 1})
        details = self.cli("system-check", "--catalog", "--root", root)
        self.assertEqual(json.loads(details.stdout)["catalog"], [
            {"name": "local-automation", "scripts": ["task_run.py"]},
            {"name": "other", "scripts": []},
        ])
        self.cli("system-check", "--root", root / "alias", code=1)
        self.cli("system-check", "--root", root / "alias/scripts", code=1)

    def test_invalid_input_does_not_echo_paths_or_invoke_a_task(self):
        self.cli("system-check", "--root", self.root / "missing", code=1)
        self.cli("system-check", "--root", "", code=2)
        self.cli(str(self.root / "unknown"), code=2)
        self.cli("media-file", "--entry", self.root, "unexpected", code=2)
        self.cli("list", "--entry", self.root, code=2)

    @unittest.skipUnless(os.name == "posix", "uses a POSIX executable fixture")
    def test_probe_is_read_only_and_execution_is_explicit(self):
        entry = self.root / "media-file"
        entry.write_text('#!/bin/sh\nprintf "%s\\n" "$@"\nexit 7\n', encoding="utf-8")
        entry.chmod(0o700)
        tasks = json.loads(self.cli("list").stdout)
        self.assertEqual([row["task"] for row in tasks if row["available"]], ["system-check"])
        probe = self.cli("list", "media-file", "--entry", entry)
        self.assertTrue(json.loads(probe.stdout)[0]["available"])
        link = self.root / "link"
        link.symlink_to(entry)
        for options in ([], ["--entry", link], ["--entry", "media-file"]):
            result = self.cli("media-file", *options, code=1)
            self.assertEqual(json.loads(result.stderr)["error"], "unavailable")
        result = self.cli("media-file", "--entry", entry, "--", "--lang", "a b", "$(echo x)", code=7)
        self.assertEqual(result.stdout.splitlines(), ["--lang", "a b", "$(echo x)"])
        entry.chmod(0o600)
        self.cli("media-file", "--entry", entry, code=1)
