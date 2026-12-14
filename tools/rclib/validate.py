"""Non-LLM validation of catalogue entries and cluster records.

Static checks need only PyYAML and jsonschema. check_names() additionally
imports SymPy to resolve entry points and SymPy-name features, and
check_locations() needs a SymPy git clone; callers run those where SymPy is
available (CI, or the isolated container on the automation host).
"""

from __future__ import annotations

import datetime as dt
import json
import re
import subprocess
from pathlib import Path

from .common import (find_provenance, index_dir, iter_cluster_dirs, iter_entry_dirs,
                     load_json, load_yaml, shard)
from .locations import component_of_path
from .repro import BUG_EXC_RE, last_run_errors, static_errors

ENTRY_FILES = {"entry.json", "repro.py", "working.diff", "notes.md"}
SYMPY_NAME_RE = re.compile(r"^[A-Za-z][A-Za-z0-9_]*$")
# Ordered from weakest to strongest; see schema/vocabulary.yml, evidence_level.
EVIDENCE_LEVELS = ["code-reading", "reproduced-traced", "working-diff-replay", "merged-fix"]
EVIDENCE_SECTIONS = ["shared root cause", "evidence", "differences", "not checked"]
EARLIEST = dt.date(2005, 1, 1)  # before SymPy's first commit


