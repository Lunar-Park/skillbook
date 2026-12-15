#!/usr/bin/env python3
"""Install public skills into any agent runtime directory (dry-run by default).

Standard library only. Resolves sibling `requires` dependencies automatically and skips
private/gitignored skills. Never writes anything unless `--apply` is passed.

Usage:
  python3 -I tools/install_skills.py --list
  python3 -I tools/install_skills.py --runtime claude [--skill NAME ...] [--mode symlink|copy] [--apply]
  python3 -I tools/install_skills.py --target DIR [--skill NAME ...] [--mode symlink|copy] [--apply]
"""
from __future__ import annotations

import argparse
import os
import shutil
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import skill_common as sc  # noqa: E402

RUNTIME_ROOTS = {
    "claude": "~/.claude/skills",
    "codex": "~/.codex/skills",
    "agents": "~/.agents/skills",
    "gemini": "~/.gemini/skills",
}


def load_catalog(root: Path) -> dict[str, dict]:
    out: dict[str, dict] = {}
    for folder in sc.skill_dirs(root):
        skill_md = folder / "SKILL.md"
        data, err = sc.read_frontmatter(skill_md)
        if err:
            raise ValueError(f"{skill_md}: {err}")
        explicit = str(data.get("disable-model-invocation", "")).lower() == "true"
        out[folder.name] = {
            "dir": folder,
            "category": str(sc.meta_get(data, "category")),
            "requires": sc.meta_list(sc.meta_get(data, "requires")),
            "explicit_only": explicit,
        }
    return out


def resolve_selection(catalog: dict[str, dict], requested: list[str]) -> tuple[list[str], dict[str, str]]:
    if not requested:
        names = sorted(catalog)
        return names, {n: "all" for n in names}
    unknown = [n for n in requested if n not in catalog]
    if unknown:
        raise ValueError(f"unknown skill(s): {', '.join(unknown)} (run --list to inspect available skills)")
    chosen: dict[str, str] = {}
    queue: list[str] = []
    for n in requested:
        if n not in chosen:
            chosen[n] = "requested"
            queue.append(n)
    while queue:
        cur = queue.pop(0)
        for dep in catalog[cur]["requires"]:
            if dep in chosen:
                continue
            if dep not in catalog:
                raise ValueError(f"skill {cur!r} requires missing skill {dep!r}")
            chosen[dep] = f"requires:{cur}"
            queue.append(dep)
    return sorted(chosen), chosen


def _same_fs_path(a: Path, b: Path) -> bool:
    try:
        return os.path.samefile(a, b)
    except OSError:
        return False


def _is_inside_or_same(candidate: Path, ancestor: Path) -> bool:
    """True if candidate equals or sits inside ancestor (works across case-insensitive aliases)."""
    if candidate == ancestor or candidate.is_relative_to(ancestor):
        return True
    cur = candidate
    while True:
        if cur.exists() and _same_fs_path(cur, ancestor):
            return True
        if cur.parent == cur:
            break
        cur = cur.parent
    return False


