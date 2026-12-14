"""Code-location records that survive renames and line drift.

A location record (see schema/entry.schema.json, $defs/location) pins a
suspect piece of SymPy code three ways: path and line range at a recorded
commit, the qualified symbol (sympy.core.expr.Expr._eval_interval), and a
verbatim snippet of the suspect lines. To find the same code on a later
commit, resolve() tries, in order:

1. the symbol, looked up with the ast module in the same path (then the
   snippet is searched inside the symbol to narrow the line range);
2. the file's new path if git reports it renamed, again by symbol and then
   by snippet;
3. the snippet anywhere in the original or renamed file.

If none of these works the location is marked stale. Nothing here executes
SymPy code; files are read with `git show` and parsed with ast.
"""

from __future__ import annotations

import ast
import subprocess
from functools import lru_cache


def _git(repo: str, *args: str) -> str | None:
    p = subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True)
    return p.stdout if p.returncode == 0 else None


@lru_cache(maxsize=512)
def git_show(repo: str, commit: str, path: str) -> str | None:
    return _git(repo, "show", f"{commit}:{path}")


def rev_parse(repo: str, rev: str) -> str:
    out = _git(repo, "rev-parse", rev)
    if not out:
        raise ValueError(f"unknown revision {rev}")
    return out.strip()


def module_of_path(path: str) -> str | None:
    """sympy/core/expr.py -> sympy.core.expr; sympy/integrals/__init__.py -> sympy.integrals."""
    if not (path.startswith("sympy/") and path.endswith(".py")):
        return None
    mod = path[:-3].replace("/", ".")
    if mod.endswith(".__init__"):
        mod = mod[: -len(".__init__")]
    return mod


def component_of_path(path: str) -> str | None:
    """sympy/core/expr.py -> core.expr (the catalogue's 'component' facet)."""
    mod = module_of_path(path)
    if mod is None or mod == "sympy":
        return None
    return mod[len("sympy."):]


def qualname_parts(symbol: str, path: str) -> list[str] | None:
    mod = module_of_path(path)
    if mod is None or not symbol.startswith(mod + "."):
        return None
    return symbol[len(mod) + 1:].split(".")


def find_symbol(source: str, parts: list[str]) -> tuple[int, int] | None:
    """Line range (1-based, inclusive, decorators included) of a qualified def/class."""
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return None
    body = tree.body
    node = None
    for name in parts:
        node = None
        for child in body:
            if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and child.name == name:
                node = child
            elif isinstance(child, (ast.Assign, ast.AnnAssign)) and name == parts[-1]:
                targets = child.targets if isinstance(child, ast.Assign) else [child.target]
                if any(isinstance(t, ast.Name) and t.id == name for t in targets):
                    node = child
        if node is None:
            return None
        body = getattr(node, "body", [])
    start = min([node.lineno] + [d.lineno for d in getattr(node, "decorator_list", [])])
    return start, node.end_lineno


def _norm(lines):
    return [l.strip() for l in lines if l.strip()]


def find_snippet(source: str, snippet: str, within: tuple[int, int] | None = None) -> tuple[int, int] | None:
    """Locate the snippet by its non-blank stripped lines; returns a 1-based inclusive range."""
    want = _norm(snippet.splitlines())
    if not want:
        return None
    lines = source.splitlines()
    lo, hi = (within[0] - 1, within[1]) if within else (0, len(lines))
    idx = [i for i in range(lo, min(hi, len(lines))) if lines[i].strip()]
    stripped = [lines[i].strip() for i in idx]
    k = len(want)
    for j in range(len(stripped) - k + 1):
        if stripped[j:j + k] == want:
            return idx[j] + 1, idx[j + k - 1] + 1
    return None


def check_at_commit(repo: str, loc: dict) -> list[str]:
    """Errors that make a location record inconsistent at its own recorded commit."""
    errs = []
    src = git_show(repo, loc["sympy_commit"], loc["path"])
    if src is None:
        return [f"{loc['path']} does not exist at {loc['sympy_commit'][:10]}"]
    a, b = loc["lines"]
    n = len(src.splitlines())
    if not (1 <= a <= b <= n):
        errs.append(f"lines {a}-{b} outside {loc['path']} ({n} lines)")
    elif find_snippet(src, loc["snippet"], (a, b)) is None:
        errs.append(f"snippet does not match {loc['path']} lines {a}-{b} at {loc['sympy_commit'][:10]}")
    if loc["path"].startswith("sympy/") and loc["path"].endswith(".py"):
        if not loc.get("symbol"):
            errs.append(f"{loc['path']}: symbol is required for Python files in the sympy package")
        else:
            parts = qualname_parts(loc["symbol"], loc["path"])
            if parts is None:
                errs.append(f"symbol {loc['symbol']} is not in module {module_of_path(loc['path'])}")
            else:
                rng = find_symbol(src, parts)
                if rng is None:
                    errs.append(f"symbol {loc['symbol']} not found in {loc['path']} at {loc['sympy_commit'][:10]}")
                elif not (rng[0] <= a and b <= rng[1]):
                    errs.append(f"lines {a}-{b} are not inside {loc['symbol']} (lines {rng[0]}-{rng[1]})")
    return errs


