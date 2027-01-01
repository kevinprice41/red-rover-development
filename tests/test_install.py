"""Run with python3 -m unittest discover -s tests. Never use the real home."""
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
NAMES = {
    "red-rover-design",
    "red-rover-grill-design",
    "red-rover-plan",
    "red-rover-implement",
    "red-rover-grill",
    "red-rover-docs",
    "red-rover-pr",
    "red-rover-fix-bug",
}
COMMANDS = (
    ("start-technical-design", "design"),
    ("grill-technical-design", "grill-design"),
    ("plan-implementation", "plan"),
    ("implement-from-design", "implement"),
    ("grill-implementation", "grill"),
    ("update-implementation-docs", "docs"),
    ("create-pull-request", "pr"),
    ("fix-bug", "fix-bug"),
)


class Installer(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name).resolve() / "test home"
        self.home.mkdir()
        self.repo = self.home.parent / "local checkout"
        for folder in ("scripts", ".cursor", "standards"):
            shutil.copytree(ROOT / folder, self.repo / folder, symlinks=True)
        self.env = dict(os.environ, HOME=str(self.home),
                        PATH=str(Path(sys.executable).parent) + os.pathsep + os.environ["PATH"])
        self.commands = self.home / ".cursor/commands"
        self.skills = self.repo / ".cursor/skills"

    def run_script(self, *args, success=True, action="setup"):
        result = subprocess.run(
            [str(self.repo / "scripts" / (action + ".sh")), *args],
            cwd=self.home, env=self.env,
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode == 0, success, result)
        return result.stderr

    def links(self):
        return {p: os.readlink(p) for p in self.home.rglob("*") if p.is_symlink()}

    def test_cursor_default_and_aliases(self):
        self.run_script("--check", success=False)
        self.assertEqual(list(self.home.iterdir()), [])
        self.run_script()
        self.assertEqual(len(self.links()), 9)
        self.assertTrue((self.home / ".cursor/skills/red-rover").samefile(self.skills))
        for command, name in COMMANDS:
            self.assertIn("red-rover-" + name, (self.commands / (command + ".md")).read_text())
        before = self.links()
        self.run_script("--host", "all")
        self.assertTrue(before.items() <= self.links().items())

    def test_individual_skill_hosts_and_references(self):
        for host, folder in (("codex", ".agents"), ("claude", ".claude")):
            self.run_script("--host", host)
            self.run_script("--check", "--host", host)
            root = self.home / folder / "skills"
            self.assertEqual({p.name for p in root.iterdir()}, NAMES)
            for name in NAMES:
                skill = root / name / "SKILL.md"
                self.assertTrue(skill.samefile(self.skills / name / "SKILL.md"))
                self.assertIn("name: " + name, skill.read_text().splitlines())
                refs = re.findall(r"\]\((references/[^)]+)\)", skill.read_text())
                self.assertTrue(refs)
                for ref in refs:
                    self.assertTrue((skill.parent / ref).is_file(), ref)
            self.run_script("--host", host, action="uninstall")
            self.assertFalse(self.links())
        self.assertFalse((self.home / ".cursor").exists())

    def test_idempotent_and_selective_uninstall(self):
        for _ in range(2):
            self.run_script("--host", "all")
            self.run_script("--host", "all", "--check")
            self.assertEqual(len(self.links()), 25)
        self.run_script("--host", "codex", action="uninstall")
        self.assertEqual(len(self.links()), 17)
        for _ in range(2):
            self.run_script("--host", "all", action="uninstall")
            self.assertFalse(self.links())

    def test_conflicts_preflight_all_hosts_and_protect_foreign_links(self):
        conflict = self.home / ".claude/skills/red-rover-plan"
        conflict.parent.mkdir(parents=True)
        conflict.symlink_to(self.home / "other checkout")
        self.commands.mkdir(parents=True)
        custom = self.commands / "plan-implementation.md"
        custom.write_text("custom")
        before = self.links()
        for action in ("setup", "uninstall"):
            errors = self.run_script("--host", "all", action=action, success=False)
            self.assertIn(str(conflict), errors)
            self.assertIn(str(custom), errors)
            self.assertEqual(self.links(), before)
            self.assertEqual(custom.read_text(), "custom")

    def test_renamed_and_deleted_commands(self):
        self.run_script()
        src = self.repo / ".cursor/commands"
        old = self.commands / "plan-implementation.md"
        (src / old.name).rename(src / "new.md")
        foreign = self.commands / "custom.md"
        foreign.symlink_to(src / "new.md")
        self.run_script("--check", success=False)
        self.assertTrue(old.is_symlink())
        self.run_script()
        self.assertFalse(old.is_symlink())
        (src / "new.md").unlink()
        self.run_script(action="uninstall")
        self.assertEqual(list(self.links()), [foreign])

    def test_missing_skill_and_retired_names(self):
        self.run_script("--host", "all")
        shutil.rmtree(self.skills / "red-rover-design")
        self.run_script("--check", "--host", "all", success=False)
        self.run_script("--host", "all", action="uninstall")
        self.assertFalse(self.links())

    def test_missing_new_skill_blocks_install(self):
        for name in ("red-rover-grill-design", "red-rover-implement",
                     "red-rover-docs", "red-rover-pr", "red-rover-fix-bug"):
            skill = self.skills / name
            backup = self.repo / (name + ".bak")
            skill.rename(backup)
            self.run_script("--host", "all", success=False)
            self.assertFalse(self.links())
            backup.rename(skill)

    def test_missing_reference_blocks_install(self):
        (self.repo / "standards/01-design-documentation.md").unlink()
        self.run_script("--host", "all", success=False)
        self.assertFalse(self.links())

    def test_failed_write_rolls_back_only_new_links(self):
        self.run_script()
        before = self.links()
        (self.home / ".claude").write_text("blocked")
        self.run_script("--host", "all", success=False)
        self.assertEqual(self.links(), before)
        self.run_script("--check")

    def test_failed_unlink_restores_prior_links(self):
        self.run_script()
        before = self.links()
        script = self.repo / "scripts/links.py"
        result = subprocess.run([sys.executable, "-c", """
from pathlib import Path
import runpy, sys
unlink = Path.unlink
def fail_one(path):
    if path.name == 'plan-implementation.md':
        raise PermissionError('simulated removal failure')
    unlink(path)
Path.unlink = fail_one
sys.argv = [sys.argv[1], 'uninstall']
runpy.run_path(sys.argv[0], run_name='__main__')
""", str(script)], env=self.env, capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("simulated removal failure", result.stderr)
        self.assertEqual(self.links(), before)

    def test_bad_flags_do_not_install(self):
        for args in [("--host", "unknown"), ("--check", "--typo")]:
            self.run_script(*args, success=False)
        self.assertFalse(self.links())
