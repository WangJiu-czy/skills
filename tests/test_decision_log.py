import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path


SKILL = Path(__file__).resolve().parents[1] / "skills/show-me-your-work"


@unittest.skipUnless(shutil.which("bash"), "requires Bash")
class DecisionLogTest(unittest.TestCase):
    def write_log(self, path):
        return subprocess.run(
            ["bash", str(SKILL / "scripts/log.sh"), str(path), "test", "  =1+1",
             "a\tb", "line1\nline2", "ok"], capture_output=True, text=True)

    def test_append_and_reject_unrelated_files(self):
        with tempfile.TemporaryDirectory() as folder:
            log = Path(folder) / "decisions.tsv"
            for _ in range(2):
                proc = self.write_log(log)
                self.assertEqual(proc.returncode, 0, proc.stderr)
            header, row, last = log.read_text().splitlines()
            template = SKILL / "references/decision-log-template.tsv"
            self.assertEqual(header, template.read_text().splitlines()[0])
            for line in (row, last):
                self.assertEqual(line.split("\t")[1:], ["test", "'  =1+1", "a b", "line1 line2", "ok"])
            other = Path(folder) / "other"
            other.write_text("unrelated\n")
            self.assertNotEqual(self.write_log(other).returncode, 0)
            self.assertEqual(other.read_text(), "unrelated\n")
            link = Path(folder) / "link"
            link.symlink_to(log)
            self.assertNotEqual(self.write_log(link).returncode, 0)
            self.assertEqual(len(log.read_text().splitlines()), 3)
