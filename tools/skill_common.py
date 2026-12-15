"""Shared helpers for the public skills hub: frontmatter parsing and skill discovery.

Standard library only. Run tools as ``python3 -I tools/<tool>.py``.
Exit codes: 0 ok, 1 refused (findings or stale output), 2 usage, 3 environment.
"""
from __future__ import annotations

import hashlib
import re
import subprocess
from pathlib import Path

EXIT_OK, EXIT_REFUSED, EXIT_USAGE, EXIT_ENV = 0, 1, 2, 3

CATEGORIES = ["3d", "video", "design", "research", "agents", "dev"]
ORIGINS = ["local", "vendor"]
STATUSES = ["active", "historical"]
SCOPES = ["public", "local"]
RUNTIMES = ["claude", "codex", "gemini", "openclaw", "pi", "hermes"]
IGNORED_NAMES = {".DS_Store", "__pycache__", ".git"}


class FrontmatterError(ValueError):
    pass


def repo_root(start: Path | None = None) -> Path:
    return (start or Path(__file__).resolve().parent.parent).resolve()


def split_frontmatter(text: str):
    lines = text.split("\n")
    if not lines or lines[0].rstrip("\r") != "---":
        return None, 0
    for i in range(1, len(lines)):
        if lines[i].rstrip("\r") == "---":
            return lines[1:i], i + 1
    return None, 0


def _unquote(raw: str):
    raw = raw.strip()
    if len(raw) >= 2 and raw[0] == '"' and raw[-1] == '"':
        out, i, body = [], 0, raw[1:-1]
        while i < len(body):
            c = body[i]
            if c == "\\" and i + 1 < len(body):
                nxt = body[i + 1]
                out.append({"n": "\n", "t": "\t", '"': '"', "\\": "\\"}.get(nxt, "\\" + nxt))
                i += 2
                continue
            out.append(c)
            i += 1
        return "".join(out)
    if len(raw) >= 2 and raw[0] == "'" and raw[-1] == "'":
        return raw[1:-1].replace("''", "'")
    return raw


def _split_inline_list(inner: str):
    items, cur, quote = [], [], None
    for c in inner:
        if quote:
            cur.append(c)
            if c == quote:
                quote = None
        elif c in "\"'":
            quote = c
            cur.append(c)
        elif c == ",":
            items.append("".join(cur))
            cur = []
        else:
            cur.append(c)
    if "".join(cur).strip():
        items.append("".join(cur))
    return [_unquote(x) for x in items]


def _strip_comment(raw: str) -> str:
    quote = None
    for i, c in enumerate(raw):
        if quote:
            if c == quote:
                quote = None
        elif c in "\"'":
            quote = c
        elif c == "#" and (i == 0 or raw[i - 1] in " \t"):
            return raw[:i].rstrip()
    return raw


def _scalar(raw: str):
    raw = _strip_comment(raw.strip())
    if raw.startswith("[") and raw.endswith("]"):
        return _split_inline_list(raw[1:-1])
    return _unquote(raw)


_KEY = re.compile(r"^([A-Za-z0-9_.\-]+):(?:\s+(.*)|\s*)$")


def parse_frontmatter(lines):
    data: dict = {}
    i, n = 0, len(lines)
    while i < n:
        line = lines[i].rstrip("\r")
        if not line.strip() or line.lstrip().startswith("#"):
            i += 1
            continue
        if line[0] in " \t":
            raise FrontmatterError(f"unexpected indentation on frontmatter line {i + 1}")
        m = _KEY.match(line)
        if not m:
            raise FrontmatterError(f"cannot parse frontmatter line {i + 1}: {line[:60]!r}")
        key, rest = m.group(1), (m.group(2) or "").strip()
        i += 1
        if rest in (">", "|", ">-", "|-"):
            block = []
            while i < n and (not lines[i].strip() or lines[i][0] in " \t"):
                block.append(lines[i].strip())
                i += 1
            joiner = " " if rest.startswith(">") else "\n"
            data[key] = joiner.join(b for b in block).strip()
            continue
        if rest == "" or rest.startswith("#"):
            child = []
            while i < n and (not lines[i].strip() or lines[i][0] in " \t"):
                child.append(lines[i].rstrip("\r"))
                i += 1
            child = [c for c in child if c.strip() and not c.strip().startswith("#")]
            if not child:
                data[key] = ""
            elif all(c.strip().startswith("- ") for c in child):
                data[key] = [_scalar(c.strip()[2:]) for c in child]
            else:
                sub = {}
                for c in child:
                    mm = _KEY.match(c.strip())
                    if not mm:
                        raise FrontmatterError(f"cannot parse nested line under {key}: {c.strip()[:60]!r}")
                    sub[mm.group(1)] = _scalar(mm.group(2) or "")
                data[key] = sub
            continue
        data[key] = _scalar(rest)
    return data