def renamed_path(repo: str, old_commit: str, new_commit: str, path: str) -> str | None:
    out = _git(repo, "diff", "-M", "--name-status", "--diff-filter=R", old_commit, new_commit)
    for line in (out or "").splitlines():
        parts = line.split("\t")
        if len(parts) == 3 and parts[1] == path:
            return parts[2]
    return None


def enclosing_symbol(source: str, path: str, a: int, b: int) -> str | None:
    """Qualified name of the innermost def/class that contains lines a-b, or None."""
    mod = module_of_path(path)
    if not mod:
        return None
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return None
    best: list[str] = []

    def walk(body, prefix):
        nonlocal best
        for n in body:
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                if n.lineno <= a and b <= n.end_lineno:
                    best = prefix + [n.name]
                    walk(n.body, prefix + [n.name])
    walk(tree.body, [])
    return mod + "." + ".".join(best) if best else None


def resolve(repo: str, loc: dict, target: str) -> dict:
    """Find the location on commit `target`. Returns status and the current path, lines and symbol.

    The symbol returned is the name the code has on `target`: when the recorded
    symbol is gone but the snippet is found, it is the def/class that now
    encloses the snippet (a renamed function), not the recorded name."""
    paths = [loc["path"]]
    if git_show(repo, target, loc["path"]) is None:
        new = renamed_path(repo, loc["sympy_commit"], target, loc["path"])
        paths = [new] if new else []
    symbol = loc.get("symbol")
    name_tail = symbol.split(".")[-2:] if symbol else None
    for path in paths:
        src = git_show(repo, target, path)
        if src is None:
            continue
        parts = qualname_parts(symbol, loc["path"]) if symbol else None
        rng = find_symbol(src, parts) if parts else None
        if rng is not None:
            snip = find_snippet(src, loc["snippet"], rng)
            status = "found" if snip else "symbol-only"
            new_symbol = symbol if path == loc["path"] else (
                (module_of_path(path) + "." + ".".join(parts)) if module_of_path(path) else symbol)
            return {"status": status if path == loc["path"] else "renamed", "path": path,
                    "lines": list(snip or rng), "symbol": new_symbol, "how": "symbol"}
        snip = find_snippet(src, loc["snippet"])
        if snip:
            return {"status": "snippet-only", "path": path, "lines": list(snip),
                    "symbol": enclosing_symbol(src, path, *snip), "recorded_symbol": symbol, "how": "snippet"}
    return {"status": "stale", "path": loc["path"], "lines": loc["lines"], "symbol": symbol, "how": None,
            "tail": name_tail}


def build_index(records: list[tuple[str, dict, dict]]) -> dict:
    """records: (ref, location, resolution) with ref like 'issue:31760' or 'cluster:0001'.

    Returns {"by_symbol": {symbol: [hit...]}, "by_file": {path: [hit...]}} keyed on
    the resolved (current) symbol and path. Each record appears at most once
    per key and location kind.
    """
    by_symbol: dict[str, list] = {}
    by_file: dict[str, list] = {}
    seen = set()
    for ref, loc, res in records:
        hit = {"ref": ref, "kind": loc["kind"], "status": res["status"], "lines": res["lines"]}
        # One hit per record and key: the same location recorded twice (or two
        # records of one issue at the same place) is not stronger evidence.
        key = (ref, loc["kind"], res["path"], tuple(res["lines"]))
        if key in seen:
            continue
        seen.add(key)
        if res.get("symbol"):
            lst = by_symbol.setdefault(res["symbol"], [])
            if not any(h["ref"] == ref and h["kind"] == hit["kind"] for h in lst):
                lst.append(hit)
        lst = by_file.setdefault(res["path"], [])
        if not any(h["ref"] == ref and h["kind"] == hit["kind"] for h in lst):
            lst.append(hit)
    for d in (by_symbol, by_file):
        for k in d:
            d[k].sort(key=lambda h: h["ref"])
    return {"by_symbol": dict(sorted(by_symbol.items())), "by_file": dict(sorted(by_file.items()))}


def lookup(index: dict, token: str) -> list[tuple[str, dict]]:
    """Find index hits for a token such as 'Expr._eval_interval', '_eval_interval',
    'sympy/core/expr.py' or 'core/expr.py' (dotted-suffix / path-suffix match)."""
    out = []
    token = token.strip()
    if token.endswith(".py"):
        for path, hits in index.get("by_file", {}).items():
            if path == token or path.endswith("/" + token):
                out += [(path, h) for h in hits]
        return out
    for sym, hits in index.get("by_symbol", {}).items():
        if sym == token or sym.endswith("." + token):
            out += [(sym, h) for h in hits]
    return out
