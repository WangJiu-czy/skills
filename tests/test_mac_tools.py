import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "skills/mac-tools/scripts/module_ctl.py"


class LookupTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name).resolve()
        self.entry = self.home / "bin" / "fixture-tool"
        self.entry.parent.mkdir()
        self.entry.write_text("#!/bin/sh\nexit 32\n")
        self.entry.chmod(0o700)
        self.alias = self.home / ".local/bin/fixture-tool"
        self.alias.parent.mkdir(parents=True)
        self.alias.symlink_to(self.entry)

    def run_tool(self, *args, path="/usr/bin:/bin"):
        return subprocess.run([sys.executable, "-I", str(SCRIPT), *args],
                              env={"HOME": str(self.home), "PATH": path},
                              cwd=self.home, capture_output=True, text=True)

    def test_lookup(self):
        res = self.run_tool("list", "FIXTURE-TOOL", "--json")
        self.assertEqual(res.returncode, 0, res.stderr)
        items = json.loads(res.stdout)["fixture-tool"]
        self.assertEqual(items[0], dict(path=str(self.alias), target=str(self.entry), on_path=False))
        self.assertEqual(self.run_tool("resolve", "fixture-tool").stdout.strip(), str(self.alias))
        env_path = os.pathsep.join([".", "bin", str(self.entry.parent), str(self.entry.parent)])
        self.assertEqual(self.run_tool("resolve", "fixture-tool", path=env_path).stdout.strip(), str(self.entry))
        self.assertEqual(len(self.run_tool("where", "fixture-tool", path=env_path).stdout.splitlines()), 2)

    def test_missing_and_invalid(self):
        self.assertEqual(self.run_tool("check", "sh", "fixture-tool").returncode, 0)
        self.entry.chmod(0o600)
        self.assertEqual(self.run_tool("check", "sh", "fixture-tool").returncode, 1)
        self.assertEqual(self.run_tool("where", "../bin/sh").returncode, 2)
        loop = self.entry.with_name("fixture-loop")
        loop.symlink_to(loop)
        self.assertEqual(self.run_tool("where", "fixture-loop").returncode, 1)


if __name__ == "__main__":
    unittest.main()
