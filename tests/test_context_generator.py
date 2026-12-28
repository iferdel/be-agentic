"""Run the context generator scripts with a fake agent. Standard library only."""

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TOOL = Path(__file__).resolve().parents[1] / "tools" / "context-generator"
CORE = sorted(p.name for p in (TOOL / "template/core").iterdir())
EXTRA = sorted(p.name for p in (TOOL / "template/extra").iterdir())
FAKE_AGENT = "import json, sys; json.dump(sys.argv[1:], open('args.json', 'w')); sys.exit(7)"


class Cases:
    """Shared by both scripts. Subclasses set command, run_flag and full_flag."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.cwd = Path(tmp.name)
        (self.cwd / "agent.py").write_text(FAKE_AGENT)
        self.python = "python" if shutil.which("python") else "python3"

    def run_tool(self, *args):
        return subprocess.run([*self.command, *args], cwd=self.cwd, capture_output=True, text=True, encoding="utf-8")

    def test_copies_templates_and_prints_prompt(self):
        result = self.run_tool()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(sorted(p.name for p in (self.cwd / "docs/context").iterdir()), CORE)
        self.assertIn("files in ./docs/context.", result.stdout)
        self.assertNotIn("{{TARGET}}", result.stdout)

    def test_starts_agent_with_prompt_as_one_last_argument(self):
        result = self.run_tool(self.run_flag, f"{self.python} agent.py -p", "my docs & notes")
        self.assertEqual(result.returncode, 7, result.stderr)
        args = json.loads((self.cwd / "args.json").read_text())
        self.assertEqual(args[0], "-p")
        self.assertEqual(len(args), 2)
        self.assertIn("files in my docs & notes.", args[1])
        self.assertIn("Finish by showing", args[1])

    def test_full_copies_every_template(self):
        result = self.run_tool(self.full_flag)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(sorted(p.name for p in (self.cwd / "docs/context").iterdir()), sorted(CORE + EXTRA))

    def test_never_overwrites(self):
        (self.cwd / "docs/context").mkdir(parents=True)
        (self.cwd / "docs/context/mine.md").write_text("keep")
        result = self.run_tool()
        self.assertEqual(result.returncode, 1)
        self.assertEqual([p.name for p in (self.cwd / "docs/context").iterdir()], ["mine.md"])

    def test_unknown_agent_changes_nothing(self):
        result = self.run_tool(self.run_flag, "no-such-agent-here")
        self.assertEqual(result.returncode, 2)
        self.assertFalse((self.cwd / "docs").exists())


@unittest.skipIf(os.name == "nt" or not shutil.which("bash"), "needs bash on Linux or macOS")
class BashTest(Cases, unittest.TestCase):
    command = ["bash", str(TOOL / "init-context.sh")]
    run_flag = "--run"
    full_flag = "--full"

    def test_works_through_a_symlink(self):
        link = self.cwd / "init-context"
        link.symlink_to(TOOL / "init-context.sh")
        result = subprocess.run(["bash", str(link)], cwd=self.cwd, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)


@unittest.skipUnless(shutil.which("pwsh"), "needs PowerShell")
class PowerShellTest(Cases, unittest.TestCase):
    command = ["pwsh", "-NoProfile", "-File", str(TOOL / "init-context.ps1")]
    run_flag = "-Run"
    full_flag = "-Full"


@unittest.skipUnless(shutil.which("powershell"), "needs Windows PowerShell")
class WindowsPowerShellTest(Cases, unittest.TestCase):
    command = ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(TOOL / "init-context.ps1")]
    run_flag = "-Run"
    full_flag = "-Full"


class TemplateTest(unittest.TestCase):
    def test_every_file_has_a_unique_number_and_a_role(self):
        files = [p for p in (TOOL / "template").rglob("*.md") if p.name != "README.md"]
        self.assertEqual(sorted(p.name[:2] for p in files), [f"{n:02}" for n in range(18)])
        for path in files:
            self.assertTrue(path.read_text(encoding="utf-8").startswith("<!--\nROLE:"), path.name)


if __name__ == "__main__":
    sys.exit(unittest.main())
