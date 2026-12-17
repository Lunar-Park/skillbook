"""Self-contained verification suite for the public skills hub. Standard library only."""
from __future__ import annotations

import ast
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FORBIDDEN_PY_IMPORTS = {
    "urllib", "http", "socket", "ftplib", "smtplib", "ssl", "requests",
    "httpx", "aiohttp", "pty", "popen2",
}
FORBIDDEN_PY_CALLS = {"system", "popen", "execv", "execve", "spawnv", "eval", "exec"}


def run(cmd: list[str], cwd: Path = ROOT) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, cwd=str(cwd), capture_output=True, text=True, timeout=60)


class PublicHubTest(unittest.TestCase):
    def test_lint_passes_with_zero_errors_and_zero_warnings(self):
        res = run([sys.executable, "-I", "-B", str(ROOT / "tools" / "lint_skills.py"), "--json"])
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
        data = json.loads(res.stdout)
        self.assertEqual(data["errors"], 0, data["findings"])
        self.assertEqual(data["warnings"], 0, data["findings"])
        self.assertEqual(data["skills"], 26)

    def test_generated_indexes_are_current_and_original_only(self):
        res = run([sys.executable, "-I", "-B", str(ROOT / "tools" / "build_index.py"), "--check"])
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
        cat = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
        self.assertEqual(len(cat["skills"]), 26)
        self.assertTrue(all(row["origin"] == "local" for row in cat["skills"]))
        explicit = sorted(row["name"] for row in cat["skills"] if row.get("explicit_only"))
        self.assertEqual(explicit, ["align", "bonk", "caveman", "rage", "rage-prompt", "xqc"])

    def test_team_skills_copy_independently(self):
        installer = ROOT / "tools" / "install_skills.py"
        for name in "audible baton comms halftime".split():
            with self.subTest(skill=name), tempfile.TemporaryDirectory() as tmp:
                target = Path(tmp) / "skills"
                result = run([sys.executable, "-I", "-B", str(installer), "--target",
                              str(target), "--mode", "copy", "--skill", name, "--apply"],
                             cwd=Path(tmp))
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(list(target.iterdir()), [target / name])
                folder = target / name
                self.assertFalse(folder.is_symlink())
                files = ["SKILL.md", "agents/openai.yaml"]
                if name == "audible":
                    files += ["scripts/coverage.py", "references/coverage.md"]
                for rel in files:
                    self.assertEqual((folder / rel).read_bytes(),
                                     (ROOT / "skills" / name / rel).read_bytes())

    def test_opt_in_voices_install_alone(self):
        for name in ("bonk", "caveman"):
            with self.subTest(name=name):
                self.check_voice_install(name)

    def check_voice_install(self, name):
        installer = ROOT / "tools" / "install_skills.py"
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "skills"
            args = [sys.executable, "-I", "-B", str(installer), "--target", str(dest),
                    "--mode", "copy", "--skill", name]
            preview = run(args)
            self.assertEqual(preview.returncode, 0, preview.stderr)
            self.assertFalse(dest.exists())
            result = run(args + ["--apply"])
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual([p.name for p in dest.iterdir()], [name])
            installed = dest / name
            self.assertFalse(installed.is_symlink())
            for rel in ("SKILL.md", "agents/openai.yaml"):
                self.assertEqual((installed / rel).read_bytes(),
                                 (ROOT / "skills" / name / rel).read_bytes())
            self.assertIn("disable-model-invocation: true",
                          (installed / "SKILL.md").read_text(encoding="utf-8").split("---")[1])
            self.assertIn("allow_implicit_invocation: false",
                          (installed / "agents/openai.yaml").read_text(encoding="utf-8"))

    def test_no_parent_imports_or_network_shell_in_skill_scripts(self):
        for py in sorted((ROOT / "skills").rglob("*.py")):
            text = py.read_text(encoding="utf-8")
            tree = ast.parse(text, filename=str(py))
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    for alias in node.names:
                        top = alias.name.split(".")[0]
                        self.assertNotIn(top, FORBIDDEN_PY_IMPORTS | {"subprocess"}, f"{py}: {top}")
                elif isinstance(node, ast.ImportFrom) and node.module:
                    top = node.module.split(".")[0]
                    self.assertNotIn(top, FORBIDDEN_PY_IMPORTS | {"subprocess"}, f"{py}: {top}")
                elif isinstance(node, ast.Call):
                    name = node.func.attr if isinstance(node.func, ast.Attribute) else getattr(node.func, "id", "")
                    self.assertNotIn(name, FORBIDDEN_PY_CALLS, f"{py}: {name}")

    def test_install_skills_dry_run_symlink_copy_requires_and_rollback(self):
        inst = ROOT / "tools" / "install_skills.py"
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "runtime-skills"
            # Dry-run creates nothing and auto-resolves xqc -> rage
            r_dry = run([sys.executable, "-I", "-B", str(inst), "--target", str(target), "--skill", "xqc"])
            self.assertEqual(r_dry.returncode, 0, r_dry.stdout + r_dry.stderr)
            self.assertIn("requires:xqc", r_dry.stdout)
            self.assertFalse(target.exists())

            # Apply symlink installs both xqc and rage, and repeating --apply is idempotent (exit 0)
            r_sym = run([sys.executable, "-I", "-B", str(inst), "--target", str(target), "--skill", "xqc", "--apply"])
            self.assertEqual(r_sym.returncode, 0, r_sym.stdout + r_sym.stderr)
            self.assertTrue((target / "xqc").is_symlink())
            self.assertTrue((target / "rage").is_symlink())
            r_sym2 = run([sys.executable, "-I", "-B", str(inst), "--target", str(target), "--skill", "xqc", "--apply"])
            self.assertEqual(r_sym2.returncode, 0, r_sym2.stdout + r_sym2.stderr)

            # Always exercise an alias, including on case-sensitive filesystems.
            source = ROOT / "skills"
            alias = Path(tmp) / "source-alias"
            alias.symlink_to(source, target_is_directory=True)
            overlapping = [source, alias]
            uppercase = ROOT / "SKILLS"
            if uppercase.exists() and uppercase.samefile(source):
                overlapping.append(uppercase)
            for bad_target in overlapping:
                r_self = run([sys.executable, "-I", "-B", str(inst), "--target", str(bad_target),
                              "--skill", "research", "--force", "--apply"])
                self.assertEqual(r_self.returncode, 1, f"should refuse {bad_target}")
            self.assertTrue((ROOT / "skills" / "research" / "SKILL.md").is_file())
            self.assertFalse((ROOT / "skills" / "research").is_symlink())

            # Copy mode works, refuses overwrite without --force, and keeps copied skills self-contained
            copy_target = Path(tmp) / "copy-skills"
            r_cp = run([sys.executable, "-I", "-B", str(inst), "--target", str(copy_target),
                        "--mode", "copy", "--skill", "qa-review", "--skill", "grill-me", "--skill", "extract", "--apply"])
            self.assertEqual(r_cp.returncode, 0, r_cp.stdout + r_cp.stderr)
            self.assertTrue((copy_target / "qa-review" / "SKILL.md").is_file())
            self.assertTrue((copy_target / "grill-me" / "references" / "interview-guide.md").is_file())
            self.assertTrue((copy_target / "extract" / "scripts" / "extract_draft.py").is_file())
            r_conf = run([sys.executable, "-I", "-B", str(inst), "--target", str(copy_target),
                          "--mode", "copy", "--skill", "qa-review", "--apply"])
            self.assertEqual(r_conf.returncode, 1)

            # Copy mode skips hidden .env files and symlinks inside a skill folder
            hub_copy = Path(tmp) / "hub-copy"
            shutil.copytree(ROOT, hub_copy, ignore=shutil.ignore_patterns("__pycache__"))
            (hub_copy / "skills" / "research" / ".env").write_text("SECRET=1\n", encoding="utf-8")
            ext_secret = Path(tmp) / "outside.txt"
            ext_secret.write_text("OUTSIDE\n", encoding="utf-8")
            (hub_copy / "skills" / "research" / "escape.txt").symlink_to(ext_secret)
            safe_dest = Path(tmp) / "safe-dest"
            r_safe = run([sys.executable, "-I", "-B", str(hub_copy / "tools" / "install_skills.py"),
                          "--repo", str(hub_copy), "--target", str(safe_dest),
                          "--mode", "copy", "--skill", "research", "--apply"], cwd=hub_copy)
            self.assertEqual(r_safe.returncode, 0, r_safe.stdout + r_safe.stderr)
            self.assertFalse((safe_dest / "research" / ".env").exists())
            self.assertFalse((safe_dest / "research" / "escape.txt").exists())

            # Final-rename failure during --force --mode copy must roll back and preserve original install
            sentinel = copy_target / "qa-review" / "KEEP_ME.txt"
            sentinel.write_text("original-ok\n", encoding="utf-8")
            probe = (
                "import importlib.util, os, sys\n"
                f"spec = importlib.util.spec_from_file_location('inst', {str(inst)!r})\n"
                "mod = importlib.util.module_from_spec(spec)\n"
                "spec.loader.exec_module(mod)\n"
                "real_replace = os.replace\n"
                "calls = {'n': 0}\n"
                "def flaky(a, b):\n"
                "    calls['n'] += 1\n"
                "    if calls['n'] == 2:\n"
                "        raise OSError('injected final rename failure')\n"
                "    return real_replace(a, b)\n"
                "os.replace = flaky\n"
                f"raise SystemExit(mod.main(['--target', {str(copy_target)!r}, '--mode', 'copy', '--skill', 'qa-review', '--force', '--apply']))\n"
            )
            r_rb = run([sys.executable, "-I", "-B", "-c", probe])
            self.assertNotEqual(r_rb.returncode, 0)
            self.assertTrue(sentinel.is_file(), "rollback failed: original installation was lost on rename error")
            self.assertEqual(sentinel.read_text(encoding="utf-8"), "original-ok\n")

    def test_ignored_private_skills_never_leak_into_index(self):
        with tempfile.TemporaryDirectory() as tmp:
            clone = Path(tmp) / "hub"
            shutil.copytree(ROOT, clone, ignore=shutil.ignore_patterns("__pycache__"))
            for folder_name in ("_private-one", "secret.local", "excluded-custom", "nested-ignore", "café", "local-only"):
                d = clone / "skills" / folder_name
                d.mkdir(parents=True)
                scope_val = "local" if folder_name == "local-only" else "public"
                (d / "SKILL.md").write_text(
                    f"---\nname: {folder_name}\ndescription: Secret internal skill.\n"
                    f"metadata:\n  category: dev\n  origin: local\n  status: active\n  scope: {scope_val}\n"
                    '  requires: ""\n  upstream: ""\n---\n# Secret\n',
                    encoding="utf-8",
                )
            if (clone / ".git").is_dir():
                excl = clone / ".git" / "info" / "exclude"
                excl.parent.mkdir(parents=True, exist_ok=True)
                excl.write_text("skills/excluded-custom/\nskills/café/\n", encoding="utf-8")
                (clone / "skills" / "nested-ignore" / ".gitignore").write_text("*\n", encoding="utf-8")
            else:
                for rm_name in ("excluded-custom", "nested-ignore", "café"):
                    shutil.rmtree(clone / "skills" / rm_name)

            res_idx = run([sys.executable, "-I", "-B", str(clone / "tools" / "build_index.py"), "--check"], cwd=clone)
            self.assertEqual(res_idx.returncode, 0, res_idx.stdout + res_idx.stderr)
            res_lint = run([sys.executable, "-I", "-B", str(clone / "tools" / "lint_skills.py")], cwd=clone)
            self.assertEqual(res_lint.returncode, 0, res_lint.stdout + res_lint.stderr)
            res_list = run([sys.executable, "-I", "-B", str(clone / "tools" / "install_skills.py"), "--repo", str(clone), "--list"], cwd=clone)
            self.assertEqual(res_list.returncode, 0, res_list.stdout + res_list.stderr)
            for priv in ("_private-one", "secret.local", "excluded-custom", "nested-ignore", "café", "local-only"):
                self.assertNotIn(priv, res_list.stdout)

            ext_skill = Path(tmp) / "ext-private"
            ext_skill.mkdir()
            (ext_skill / "SKILL.md").write_text("---\nname: ext-private\ndescription: Secret.\n---\n", encoding="utf-8")
            (clone / "skills" / "ext-private").symlink_to(ext_skill)
            res_sym = run([sys.executable, "-I", "-B", str(clone / "tools" / "build_index.py"), "--check"], cwd=clone)
            self.assertEqual(res_sym.returncode, 0, res_sym.stdout + res_sym.stderr)

            if (clone / ".git").is_dir():
                no_git_env = {"PATH": ""}
                r_fail = subprocess.run(
                    [sys.executable, "-I", "-B", str(clone / "tools" / "build_index.py"), "--check"],
                    cwd=str(clone), env=no_git_env, capture_output=True, text=True, timeout=30,
                )
                self.assertNotEqual(r_fail.returncode, 0, "must fail closed when git is missing inside a git checkout")

    def test_explicit_only_policy_enforced_by_lint(self):
        with tempfile.TemporaryDirectory() as tmp:
            clone = Path(tmp) / "hub"
            shutil.copytree(ROOT, clone, ignore=shutil.ignore_patterns("__pycache__", ".git"))
            (clone / "skills" / "rage" / "agents" / "openai.yaml").unlink()
            r_lint = run([sys.executable, "-I", "-B", str(clone / "tools" / "lint_skills.py")], cwd=clone)
            self.assertEqual(r_lint.returncode, 1)

    def test_alias_skills_point_to_existing_rage_skill(self):
        for alias in ("xqc", "rage-prompt"):
            skill_md = ROOT / "skills" / alias / "SKILL.md"
            self.assertTrue(skill_md.is_file())
            self.assertIn("../rage/SKILL.md", skill_md.read_text(encoding="utf-8"))
        self.assertTrue((ROOT / "skills" / "rage" / "SKILL.md").is_file())

    def test_extract_draft_empty_folder_redaction_dedup_and_refusals(self):
        script = ROOT / "skills" / "extract" / "scripts" / "extract_draft.py"
        with tempfile.TemporaryDirectory() as empty_dir:
            secret_note = (
                "From /Users/jdoe/app and /Users/you/demo\n"
                "Contact: jane@corp.example\n"
                "Key: sk-ant-api03-SECRETVALUE1234567890ABCDEF\n"
                "Header: Authorization: Bearer top-secret-bearer\n"
                "Client: SecretCustomerX hit a retry race.\n"
            )
            r = subprocess.run(
                [
                    sys.executable, "-I", "-B", str(script),
                    "--input", "-", "--stdout",
                    "--title", "retry-latch", "--summary", "Prevent duplicate async submits",
                    "--redact-term", "SecretCustomerX",
                ],
                cwd=empty_dir, input=secret_note, capture_output=True, text=True, timeout=30,
            )
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertEqual(list(Path(empty_dir).iterdir()), [])
            for forbidden in ("jdoe", "jane@corp.example", "SECRETVALUE1234567890ABCDEF", "top-secret-bearer", "SecretCustomerX"):
                self.assertNotIn(forbidden, r.stdout)
            self.assertIn("/Users/you/demo", r.stdout)
            self.assertIn("status: pending-review", r.stdout)

            note = Path(empty_dir) / "note.md"
            note.write_text("Clean note.\n", encoding="utf-8")
            for bad_out in (Path(empty_dir) / "skills" / "draft", Path(empty_dir) / ".claude" / "skills" / "draft"):
                r_bad = run([sys.executable, "-I", "-B", str(script), "--input", str(note), "--out", str(bad_out)], cwd=Path(empty_dir))
                self.assertNotEqual(r_bad.returncode, 0)
                self.assertFalse(bad_out.exists())

            stage_out = Path(empty_dir) / "review-out"
            r_dedup = run([
                sys.executable, "-I", "-B", str(script),
                "--input", str(note), "--allow-root", empty_dir,
                "--skills-dir", str(ROOT / "skills"),
                "--out", str(stage_out),
                "--title", "director", "--summary", "Structure messy multi-part requests into tasks and approvals",
                "--json",
            ], cwd=Path(empty_dir))
            self.assertEqual(r_dedup.returncode, 0, r_dedup.stderr)
            manifest = json.loads(r_dedup.stdout)
            self.assertEqual(manifest["verdict"], "UPDATE_EXISTING")
            self.assertFalse(manifest["auto_installed"])
            self.assertEqual(manifest["checked_skills"], 26)
            self.assertTrue((stage_out / "SKILL.draft.md").is_file())


if __name__ == "__main__":
    unittest.main()
