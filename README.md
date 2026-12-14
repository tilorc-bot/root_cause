# root_cause

A catalogue of [SymPy](https://github.com/sympy/sympy) issues that records, for
each catalogued issue, a runnable check of the bug, where in SymPy's code it
happens, and which other issues share its root cause. Claims of a shared root
cause are kept with their evidence and what was not checked, so they can be
re-verified later instead of taken on trust.

Most of the content is written by a language model (Codex) and checked by
non-LLM tools; everything a model wrote says which model, reasoning effort and
prompt version produced it. Nothing here has been reviewed by a person unless
it says `confirmed`.

**First test run:** [docs/test-run-2026-12-14.md](docs/test-run-2026-12-14.md)
(six issues, two models).

## Two tiers: index and catalogue

| Tier | Where | What it is | Who writes it |
| --- | --- | --- | --- |
| **Index** | `index/<shard>/<number>/` | Raw metadata of every open SymPy issue (about 4,750), fetched from the GitHub API: number, title, state, upstream labels, dates, URL, body. Search material for finding related issues. **It makes no claim about the issue.** | `tools/sync_index.py` only. Never edit by hand: the next sync overwrites it. |
| **Catalogue** | `catalogue/<shard>/<number>/` | An issue that meets the entry requirements below. | An LLM review or a person, checked by `tools/validate.py`. |

An issue counts as *catalogued* only when it has a valid
`catalogue/<shard>/<number>/entry.json`. Directories are sharded by hundreds
(`31760` lives in `317xx/`) so no directory has more than 100 children;
GitHub's web UI truncates listings at 1,000.

The index and the catalogue never share files, so a metadata sync never
conflicts with written content.

### Index record (`index/<shard>/<n>/`)

- `issue.json`: `number`, `title`, `state`, `state_reason`, `labels` (upstream
  labels, verbatim), `created_at`, `updated_at`, `closed_at`, `comments`
  (count), `url`, `body`. The issue author is not stored.
- `README.md`: the same, rendered for browsing.

### Catalogue entry (`catalogue/<shard>/<n>/`)

- `entry.json`, following [`schema/entry.schema.json`](schema/entry.schema.json);
- `repro.py`, the reproduction script, unless the entry gives a reason why
  none is possible.

An entry is valid only with **all** of:

1. **kind** from the vocabulary (`bug`, `enhancement`, `documentation`,
   `question`, `discussion`);
2. either **`repro.py`** meeting the contract below, or a **`no_script_reason`**
   from a fixed list (`not-a-bug`, `needs-reporter-info`, `platform-specific`,
   `external-dependency`, `not-observable-from-python`, `nondeterministic`)
   with an explanation;
3. for bugs: a **symptom** and at least one **location record** (below);
4. if there is a script: **`last_run`**, the result of its last run on SymPy
   master with the 40-character SymPy commit it ran against;
5. **provenance**: model id (or `human`), reasoning effort, prompt version and
   date. Model-written `repro.py` files and cluster evidence files carry the
   same as a `provenance:` line, so entries from a weaker model can be filtered
   or re-reviewed later.

### Labels: facets with a fixed vocabulary

All values come from [`schema/vocabulary.yml`](schema/vocabulary.yml), the one
place where terms are defined, each with a one-line definition. Free-form
labels are rejected; terms are added there deliberately, in a reviewed PR.

| Facet | How it is filled |
| --- | --- |
| `kind` | one value, judged |
| `symptom` | one value, bugs only, judged (`wrong-result`, `exception`, `hang-or-slow`, `unevaluated`, `wrong-form`, `inconsistent`, ...) |
| `mechanism` | the root-cause category, bugs only, judged, may be null (`missed-singularity`, `branch-cut`, `assumption-ignored`, ...) |
| `features` | what the input contains: vocabulary terms (`definite-integral`, `symbolic-parameter`, ...) or SymPy names (`atan`, `erf`, `Piecewise`) checked against the `sympy` namespace |
| `entry_points` | public SymPy names the reporter called (`sympy.integrate`), checked by resolving them in SymPy. An `integrate()` report can fail in `core.expr`, so this is kept apart from `component` |
| `component` | **derived** from the location records (`sympy/core/expr.py` gives `core.expr`), never assigned; the validator recomputes it |
| `exception_type` | **measured** from the script's `BUG: exception <Type>` line |
| `regression` | **measured** by a bisect; `unknown` until one is run |

A model that thinks a term is missing puts it in `proposed_terms`; the
validator accepts it but it is not a label until someone adds it to the
vocabulary. Terms stay general: a label that would only fit one root cause is
what a cluster record is for.

Upstream GitHub labels stay verbatim in the index. [`schema/upstream-labels.yml`](schema/upstream-labels.yml)
maps them to facet values (`Wrong Result` to symptom `wrong-result`,
`integrals.meijerg` to component `integrals.meijerint`; process and CI labels
are ignored). From it, `tools/derive.py` computes per entry the suggested
upstream labels and a flag when the catalogue disagrees with the upstream ones
(`derived/upstream-labels.json`).

### Location records: code locations that survive renames

Each location in an entry or cluster has: `kind` (`failure-site` where it
raises or returns the wrong value, `root-cause`, or `fix-site` from a merged
fix), `source` (`traceback`, `llm`, `human`, `fix-pr`), the `sympy_commit` it
was recorded at, `path`, `lines` at that commit, the qualified `symbol`
(`sympy.core.expr.Expr._eval_interval`) and a verbatim `snippet` of the
suspect lines as a content anchor. The validator checks all of these against
a SymPy clone at the recorded commit.

`tools/derive.py` re-resolves every location against current master (symbol
by `ast`; otherwise the renamed file and the snippet; otherwise `stale`) and
writes [`derived/locations.json`](derived/locations.json) with an index from
symbol and from file to the issues and clusters that point there, so "which
issues involve `Expr._eval_interval`?" is a lookup. Candidate retrieval uses
this index.

## Reproduction-script contract

`repro.py` runs as `python repro.py` against SymPy master with no arguments
and:

| Exit | Meaning | Output |
| --- | --- | --- |
| `0` | correct behaviour observed: the bug is fixed | anything |
| `1` | the bug is still present | one stdout line starting `BUG:`; for exceptions `BUG: exception <Type>: <message>` from the caught exception |
| anything else | the script itself is broken | |

The script must **assert the correct behaviour** (compare with the right
value, or check that no exception is raised), not just print a result. An
uncaught exception also exits 1 in Python, so exit 1 without a `BUG:` line is
counted as a broken script. Scripts for hangs bound their own run time and
report `BUG: timeout`. The classification lives in
[`tools/rclib/repro.py`](tools/rclib/repro.py).

## Clusters: shared root causes

`clusters/<NNNN-slug>/` holds one shared root cause:

- `cluster.json` ([schema](schema/cluster.schema.json)): title, status,
  location records, and members (issue, which part of it, status, evidence
  file, provenance);
- `README.md` and `proposals/<issue>.md`: the evidence, in the format of
  [`clusters/TEMPLATE.md`](clusters/TEMPLATE.md): shared root cause, evidence,
  differences, and what was **not** checked.

Status is `candidate` (proposed by an LLM, not checked by a person) or
`confirmed` (checked by a person), for the cluster and for each member.
Model-proposed members stay `candidate` until a person changes them.
[`clusters/rejected.json`](clusters/rejected.json) lists pairs a person
rejected; retrieval never proposes them again.

| # | Issues | Shared root cause | Relation | Status |
| --- | --- | --- | --- | --- |
| [0001](clusters/0001-eval-interval-pole-inside-function-argument/README.md) | [sympy#30319](https://github.com/sympy/sympy/issues/30319) (example 4), [sympy#31760](https://github.com/sympy/sympy/issues/31760) | `Expr._eval_interval` misses a jump in the antiderivative when the pole is inside a function's argument | Partial | confirmed (hand-written); fix untested on example 4 |

## How the pieces fit

```
sync_index.py ──> index/ (all open issues, raw)
                    │
add-issue workflow ─┴─> PR "Catalogue issue N": index record + placeholder entry
                         │   validate check: FAILS (placeholder)
                         ▼
private automation (polls PRs, never runs code from this repo on its host):
  1. retrieval: text similarity over index/ + clusters + location index
  2. Codex in an isolated container: repro.py, entry, duplicate judgment
  3. non-LLM gate: schema, vocabulary, allowed files, secret scan,
     re-runs repro.py in the container, then pushes to the PR branch
                         │
                         ▼
  push to PR ──> validate (passes once the entry is complete)
             └─> run-repros (runs the new script on SymPy master)
                         │
                         ▼
               a person reviews and merges (or rejects)
```

### Workflows (GitHub-hosted runners only)

| Workflow | Trigger | Permissions | What it does |
| --- | --- | --- | --- |
| `add-issue` | dispatch with an issue number | contents, pull-requests, checks: write | `tools/open_issue_pr.sh N`: branch `add-issue/N`, index record, placeholder entry, PR, and a failing `validate` check |
| `add-new-issues` | dispatch; nightly schedule written but commented out | same | the same for every open issue newer than the newest indexed one |
| `validate` | every PR and push to main | contents: read | `tools/validate.py`; on PRs also requires a complete entry for every issue the PR touches. Required check on `main` |
| `run-repros` | PRs that add or change a `repro.py`; dispatch for the whole catalogue; nightly schedule commented out | contents: read, no secrets | `tools/run_repros.py` against SymPy master, results per issue in the job summary and as an artifact. Fails only for broken scripts |

PRs opened with the workflow token do not trigger `pull_request` workflows,
so `add-issue` posts the `validate` result itself. Later pushes by the
automation's own account do trigger `validate` and `run-repros`.

### Tools

| Script | Purpose |
| --- | --- |
| `tools/sync_index.py` | fetch issue metadata into `index/` (`--issue N`, `--all-open`, `--list-newer`) |
| `tools/validate.py` | non-LLM validation of entries, clusters and rejected pairs |
| `tools/run_repros.py` | run scripts with the exit-code contract |
| `tools/derive.py` | re-resolve locations against master; rebuild `derived/` |
| `tools/open_issue_pr.sh` | open an add-issue PR (used by the workflows) |
| `tools/rclib/` | shared library, mirrored from the private automation |

## Adding or confirming by hand

- To catalogue an issue, run the `add-issue` workflow, or write `entry.json`
  and `repro.py` yourself with `"model": "human"` in the provenance.
- To confirm a cluster member, set its `status` to `confirmed` after checking
  the evidence; to reject a proposed pair, remove the member and add the pair
  to `clusters/rejected.json`.