def read_frontmatter(path: Path):
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        return None, f"cannot read: {exc}"
    fm, _ = split_frontmatter(text)
    if fm is None:
        return None, "no frontmatter block"
    try:
        return parse_frontmatter(fm), None
    except FrontmatterError as exc:
        return None, str(exc)


def meta_get(data: dict, key: str, default=""):
    meta = data.get("metadata") if isinstance(data, dict) else None
    if isinstance(meta, dict):
        return meta.get(key, default)
    return default


def meta_list(value) -> list:
    if isinstance(value, list):
        return [str(v).strip() for v in value if str(v).strip()]
    return [t for t in re.split(r"[\s,]+", str(value or "").strip()) if t]


def _git_ignored(root: Path, paths: list[Path]) -> set[str]:
    if not paths or not (root / ".git").exists():
        return set()
    # Use -c core.quotePath=false and -z so non-ASCII paths (e.g. skills/café) never get octal-quoted.
    # Fail closed if this is a git checkout and git is missing or fails (rc >= 2).
    rels = []
    for p in paths:
        rel = p.relative_to(root).as_posix()
        rels.append(rel)
        rels.append(f"{rel}/SKILL.md")
    try:
        res = subprocess.run(
            ["git", "-C", str(root), "-c", "core.quotePath=false", "check-ignore", "--stdin", "-z"],
            input=("\0".join(rels) + "\0").encode("utf-8"),
            capture_output=True, timeout=15,
        )
    except (OSError, subprocess.SubprocessError) as exc:
        raise RuntimeError(f"git is required to evaluate ignore rules in a git checkout: {exc}") from exc
    if res.returncode not in (0, 1):
        raise RuntimeError(f"git check-ignore failed (rc={res.returncode}): {res.stderr.decode('utf-8', 'replace').strip()}")
    ignored: set[str] = set()
    for raw in res.stdout.decode("utf-8", errors="surrogateescape").split("\0"):
        val = raw.strip().rstrip("/")
        if not val:
            continue
        if val.endswith("/SKILL.md"):
            ignored.add(val[: -len("/SKILL.md")])
        else:
            ignored.add(val)
    return ignored


def _is_local_scope(folder: Path) -> bool:
    skill_md = folder / "SKILL.md"
    if not skill_md.is_file():
        return False
    data, err = read_frontmatter(skill_md)
    return (not err) and str(meta_get(data, "scope")).lower() == "local"


def skill_dirs(root: Path):
    """Discover public skill folders, skipping hidden, symlinks, _*, *.local, scope: local, and gitignored folders."""
    base = root / "skills"
    if not base.is_dir():
        return []
    candidates = sorted(
        p for p in base.iterdir()
        if p.is_dir() and not p.is_symlink() and p.name not in IGNORED_NAMES
        and not p.name.startswith((".", "_")) and not p.name.endswith(".local")
    )
    ignored = _git_ignored(root, candidates)
    return [
        p for p in candidates
        if p.relative_to(root).as_posix() not in ignored and not _is_local_scope(p)
    ]


def walk_files(folder: Path):
    out = []
    for p in sorted(folder.rglob("*")):
        if any(part in IGNORED_NAMES for part in p.relative_to(folder).parts):
            continue
        if p.is_file() and not p.is_symlink():
            out.append(p)
    return out


def is_text(path: Path, limit: int = 2_000_000) -> bool:
    try:
        if path.stat().st_size > limit:
            return False
        with path.open("rb") as fh:
            return b"\0" not in fh.read(4096)
    except OSError:
        return False


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def first_sentence(text: str, limit: int = 150) -> str:
    text = re.sub(r"\s+", " ", (text or "").strip())
    abbrev = ("e.g.", "i.e.", "vs.", "etc.")
    end = len(text)
    for m in re.finditer(r"[.!?](?=\s+[A-Z`\"'(\[])", text):
        head = text[: m.end()]
        if head.lower().endswith(abbrev):
            continue
        end = m.end()
        break
    sentence = text[:end].strip()
    if len(sentence) <= limit:
        return sentence
    cut = sentence[:limit].rsplit(" ", 1)[0].rstrip(",;:-– ")
    return cut + "…"
