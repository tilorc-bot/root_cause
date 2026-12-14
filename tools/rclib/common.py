"""Paths and file helpers shared by the catalogue tools and the private poller.

This package is mirrored byte-for-byte between tilorc-bot/root_cause
(tools/rclib) and the private automation repository (rclib). The automation
never imports it from a catalogue checkout; it uses its own reviewed copy.
"""

from __future__ import annotations

import json
import os
import re
from pathlib import Path

ISSUE_URL = "https://github.com/sympy/sympy/issues/{n}"
PROVENANCE_RE = re.compile(
    r"provenance: model=(?P<model>\S+) reasoning_effort=(?P<effort>\S+) "
    r"prompt_version=(?P<prompt>\S+) date=(?P<date>\d{4}-\d{2}-\d{2})"
)


def shard(number: int) -> str:
    """Directory shard for an issue number: 31760 -> '317xx'.

    Each shard holds at most 100 issues, well under GitHub's 1,000-entry
    limit for directory listings in the web UI.
    """
    return f"{int(number) // 100:03d}xx"


def index_dir(root: Path, number: int) -> Path:
    return Path(root) / "index" / shard(number) / str(number)


def entry_dir(root: Path, number: int) -> Path:
    return Path(root) / "catalogue" / shard(number) / str(number)


def load_json(path: Path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def dump_json(obj, path: Path) -> None:
    """Write JSON deterministically (stable key order as given, 2-space indent)."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        json.dump(obj, f, indent=2, ensure_ascii=False)
        f.write("\n")
    os.replace(tmp, path)


def load_yaml(path: Path):
    import yaml  # PyYAML; only safe_load is used

    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)


def iter_entry_dirs(root: Path):
    base = Path(root) / "catalogue"
    if not base.is_dir():
        return
    for s in sorted(base.iterdir()):
        if s.is_dir():
            for d in sorted(s.iterdir(), key=lambda p: int(p.name) if p.name.isdigit() else -1):
                if d.is_dir():
                    yield d


def iter_index_dirs(root: Path):
    base = Path(root) / "index"
    if not base.is_dir():
        return
    for s in sorted(base.iterdir()):
        if s.is_dir():
            for d in s.iterdir():
                if d.is_dir() and d.name.isdigit():
                    yield d


def iter_cluster_dirs(root: Path):
    base = Path(root) / "clusters"
    if not base.is_dir():
        return
    for d in sorted(base.iterdir()):
        if d.is_dir() and re.match(r"^\d{4}-", d.name):
            yield d


def provenance_line(prov: dict) -> str:
    return (
        f"provenance: model={prov['model']} reasoning_effort={prov.get('reasoning_effort') or 'none'} "
        f"prompt_version={prov.get('prompt_version') or 'none'} date={prov['date']}"
    )


def find_provenance(text: str):
    m = PROVENANCE_RE.search(text)
    return m.groupdict() if m else None
