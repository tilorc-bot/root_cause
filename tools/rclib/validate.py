"""Non-LLM validation of catalogue entries and cluster records.

Static checks need only PyYAML and jsonschema. check_names() additionally
imports SymPy to resolve entry points and SymPy-name features, and
check_locations() needs a SymPy git clone; callers run those where SymPy is
available (CI, or the isolated container on the automation host).
"""

from __future__ import annotations

import copy
import json
import re
from pathlib import Path

from .common import (find_provenance, index_dir, iter_cluster_dirs, iter_entry_dirs,
                     load_json, load_yaml, shard)
from .locations import component_of_path
from .repro import BUG_EXC_RE

ENTRY_FILES = {"entry.json", "repro.py", "notes.md"}
SYMPY_NAME_RE = re.compile(r"^[A-Za-z][A-Za-z0-9_]*$")


def _inject(node, vocab):
    if isinstance(node, dict):
        if "x-vocabulary" in node:
            node = dict(node)
            node["enum"] = sorted(vocab[node["x-vocabulary"]])
        return {k: _inject(v, vocab) for k, v in node.items()}
    if isinstance(node, list):
        return [_inject(v, vocab) for v in node]
    return node


class Catalogue:
    def __init__(self, root):
        import jsonschema

        self.root = Path(root)
        self.vocab = load_yaml(self.root / "schema" / "vocabulary.yml")
        entry = load_json(self.root / "schema" / "entry.schema.json")
        self.entry_schema = _inject(entry, self.vocab)
        cluster = load_json(self.root / "schema" / "cluster.schema.json")
        cluster = json.loads(json.dumps(cluster).replace('"entry.schema.json#/$defs/', '"#/$defs/'))
        cluster["$defs"] = self.entry_schema["$defs"]
        self.cluster_schema = cluster
        V = jsonschema.Draft202012Validator
        self.entry_validator = V(self.entry_schema)
        self.cluster_validator = V(self.cluster_schema)

    # -- helpers -------------------------------------------------------------
    def _schema_errors(self, validator, obj, where):
        out = []
        for e in sorted(validator.iter_errors(obj), key=lambda e: list(e.absolute_path)):
            path = "/".join(str(p) for p in e.absolute_path) or "(top)"
            msg = e.message if len(e.message) < 300 else e.message[:300] + "..."
            out.append(f"{where}: {path}: {msg}")
        return out

    def cluster_ids(self):
        return {d.name[:4] for d in iter_cluster_dirs(self.root)}

    # -- entries -------------------------------------------------------------
    def check_entry_obj(self, entry, where, repro_text=None, number=None):
        errs = self._schema_errors(self.entry_validator, entry, where)
        if errs:
            return errs
        n = entry["issue"]
        if number is not None and n != number:
            errs.append(f"{where}: issue is {n}, directory says {number}")
        feats = set(self.vocab["features"])
        for f in entry["features"]:
            if f not in feats and not SYMPY_NAME_RE.match(f):
                errs.append(f"{where}: features: {f!r} is neither a vocabulary term nor a SymPy name")
        derived = sorted({c for c in (component_of_path(l["path"]) for l in entry["locations"]) if c})
        if sorted(entry["component"]) != derived:
            errs.append(f"{where}: component must be derived from locations: expected {derived}, got {entry['component']}")
        for i, loc in enumerate(entry["locations"]):
            a, b = loc["lines"]
            if a > b:
                errs.append(f"{where}: locations/{i}: line range {a}-{b} is reversed")
            if loc["path"].startswith("sympy/") and loc["path"].endswith(".py") and not loc.get("symbol"):
                errs.append(f"{where}: locations/{i}: symbol is required for {loc['path']}")
        prov = entry["provenance"]
        if prov["model"] != "human" and (not prov.get("reasoning_effort") or not prov.get("prompt_version")):
            errs.append(f"{where}: provenance: model-written entries need reasoning_effort and prompt_version")
        lr = entry["last_run"]
        if lr is not None:
            if lr["outcome"] == "bug-present" and not (lr.get("bug_line") or "").startswith("BUG:"):
                errs.append(f"{where}: last_run: bug-present needs the script's BUG: line")
            m = BUG_EXC_RE.match(lr.get("bug_line") or "")
            want = m.group(1) if m else None
            if entry["exception_type"] != want:
                errs.append(f"{where}: exception_type must be {want!r} (measured from last_run.bug_line)")
        elif entry["exception_type"] is not None:
            errs.append(f"{where}: exception_type must be null without a run")
        known = self.cluster_ids()
        for c in entry["duplicates"]["clusters"]:
            if c not in known:
                errs.append(f"{where}: duplicates: cluster {c} does not exist")
        if entry["reproduction"]["script"] == "repro.py":
            if repro_text is None:
                errs.append(f"{where}: reproduction.script is repro.py but the file is missing")
            else:
                errs += self.check_repro_text(repro_text, where)
        elif repro_text is not None:
            errs.append(f"{where}: repro.py exists but reproduction.script is null")
        if not index_dir(self.root, n).joinpath("issue.json").is_file():
            errs.append(f"{where}: no index record index/{shard(n)}/{n}/issue.json")
        return errs

    def check_repro_text(self, text, where):
        errs = []
        if not find_provenance(text):
            errs.append(f"{where}: repro.py has no '# provenance: ...' header line")
        if "BUG:" not in text:
            errs.append(f"{where}: repro.py never prints a 'BUG:' line (see the reproduction contract)")
        try:
            compile(text, "repro.py", "exec")
        except SyntaxError as e:
            errs.append(f"{where}: repro.py does not parse: {e}")
        return errs

    def check_entry_dir(self, d: Path):
        where = str(d.relative_to(self.root))
        errs = []
        if not d.name.isdigit():
            return [f"{where}: directory name must be the issue number"]
        n = int(d.name)
        if d.parent.name != shard(n):
            errs.append(f"{where}: belongs in catalogue/{shard(n)}/{n}")
        extra = sorted(p.name for p in d.iterdir() if p.name not in ENTRY_FILES)
        if extra:
            errs.append(f"{where}: unexpected files {extra}")
        ej = d / "entry.json"
        if not ej.is_file():
            return errs + [f"{where}: entry.json is missing"]
        try:
            entry = load_json(ej)
        except ValueError as e:
            return errs + [f"{where}/entry.json: not JSON: {e}"]
        if isinstance(entry, dict) and entry.get("state") == "requested":
            return errs + [f"{where}: issue {n} is requested for promotion but has no entry yet "
                           f"(entry.json is the add-issue placeholder)"]
        rp = d / "repro.py"
        repro = rp.read_text(encoding="utf-8") if rp.is_file() else None
        return errs + self.check_entry_obj(entry, where + "/entry.json", repro, n)

    # -- clusters ------------------------------------------------------------
    def check_cluster_dir(self, d: Path):
        where = str(d.relative_to(self.root))
        cj = d / "cluster.json"
        if not cj.is_file():
            return [f"{where}: cluster.json is missing"]
        c = load_json(cj)
        errs = self._schema_errors(self.cluster_validator, c, where + "/cluster.json")
        if errs:
            return errs
        if c["id"] != d.name[:4]:
            errs.append(f"{where}: id {c['id']} does not match directory")
        if not (d / "README.md").is_file():
            errs.append(f"{where}: README.md is missing")
        seen = set()
        for m in c["members"]:
            if m["issue"] in seen:
                errs.append(f"{where}: issue {m['issue']} listed twice")
            seen.add(m["issue"])
            ev = d / m["evidence"]
            if not ev.is_file():
                errs.append(f"{where}: evidence file {m['evidence']} is missing")
            elif m["provenance"]["model"] != "human" and not find_provenance(ev.read_text(encoding="utf-8")):
                errs.append(f"{where}: {m['evidence']} is model-written but has no provenance line")
            if m["provenance"]["model"] != "human" and m["status"] != "candidate":
                errs.append(f"{where}: member {m['issue']}: model-proposed members stay 'candidate' until a person confirms them")
            if not index_dir(self.root, m["issue"]).joinpath("issue.json").is_file():
                errs.append(f"{where}: member {m['issue']} has no index record")
        if c["status"] == "confirmed" and not any(m["status"] == "confirmed" for m in c["members"]):
            errs.append(f"{where}: a confirmed cluster needs confirmed members")
        return errs

    def check_rejected(self):
        p = self.root / "clusters" / "rejected.json"
        if not p.is_file():
            return ["clusters/rejected.json is missing"]
        data = load_json(p)
        errs = []
        ref = re.compile(r"^(issue:[1-9][0-9]*|cluster:[0-9]{4})$")
        for i, r in enumerate(data.get("pairs", [])):
            for k in ("a", "b", "reason", "rejected_by", "date"):
                if k not in r:
                    errs.append(f"clusters/rejected.json: pairs/{i}: missing {k}")
            for k in ("a", "b"):
                if k in r and not ref.match(str(r[k])):
                    errs.append(f"clusters/rejected.json: pairs/{i}: {k} must look like issue:N or cluster:NNNN")
        return errs

    # -- whole catalogue -----------------------------------------------------
    def validate_all(self, require=()):
        errs = []
        have = set()
        for d in iter_entry_dirs(self.root):
            errs += self.check_entry_dir(d)
            if d.name.isdigit():
                have.add(int(d.name))
        for d in iter_cluster_dirs(self.root):
            errs += self.check_cluster_dir(d)
        errs += self.check_rejected()
        for n in sorted(set(require) - have):
            errs.append(f"issue {n}: changed in this pull request but has no catalogue entry "
                        f"(catalogue/{shard(n)}/{n}/entry.json)")
        return errs