def placeholder_commit(sha: str) -> bool:
    """A syntactically valid but made-up commit id: a repeated pattern (0000..., deadbeef...,
    0123456789abcdef...) or very few distinct digits. A real SHA-1 has about 15 distinct hex digits.
    Whether the commit exists is checked separately against a SymPy clone (commit_errors)."""
    if len(set(sha)) <= 4:
        return True
    return any(sha == (sha[:k] * (len(sha) // k + 1))[:len(sha)] for k in range(1, 21))


RFC3339 = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(\.\d+)?(Z|[+-](0\d|1[0-4]):[0-5]\d)$")
CLOCK_SKEW = dt.timedelta(minutes=10)


def date_errors(value: str, what: str, with_time: bool) -> list[str]:
    """A real date between 2005 and now.

    with_time: an RFC 3339 date-time with a valid offset, not later than now
    (plus a few minutes of clock skew). Without: a calendar date not later
    than today in the latest time zone (UTC+14), since a person may write a
    local date."""
    now = dt.datetime.now(dt.timezone.utc)
    try:
        if with_time:
            if not RFC3339.match(value):
                raise ValueError("not an RFC 3339 date-time with a valid time zone offset")
            t = dt.datetime.fromisoformat(value.replace("Z", "+00:00")).astimezone(dt.timezone.utc)
            if t > now + CLOCK_SKEW:
                return [f"{what}: {value} is in the future"]
            d = t.date()
        else:
            d = dt.date.fromisoformat(value)
            if d > (now + dt.timedelta(hours=14)).date():
                return [f"{what}: {value} is in the future"]
    except ValueError as e:
        return [f"{what}: invalid date {value!r} ({e})"]
    if d < EARLIEST:
        return [f"{what}: date {value} is before 2005"]
    return []


def _sections(md: str) -> dict[str, str]:
    """Body text of each required section: headings (including subheadings) and comments removed."""
    out = {}
    heads = list(re.finditer(r"^(#{2,3})\s+(.+?)\s*$", md, re.M))
    for want in EVIDENCE_SECTIONS:
        hit = next((h for h in heads if h.group(2).strip().lower().startswith(want)), None)
        if hit is None:
            continue
        nxt = next((h for h in heads if h.start() > hit.start() and len(h.group(1)) <= len(hit.group(1))), None)
        body = md[hit.end(): nxt.start() if nxt else len(md)]
        body = re.sub(r"<!--.*?-->", "", body, flags=re.S)
        body = "\n".join(l for l in body.splitlines() if not l.lstrip().startswith("#"))
        out[want] = " ".join(body.split())
    return out


def evidence_section_errors(md: str, template: str | None = None) -> list[str]:
    """The evidence file must have the four sections of clusters/TEMPLATE.md, each with its own content
    (not only subheadings, and not the template's placeholder text)."""
    errs = []
    have = _sections(md)
    tpl = _sections(template) if template else {}
    for want in EVIDENCE_SECTIONS:
        if want not in have:
            errs.append(f"section '{want}' is missing")
        elif len(re.sub(r"[\s*_>|`-]", "", have[want])) < 20:
            errs.append(f"section '{want}' is empty")
        elif tpl.get(want) and have[want] == tpl[want]:
            errs.append(f"section '{want}' still has the template's text")
    return errs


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
    def check_entry_obj(self, entry, where, repro_text=None, number=None, diff_text=None):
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
            errs += self._location_errors(loc, f"{where}: locations/{i}")
        prov = entry["provenance"]
        errs += self._provenance_errors(prov, f"{where}: provenance")
        rep = entry["reproduction"]
        if entry["kind"] == "bug" and rep["no_script_reason"] == "not-a-bug":
            errs.append(f"{where}: reproduction: a bug cannot be excused with no_script_reason not-a-bug")
        lr = entry["last_run"]
        if lr is not None:
            errs += [f"{where}: last_run: {m}" for m in last_run_errors(lr)]
            if lr["outcome"] in ("script-error", "timeout"):
                errs.append(f"{where}: last_run: the script is broken ({lr['outcome']}); "
                            "an entry needs a script that meets the contract")
            if placeholder_commit(lr["sympy_commit"]):
                errs.append(f"{where}: last_run: sympy_commit {lr['sympy_commit']} is a placeholder")
            errs += date_errors(lr["ran_at"], f"{where}: last_run: ran_at", True)
            m = BUG_EXC_RE.match(lr.get("bug_line") or "")
            want = m.group(1) if m else None
            if entry["exception_type"] != want:
                errs.append(f"{where}: exception_type must be {want!r} (measured from last_run.bug_line)")
        elif entry["exception_type"] is not None:
            errs.append(f"{where}: exception_type must be null without a run")
        intro = entry["regression"]["introduced_in"]
        if intro and placeholder_commit(intro):
            errs.append(f"{where}: regression: introduced_in {intro} is a placeholder")
        if (entry["regression"]["status"] == "regression") != bool(intro):
            errs.append(f"{where}: regression: introduced_in is set exactly when status is regression")
        dup = entry["duplicates"]
        if dup["reviewed"] and not dup["answer"]:
            errs.append(f"{where}: duplicates: a reviewed entry needs the answer to the duplicate question")
        if not dup["reviewed"] and (dup["answer"] or dup["considered"]):
            errs.append(f"{where}: duplicates: answer and considered are only recorded when reviewed is true")
        if any(c["issue"] == n for c in dup["considered"]):
            errs.append(f"{where}: duplicates: the issue cannot be considered a duplicate of itself")
        known = self.cluster_ids()
        for c in dup["clusters"]:
            if c not in known:
                errs.append(f"{where}: duplicates: cluster {c} does not exist")
        if rep["script"] == "repro.py":
            if repro_text is None:
                errs.append(f"{where}: reproduction.script is repro.py but the file is missing")
            else:
                errs += self.check_repro_text(repro_text, where)
        elif repro_text is not None:
            errs.append(f"{where}: repro.py exists but reproduction.script is null")
        errs += self._working_diff_errors(entry, where, diff_text)
        if not index_dir(self.root, n).joinpath("issue.json").is_file():
            errs.append(f"{where}: no index record index/{shard(n)}/{n}/issue.json")
        return errs

    def _location_errors(self, loc, where):
        errs = []
        a, b = loc["lines"]
        if a > b:
            errs.append(f"{where}: line range {a}-{b} is reversed")
        if loc["path"].startswith("sympy/") and loc["path"].endswith(".py") and not loc.get("symbol"):
            errs.append(f"{where}: symbol is required for {loc['path']}")
        if placeholder_commit(loc["sympy_commit"]):
            errs.append(f"{where}: sympy_commit {loc['sympy_commit']} is a placeholder")
        return errs

    def _provenance_errors(self, prov, where):
        errs = []
        if prov["model"] != "human" and (not prov.get("reasoning_effort") or not prov.get("prompt_version")):
            errs.append(f"{where}: model-written records need reasoning_effort and prompt_version")
        errs += date_errors(prov["date"], f"{where}: date", False)
        return errs

    def _working_diff_errors(self, entry, where, diff_text):
        wd = entry["working_diff"]
        errs = []
        if wd is None:
            if diff_text is not None:
                errs.append(f"{where}: working.diff exists but working_diff is null")
            return errs
        w = f"{where}: working_diff"
        if placeholder_commit(wd["base_commit"]):
            errs.append(f"{w}: base_commit is a placeholder")
        if wd["status"] == "recorded":
            if wd["file"] != "working.diff":
                errs.append(f"{w}: a recorded diff is in working.diff")
            if diff_text is None:
                errs.append(f"{w}: working.diff is missing")
            elif not find_provenance(diff_text):
                errs.append(f"{where}: working.diff has no provenance line")
        elif wd["file"] is not None or diff_text is not None:
            errs.append(f"{w}: only a recorded diff has a working.diff file (status {wd['status']})")
        if wd["status"] in ("recorded", "too-large", "withheld") and not wd["files_changed"]:
            errs.append(f"{w}: a captured diff changes at least one file")
        if wd["status"] in ("empty", "not-captured") and (wd["files_changed"] or wd["replay"]
                                                         or wd["replay_status"] != "not-run"):
            errs.append(f"{w}: status {wd['status']} changes no files and has no replay")
        if wd["status"] == "incomplete" and not wd["problems"]:
            errs.append(f"{w}: an incomplete diff says what is missing in problems")
        if wd["replay_status"] == "complete":
            if wd["problems"] or wd["status"] not in ("recorded", "too-large", "withheld") or not wd["replay"]:
                errs.append(f"{w}: a complete replay needs a complete diff, replayed scripts and no problems")
        elif wd["replay_status"] == "incomplete" and not wd["problems"]:
            errs.append(f"{w}: an incomplete replay says why in problems")
        elif wd["replay_status"] == "not-run" and wd["replay"]:
            errs.append(f"{w}: replay_status not-run with replay results")
        lr = entry["last_run"]
        for i, r in enumerate(wd["replay"]):
            if r["changed"] != (r["before"] != r["after"] or r["before_line"] != r["after_line"]):
                errs.append(f"{w}: replay/{i}: changed must say whether the outcome or the BUG line differs")
            if r["script"] == "this-entry":
                if r["issue"] != entry["issue"]:
                    errs.append(f"{w}: replay/{i}: this-entry names issue {r['issue']}")
                if lr is None or r["before"] != lr["outcome"] or r["before_line"] != lr["bug_line"]:
                    errs.append(f"{w}: replay/{i}: the baseline of this entry's script must be its last_run")
        return errs

    def check_repro_text(self, text, where):
        errs = []
        if not find_provenance(text):
            errs.append(f"{where}: repro.py has no '# provenance: ...' header line")
        errs += [f"{where}: repro.py: {m}" for m in static_errors(text)]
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
        wp = d / "working.diff"
        diff = wp.read_text(encoding="utf-8", errors="replace") if wp.is_file() else None
        return errs + self.check_entry_obj(entry, where + "/entry.json", repro, n, diff)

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
        for i, loc in enumerate(c["locations"]):
            errs += self._location_errors(loc, f"{where}: locations/{i}")
        errs += self._provenance_errors(c["provenance"], f"{where}: provenance")
        seen = set()
        checked = set()
        template = self._template()
        rejected = self._rejected_pairs()
        for m in c["members"]:
            w = f"{where}: member {m['issue']}" + (f" ({m['part']})" if m["part"] else "")
            key = (m["issue"], m["part"])
            if key in seen:
                errs.append(f"{w}: listed twice")
            seen.add(key)
            for li in m["locations"]:
                if not 0 <= li < len(c["locations"]):
                    errs.append(f"{w}: location index {li} does not exist")
            if (m["evidence_level"] == "merged-fix") != (m["fix_commit"] is not None):
                errs.append(f"{w}: fix_commit is given exactly when evidence_level is merged-fix")
            elif m["evidence_level"] == "merged-fix" and not any(
                    o["issue"] != m["issue"] and o["evidence_level"] == "merged-fix" and o["fix_commit"] == m["fix_commit"]
                    for o in c["members"]):
                errs.append(f"{w}: merged-fix needs another member with the same fix_commit (one fix changes both)")
            if m["evidence_level"] == "working-diff-replay" and not self._replay_backs(c, m):
                errs.append(f"{w}: working-diff-replay needs a catalogue entry of a member whose complete "
                            f"replay changed both this member's script and another member's")
            if (f"issue:{m['issue']}", f"cluster:{c['id']}") in rejected:
                errs.append(f"{w}: issue {m['issue']} / cluster {c['id']} is a rejected pair")
            for o in c["members"]:
                if o["issue"] < m["issue"] and (f"issue:{m['issue']}", f"issue:{o['issue']}") in rejected:
                    errs.append(f"{w}: issues {o['issue']} and {m['issue']} are a rejected pair")
            if m["fix_commit"] and placeholder_commit(m["fix_commit"]):
                errs.append(f"{w}: fix_commit is a placeholder")
            errs += self._provenance_errors(m["provenance"], f"{w}: provenance")
            ev = d / m["evidence"]
            if not ev.is_file():
                errs.append(f"{w}: evidence file {m['evidence']} is missing")
            else:
                text = ev.read_text(encoding="utf-8")
                if m["provenance"]["model"] != "human" and not find_provenance(text):
                    errs.append(f"{w}: {m['evidence']} is model-written but has no provenance line")
                if m["evidence"] not in checked:
                    checked.add(m["evidence"])
                    errs += [f"{where}/{m['evidence']}: {x}" for x in evidence_section_errors(text, template)]
            if not index_dir(self.root, m["issue"]).joinpath("issue.json").is_file():
                errs.append(f"{w}: no index record")
        if len({m["issue"] for m in c["members"]}) < 2:
            errs.append(f"{where}: a cluster needs at least two different issues")
        lowest = min((m["evidence_level"] for m in c["members"]), key=EVIDENCE_LEVELS.index)
        if c["evidence_level"] != lowest:
            errs.append(f"{where}: evidence_level is derived: the lowest member level, {lowest}, "
                        f"not {c['evidence_level']}")
        return errs

    def _template(self):
        p = self.root / "clusters" / "TEMPLATE.md"
        return p.read_text(encoding="utf-8") if p.is_file() else None

    def _rejected_pairs(self):
        p = self.root / "clusters" / "rejected.json"
        try:
            pairs = load_json(p).get("pairs", []) if p.is_file() else []
        except ValueError:
            pairs = []
        return {(r.get("a"), r.get("b")) for r in pairs} | {(r.get("b"), r.get("a")) for r in pairs}

    def _entries(self):
        if not hasattr(self, "_entry_cache"):
            self._entry_cache = {}
            for d in iter_entry_dirs(self.root):
                try:
                    e = load_json(d / "entry.json")
                    if isinstance(e, dict) and isinstance(e.get("issue"), int):
                        self._entry_cache[e["issue"]] = e
                except (OSError, ValueError):
                    pass
        return self._entry_cache

    def _replay_backs(self, c, m) -> bool:
        """Some member's catalogue entry has a complete replay that changed m's script and another member's."""
        issues = {x["issue"] for x in c["members"]}
        for n in issues:
            wd = (self._entries().get(n) or {}).get("working_diff") or {}
            if wd.get("replay_status") != "complete":
                continue
            changed = {r["issue"] for r in wd.get("replay", []) if r.get("changed")}
            if m["issue"] in changed and (changed & issues) - {m["issue"]}:
                return True
        return False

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


def commit_errors(sympy_repo: str, commits: list[tuple[str, str]], master: str = "origin/master") -> list[str]:
    """Each (where, sha) must be a commit in the SymPy clone that is on `master`.

    Uses git only on the given SymPy clone (a trusted checkout), never on the catalogue."""
    errs = []
    seen: dict[str, str | None] = {}
    for where, sha in commits:
        if sha not in seen:
            p = subprocess.run(["git", "-C", sympy_repo, "cat-file", "-e", f"{sha}^{{commit}}"],
                               capture_output=True, text=True)
            if p.returncode != 0:
                seen[sha] = "is not a SymPy commit"
            else:
                q = subprocess.run(["git", "-C", sympy_repo, "merge-base", "--is-ancestor", sha, master],
                                   capture_output=True, text=True)
                seen[sha] = None if q.returncode == 0 else f"is not on SymPy {master}"
        if seen[sha]:
            errs.append(f"{where}: commit {sha[:12]} {seen[sha]}")
    return errs


def entry_commits(entry: dict, where: str) -> list[tuple[str, str]]:
    """Every commit id an entry records, for commit_errors."""
    out = []
    if entry.get("last_run"):
        out.append((f"{where}: last_run", entry["last_run"]["sympy_commit"]))
    if (entry.get("regression") or {}).get("introduced_in"):
        out.append((f"{where}: regression", entry["regression"]["introduced_in"]))
    if entry.get("working_diff"):
        out.append((f"{where}: working_diff", entry["working_diff"]["base_commit"]))
    return out