def _copy_skill(root: Path, src: Path, dst: Path):
    """Copy a skill folder safely: never follow symlinks, skip hidden/env/cache/gitignored files."""
    files_to_copy: list[Path] = []
    for p in sorted(src.rglob("*")):
        rel_parts = p.relative_to(src).parts
        if p.is_symlink():
            continue
        if any(part.startswith(".") or part == "__pycache__" for part in rel_parts):
            continue
        if not p.is_file():
            continue
        if p.suffix in {".pyc", ".log"} or p.name == "score.json":
            continue
        files_to_copy.append(p)
    ignored: set[str] = set()
    if files_to_copy and (root / ".git").exists():
        import subprocess
        rels = [p.relative_to(root).as_posix() for p in files_to_copy]
        try:
            res = subprocess.run(
                ["git", "-C", str(root), "-c", "core.quotePath=false", "check-ignore", "--stdin", "-z"],
                input=("\0".join(rels) + "\0").encode("utf-8"),
                capture_output=True, timeout=15,
            )
        except (OSError, subprocess.SubprocessError) as exc:
            raise RuntimeError(f"git is required to evaluate ignore rules before copying: {exc}") from exc
        if res.returncode not in (0, 1):
            raise RuntimeError(f"git check-ignore failed (rc={res.returncode})")
        ignored = {x.strip() for x in res.stdout.decode("utf-8", errors="surrogateescape").split("\0") if x.strip()}
    dst.mkdir(parents=True, exist_ok=True)
    for p in files_to_copy:
        if p.relative_to(root).as_posix() in ignored:
            continue
        out_file = dst / p.relative_to(src)
        out_file.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(p, out_file)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        description=__doc__.split("\n\n")[0],
        epilog="Dry-run is the default. Pass --apply to write symlinks or copies.",
    )
    ap.add_argument("--repo", default=str(sc.repo_root()), help="skills repository root (default: this checkout)")
    ap.add_argument("--list", action="store_true", help="list available skills and exit")
    ap.add_argument("--runtime", choices=sorted(RUNTIME_ROOTS), help="target runtime shortcut")
    ap.add_argument("--target", help="explicit destination directory (overrides --runtime)")
    ap.add_argument("--skill", action="append", default=[], metavar="NAME",
                    help="install specific skill(s) plus their required dependencies (repeatable; default: all)")
    ap.add_argument("--mode", choices=("symlink", "copy"), default="symlink",
                    help="install mode: symlink (default) or standalone copy")
    ap.add_argument("--apply", action="store_true", help="perform the installation (without this, dry-run only)")
    ap.add_argument("--force", action="store_true", help="replace existing destination entries if they differ")
    args = ap.parse_args(argv)

    root = Path(args.repo).resolve()
    try:
        catalog = load_catalog(root)
    except (ValueError, RuntimeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return sc.EXIT_ENV

    if args.list:
        for name, info in sorted(catalog.items()):
            mode = "explicit" if info["explicit_only"] else "auto"
            req = f"  requires={','.join(info['requires'])}" if info["requires"] else ""
            print(f"{name:<22} {info['category']:<10} {mode:<8}{req}")
        print(f"total: {len(catalog)} skill(s)")
        return sc.EXIT_OK

    if not args.runtime and not args.target:
        ap.error("choose --list, --runtime, or --target DIR")

    raw_target = args.target if args.target else RUNTIME_ROOTS[args.runtime]
    target = Path(raw_target).expanduser().resolve()
    skills_root = (root / "skills").resolve()
    if _is_inside_or_same(target, skills_root):
        print(f"refused: target {target} overlaps source skills directory {skills_root}", file=sys.stderr)
        return sc.EXIT_REFUSED

    try:
        selected, via = resolve_selection(catalog, args.skill)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return sc.EXIT_USAGE

    actions = []
    conflicts = []
    for name in selected:
        src = catalog[name]["dir"].resolve()
        dst = target / name
        reason = f" ({via[name]})" if via[name].startswith("requires:") else ""
        if args.mode == "symlink":
            # Allow idempotent re-runs when dst is already the intended symlink outside skills_root.
            if dst.is_symlink() and _same_fs_path(dst, src):
                actions.append(("ok", name, src, dst, reason))
                continue
            if (os.path.lexists(dst) and not dst.is_symlink() and _same_fs_path(dst, src)) or _is_inside_or_same(dst, src) or _is_inside_or_same(src, dst):
                print(f"refused: destination {dst} overlaps source skill {src}", file=sys.stderr)
                return sc.EXIT_REFUSED
            if os.path.lexists(dst):
                if args.force:
                    actions.append(("replace", name, src, dst, reason))
                else:
                    conflicts.append((name, dst))
            else:
                actions.append(("link", name, src, dst, reason))
        else:
            if (os.path.lexists(dst) and not dst.is_symlink() and _same_fs_path(dst, src)) or _is_inside_or_same(dst, src) or _is_inside_or_same(src, dst):
                print(f"refused: destination {dst} overlaps source skill {src}", file=sys.stderr)
                return sc.EXIT_REFUSED
            if os.path.lexists(dst):
                if args.force:
                    actions.append(("replace-copy", name, src, dst, reason))
                else:
                    conflicts.append((name, dst))
            else:
                actions.append(("copy", name, src, dst, reason))

    verb = "apply" if args.apply else "dry-run"
    print(f"target: {target}  mode={args.mode}  ({verb})")
    for op, name, src, dst, reason in actions:
        sym = {"ok": "=", "link": "+", "copy": "+", "replace": "~", "replace-copy": "~"}[op]
        print(f"  {sym} {op:<12} {name}{reason}")
    for name, dst in conflicts:
        print(f"  ! conflict     {name}: {dst} already exists (re-run with --force to replace)")

    if conflicts:
        print(f"refused: {len(conflicts)} conflict(s); nothing changed", file=sys.stderr)
        return sc.EXIT_REFUSED

    if not args.apply:
        pending = sum(1 for a in actions if a[0] != "ok")
        if pending:
            print(f"dry-run: {pending} change(s) planned; re-run with --apply to install")
        else:
            print("dry-run: already up to date")
        return sc.EXIT_OK

    target.mkdir(parents=True, exist_ok=True)
    for op, name, src, dst, _ in actions:
        if op == "ok":
            continue
        if op in ("link", "replace"):
            if op == "replace":
                if dst.is_symlink() or dst.is_file():
                    dst.unlink()
                else:
                    shutil.rmtree(dst)
            os.symlink(src, dst)
        else:
            # Stage copy first; on replacement, move old dst to sibling backup and roll back on rename failure.
            stage = Path(tempfile.mkdtemp(prefix=f".install-{name}-", dir=str(target)))
            backup: Path | None = None
            try:
                staged_skill = stage / name
                _copy_skill(root, src, staged_skill)
                if op == "replace-copy":
                    backup = stage / f"{name}.backup"
                    os.replace(dst, backup)
                try:
                    os.replace(staged_skill, dst)
                except OSError:
                    if backup is not None and os.path.lexists(backup) and not os.path.lexists(dst):
                        os.replace(backup, dst)
                    raise
            except (OSError, RuntimeError) as exc:
                print(f"error: {exc}", file=sys.stderr)
                return sc.EXIT_ENV
            finally:
                if stage.exists():
                    shutil.rmtree(stage, ignore_errors=True)

    installed = sum(1 for a in actions if a[0] != "ok")
    print(f"installed: {installed} skill(s) into {target}")
    return sc.EXIT_OK


if __name__ == "__main__":
    raise SystemExit(main())