def check_names(entries: list[dict], vocab: dict) -> list[str]:
    """Resolve entry points and SymPy-name features by importing SymPy."""
    import importlib

    import sympy

    def resolve(dotted):
        parts = dotted.split(".")
        obj = sympy
        for i, p in enumerate(parts[1:], 1):
            if hasattr(obj, p):
                obj = getattr(obj, p)
                continue
            try:
                obj = importlib.import_module(".".join(parts[: i + 1]))
            except ImportError:
                return None
        return obj

    errs = []
    feats = set(vocab["features"])
    for e in entries:
        w = f"issue {e['issue']}"
        for ep in e["entry_points"]:
            if resolve(ep) is None:
                errs.append(f"{w}: entry point {ep} does not resolve in SymPy {sympy.__version__}")
        for f in e["features"]:
            if f not in feats and not hasattr(sympy, f):
                errs.append(f"{w}: feature {f!r} is not a vocabulary term and not a name in the sympy namespace")
    return errs


def entry_point_modules(entry_points: list[str]) -> list[str]:
    """Modules (as components, e.g. integrals.integrals) that define the entry points. Imports SymPy."""
    import importlib

    import sympy

    out = set()
    for ep in entry_points:
        parts = ep.split(".")
        obj = sympy
        for i, p in enumerate(parts[1:], 1):
            if hasattr(obj, p):
                obj = getattr(obj, p)
            else:
                try:
                    obj = importlib.import_module(".".join(parts[: i + 1]))
                except ImportError:
                    obj = None
                    break
        mod = getattr(obj, "__module__", None) or getattr(obj, "__name__", None)
        if isinstance(mod, str) and mod.startswith("sympy."):
            out.add(mod[len("sympy."):])
    return sorted(out)
