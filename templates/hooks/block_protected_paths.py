# /// script
# requires-python = ">=3.10"
# ///
"""
PreToolUse hook: hard-block Edit/Write to paths the house rules protect. Turns a CLAUDE.md
"never hand-edit X" or centralized data-home rule from prose into a repo-scoped gate.

Contract: reads the hook JSON on stdin; exit 2 blocks in Claude Code (or JSON deny in Antigravity);
exit 0 allows. Never blocks reads. Malformed input never bricks the harness.
Register in .claude/settings.json with an absolute $CLAUDE_PROJECT_DIR path: a relative path breaks
the moment the shell's working directory moves.

Fill PROTECTED_AT_ROOT with repo-root-only paths (so "data/" never catches "tests/fixtures/data/"),
PROTECTED with paths matched at any folder boundary in the repo (vendor folders, generated views,
read-only synced copies), and PROTECTED_SUFFIXES with file kinds only a tool should write.

Optional, centralized data home: when CLAUDE.md's data ground rule centralizes cross-repo or
communal data in a machine-level data home outside the repo (named by DATA_HOME_ENV / DATA_HOME_DEFAULT),
set those two constants. That automatically blocks accidental writes to a repo-root `data/` folder
and blocks hand-edits to any append-only or generated path listed in DATA_PROTECTED inside the data
home, without restricting legitimate cross-repo access inside the data home. Leave DATA_HOME_ENV and
DATA_HOME_DEFAULT empty when the project maintains its own gitignored `data/`; the section is then off.
"""
from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

PROTECTED_AT_ROOT = (
    # ("data/",            "data is centralized in the data home; never write a repo-local data/ folder"),
)
PROTECTED = (
    # ("vendor/",          "vendor folder (import-only; CLAUDE.md rule N)"),
    # ("docs/generated/",  "generated; rebuild with `uv run scripts/build.py`"),
)
PROTECTED_SUFFIXES = (
    # (".lock",            "lock files are written by the package manager"),
)

DATA_HOME_ENV = ""        # env var naming the centralized data home, e.g. "DATA_ROOT" (leave "" if project keeps own data/)
DATA_HOME_DEFAULT = ""    # fallback path when that env var is unset, e.g. "~/.data" (leave "" if project keeps own data/)
DATA_PROTECTED = (
    # ("ingest/",          "append-only landed inputs: pipelines add files, nothing edits them"),
    # ("<project>/raw/",   "append-only inputs: pipelines add files, nothing edits them"),
)


def norm(path: str) -> str:
    s = path.replace("\\", "/").lower().rstrip("/")
    m = re.match(r"^/([a-z])/(.*)$", s)
    return f"{m.group(1)}:/{m.group(2)}" if m else s


def resolved(path: str) -> str:
    return norm(os.path.realpath(os.path.expanduser(norm(path))))


def allow(is_ag: bool) -> int:
    if is_ag:
        print(json.dumps({"decision": "allow"}))
    return 0


def block(raw: str, why: str, is_ag: bool) -> int:
    msg = (f"BLOCKED by .claude/hooks/block_protected_paths.py: '{raw}' is protected ({why}). "
           f"If this edit is genuinely required, the owner lifts the block explicitly.")
    if is_ag:
        print(json.dumps({"decision": "deny", "reason": msg}))
        return 0
    print(msg, file=sys.stderr)
    return 2


def data_home_root() -> str:
    home = (os.environ.get(DATA_HOME_ENV) if DATA_HOME_ENV else None) or DATA_HOME_DEFAULT
    return resolved(home) if home else ""


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except Exception:
        return 0
    is_ag = isinstance(payload.get("toolCall"), dict)
    if is_ag:
        tc = payload["toolCall"]
        if tc.get("name") not in ("edit_file", "write_file"):
            return allow(True)
        args = tc.get("args") or {}
        raw = args.get("Path") or args.get("file_path") or ""
    else:
        if payload.get("tool_name") not in ("Edit", "Write", "MultiEdit", "NotebookEdit"):
            return 0
        ti = payload.get("tool_input") or {}
        raw = ti.get("file_path") or ti.get("notebook_path") or ""
    if not raw:
        return allow(is_ag)

    home = data_home_root()
    rp = resolved(raw)
    if home and (rp == home or rp.startswith(home + "/")):
        rel = rp[len(home) + 1:]
        for frag, why in DATA_PROTECTED:
            f = frag.replace("\\", "/").lower()
            if (rel.startswith(f) or rel == f.rstrip("/")) if f.endswith("/") else rel == f:
                return block(raw, why, is_ag)
        return allow(is_ag)

    workspaces = payload.get("workspacePaths") or []
    default_root = str(Path(__file__).resolve().parents[2])
    root = resolved(os.environ.get("CLAUDE_PROJECT_DIR") or payload.get("cwd") or (workspaces[0] if workspaces else default_root))
    p = norm(raw)
    if not (p.startswith(("/", "~")) or re.match(r"^[a-z]:/", p)):
        rel_repo = p.lstrip("./")
    elif root and rp.startswith(root + "/"):
        rel_repo = rp[len(root) + 1:]
    else:
        return allow(is_ag)

    if home and (rel_repo == "data" or rel_repo.startswith("data/")):
        return block(raw, f"local data is centralized in {DATA_HOME_DEFAULT or ('$' + DATA_HOME_ENV)}, never in a repo-local data/ folder", is_ag)

    for frag, why in PROTECTED_AT_ROOT:
        if rel_repo.startswith(frag) or rel_repo == frag.rstrip("/"):
            return block(raw, why, is_ag)
    for frag, why in PROTECTED:
        hit = (rel_repo.startswith(frag) or f"/{frag}" in rel_repo) if frag.endswith("/") else rel_repo == frag
        if hit:
            return block(raw, why, is_ag)
    for suf, why in PROTECTED_SUFFIXES:
        if rel_repo.endswith(suf):
            return block(raw, why, is_ag)
    return allow(is_ag)


if __name__ == "__main__":
    sys.exit(main())
