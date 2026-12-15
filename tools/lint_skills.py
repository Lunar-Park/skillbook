#!/usr/bin/env python3
"""Lint the public skills hub. Standard library only.

Usage: python3 -I tools/lint_skills.py [--path TREE] [--json]
Exit 1 on any error, 0 otherwise (warnings never fail).
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import skill_common as sc  # noqa: E402

WORD_SOFT_LIMIT = 600
HOME_PATH_RE = re.compile(
    r"~/\.claude/skills/|~/\.agents/skills/|~/\.codex/skills/|~/\.gemini/(?:config/)?skills/"
    r"|(?<![A-Za-z0-9/])\.claude/skills/|(?<![A-Za-z0-9/])\.agents/skills/"
)
SECRET_PATTERNS = [
    ("sk- key", re.compile(r"\bsk-[A-Za-z0-9_\-]{20,}")),
    ("GitHub token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}")),
    ("AWS access key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("Slack token", re.compile(r"\bxox[baprs]-[A-Za-z0-9\-]{10,}")),
    ("Google API key", re.compile(r"\bAIza[0-9A-Za-z_\-]{30,}")),
    ("private key block", re.compile(r"-----BEGIN (?:[A-Z]+ )?PRIVATE KEY-----")),
]
USERS_RE = re.compile(r"/(?:Users|home)/([A-Za-z0-9._-]+)/")
USERS_PLACEHOLDERS = {"me", "user", "you", "name", "username", "yourname", "example", "Shared"}
FENCE_RE = re.compile(r"^\s*(```|~~~)")
MD_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")


@dataclass
class Finding:
    level: str
    rule: int
    path: str
    line: int | None
    message: str


def lint(root: Path) -> tuple[list[Finding], int]:
    findings: list[Finding] = []
    skills = []
    for folder in sc.skill_dirs(root):
        skill_md = folder / "SKILL.md"
        if not skill_md.is_file():
            findings.append(Finding("error", 1, f"skills/{folder.name}", None, "missing SKILL.md"))
            continue
        for nested in sorted(folder.rglob("SKILL.md")):
            if nested != skill_md:
                findings.append(Finding("error", 2, nested.relative_to(root).as_posix(), None, "nested SKILL.md forbidden"))
        data, err = sc.read_frontmatter(skill_md)
        if err:
            findings.append(Finding("error", 3, skill_md.relative_to(root).as_posix(), None, err))
            continue
        rel = skill_md.relative_to(root).as_posix()
        # Enforce strict YAML compatibility: unquoted scalars containing ": " break standard YAML parsers.
        fm_lines, _ = sc.split_frontmatter(sc.read_text(skill_md))
        for fm_idx, fm_line in enumerate(fm_lines or [], 2):
            m_fm = re.match(r"^\s*([A-Za-z0-9_.\-]+):\s+(.+)$", fm_line)
            if m_fm:
                val = m_fm.group(2).strip()
                if val and val[0] not in ('"', "'", "[", "|", ">") and ": " in val:
                    findings.append(Finding("error", 3, rel, fm_idx,
                                            f"unquoted YAML scalar for {m_fm.group(1)!r} contains ': '; quote it"))
        if data.get("name") != folder.name:
            findings.append(Finding("error", 3, rel, None, f"name {data.get('name')!r} != folder {folder.name!r}"))
        desc = str(data.get("description") or "").strip()
        if not (1 <= len(desc) <= 1024):
            findings.append(Finding("error", 3, rel, None, "description must be 1..1024 chars"))
        cat = str(sc.meta_get(data, "category"))
        orig = str(sc.meta_get(data, "origin"))
        stat = str(sc.meta_get(data, "status"))
        scope = str(sc.meta_get(data, "scope"))
        if cat not in sc.CATEGORIES:
            findings.append(Finding("error", 4, rel, None, f"invalid category {cat!r}"))
        if orig not in sc.ORIGINS:
            findings.append(Finding("error", 4, rel, None, f"invalid origin {orig!r}"))
        if stat not in sc.STATUSES:
            findings.append(Finding("error", 4, rel, None, f"invalid status {stat!r}"))
        if scope not in sc.SCOPES:
            findings.append(Finding("error", 4, rel, None, f"invalid scope {scope!r}"))
        if orig == "vendor":
            up = str(sc.meta_get(data, "upstream"))
            if not up or up.endswith("@unpinned"):
                findings.append(Finding("error", 4, rel, None, f"vendor skill must pin upstream (got {up!r})"))
        words = len(sc.read_text(skill_md).split())
        if orig == "local" and words > WORD_SOFT_LIMIT:
            findings.append(Finding("warning", 11, rel, None, f"{words} words (soft guideline {WORD_SOFT_LIMIT})"))

        dmi = str(data.get("disable-model-invocation", "")).lower() == "true"
        policy_file = folder / "agents" / "openai.yaml"
        if dmi:
            if not policy_file.is_file():
                findings.append(Finding("error", 14, rel, None,
                                        "disable-model-invocation: true requires agents/openai.yaml with allow_implicit_invocation: false"))
            elif not re.search(r"""(?m)^\s*allow_implicit_invocation:\s*['"]?false\b""", sc.read_text(policy_file), re.I):
                findings.append(Finding("error", 14, policy_file.relative_to(root).as_posix(), None,
                                        "disable-model-invocation: true requires allow_implicit_invocation: false"))
        skills.append({"name": folder.name, "dir": folder, "data": data, "path": rel})

    names = {s["name"] for s in skills}
    graph = {s["name"]: sc.meta_list(sc.meta_get(s["data"], "requires")) for s in skills}
    for s in skills:
        for dep in graph[s["name"]]:
            if dep == s["name"] or dep not in names:
                findings.append(Finding("error", 5, s["path"], None, f"invalid requires target {dep!r}"))

    for s in skills:
        sdir = s["dir"]
        requires = set(graph[s["name"]])
        for f in sc.walk_files(sdir):
            if not sc.is_text(f):
                continue
            frel = f.relative_to(root).as_posix()
            text = sc.read_text(f)
            in_fence = False
            for lineno, line in enumerate(text.splitlines(), 1):
                for label, rx in SECRET_PATTERNS:
                    if rx.search(line):
                        findings.append(Finding("error", 7, frel, lineno, f"secret pattern matched ({label})"))
                for m in USERS_RE.finditer(line):
                    if m.group(1) not in USERS_PLACEHOLDERS:
                        findings.append(Finding("error", 8, frel, lineno, "personal home path found"))
                if f.suffix == ".md":
                    if FENCE_RE.match(line):
                        in_fence = not in_fence
                        continue
                    if in_fence:
                        continue
                    for m in MD_LINK_RE.finditer(line):
                        target = m.group(1).split("#", 1)[0]
                        if not target or re.match(r"^[A-Za-z][A-Za-z0-9+.\-]*:", target) or target.startswith(("#", "/")):
                            continue
                        resolved = (f.parent / target).resolve()
                        if not resolved.exists():
                            findings.append(Finding("error", 5, frel, lineno, f"broken relative link {target!r}"))
                        elif resolved.is_relative_to(root / "skills"):
                            other = resolved.relative_to(root / "skills").parts[0]
                            if other != s["name"] and other in names and other not in requires:
                                findings.append(Finding("error", 5, frel, lineno,
                                                        f"cross-skill link to {other!r} not in metadata.requires"))
                stripped = re.sub(r"https?://\S+", "", line)
                if HOME_PATH_RE.search(stripped):
                    findings.append(Finding("warning", 6, frel, lineno, "hardcoded runtime home path"))
    return findings, len(skills)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--path", default=str(sc.repo_root()), help="repository root (default: this repo)")
    ap.add_argument("--json", action="store_true", help="machine-readable JSON output")
    args = ap.parse_args(argv)

    try:
        findings, count = lint(Path(args.path).resolve())
    except RuntimeError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return sc.EXIT_ENV
    errors = [f for f in findings if f.level == "error"]
    warnings = [f for f in findings if f.level == "warning"]
    if args.json:
        print(json.dumps({"errors": len(errors), "warnings": len(warnings), "skills": count,
                          "findings": [asdict(f) for f in findings]}, indent=2))
    else:
        for f in findings:
            loc = f"{f.path}:{f.line}" if f.line else f.path
            print(f"{f.level.upper()} [{f.rule}] {loc}: {f.message}")
        print(f"{len(errors)} errors, {len(warnings)} warnings, {count} skills")
    return sc.EXIT_REFUSED if errors else sc.EXIT_OK


if __name__ == "__main__":
    raise SystemExit(main())
