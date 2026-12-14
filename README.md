# root_cause

A catalogue of [SymPy](https://github.com/sympy/sympy) issues that records, for
each catalogued issue, a runnable check of the bug, where in SymPy's code it
happens, and which other issues share its root cause. Claims of a shared root
cause are kept with their evidence and what was not checked, so they can be
re-verified later instead of taken on trust.

Most of the content is written by a language model (Codex) and checked by
non-LLM tools; everything a model wrote says which model, reasoning effort and
prompt version produced it. Claims of a shared root cause state the level of
evidence they rest on (see Clusters) rather than waiting for a person to
confirm them.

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

- `entry.json`, following [`schema/entry.schema.json`](schema/entry.schema.json)
  (schema version 2);
- `repro.py`, the reproduction script, unless the entry gives a reason why
  none is possible;
- `working.diff`, if the reviewing agent left changes in its SymPy copy (see
  "Duplicates, related issues and the working diff").

An entry is valid only with **all** of:

1. **kind** from the vocabulary (`bug`, `enhancement`, `documentation`,
   `question`, `discussion`);
2. either **`repro.py`** meeting the contract below, or a **`no_script_reason`**
   from a fixed list (`not-a-bug`, `needs-reporter-info`, `platform-specific`,
   `external-dependency`, `not-observable-from-python`, `nondeterministic`)
   with an explanation; a bug is never excused as `not-a-bug`;
3. for bugs: a **symptom** and at least one **location record** (below);
4. if there is a script: **`last_run`**, the result of its last run on SymPy
   master with the 40-character SymPy commit it ran against. The record must
   be consistent (outcome, exit code and `BUG:` line agree, see the contract),
   the script must not be broken, the commit must not be a placeholder and,
   in CI, must exist on SymPy master; dates must be real and not in the future;
5. **provenance**: model id (or `human`), reasoning effort, prompt version and
   date. Model-written `repro.py`, `working.diff` and cluster evidence files
   carry the same as a `provenance:` line, so entries from a weaker model can
   be filtered or re-reviewed later.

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
by `ast`; otherwise the renamed file and the snippet, with the function that
now contains the snippet as the current symbol; otherwise `stale`) and
writes [`derived/locations.json`](derived/locations.json) with an index from
the current symbol and file to the issues and clusters that point there, each
record listed once per place, so "which issues involve
`Expr._eval_interval`?" is a lookup.

## Reproduction-script contract

`repro.py` runs as `python repro.py` against SymPy master with no arguments
and:

| Exit | Meaning | Output |
| --- | --- | --- |
| `0` | correct behaviour observed: the bug is fixed | no `BUG:` line |
| `1` | the bug is still present | one stdout line starting `BUG:`; for exceptions `BUG: exception <Type>: <message>` from the caught exception |
| anything else | the script itself is broken | |

The script must **assert the correct behaviour** (compare with the right
value, or check that no exception is raised), not just print a result. A
contradictory run counts as a broken script: exit 1 without a `BUG:` line (an
uncaught exception also exits 1 in Python), exit 0 with one, and a run whose
output was longer than the runner keeps (the cut part could hold a `BUG:`
line), so cut output is never read as a pass. The `BUG:` line should be
deterministic (no timings or addresses), since re-runs compare it. Scripts
for hangs bound their own run time and report `BUG: timeout`. The
classification lives in [`tools/rclib/repro.py`](tools/rclib/repro.py).

**What the static check guarantees, and what not.** The validator looks for
the shape of a check: a `BUG:` string in the code (the header comment does
not count), a comparison that involves a computed value, an assertion, or an
exception handler that reports a `BUG:` line or exits non-zero, and an
explicit exit that can be non-zero. That rejects scripts that only print and
checks on literals only. It cannot prove that the check is reachable, or that
it tests the right thing: a script can pass it and still assert nothing
useful. Whether a script is meaningful rests on review and on its re-runs.

`run-repros` re-runs scripts and **fails when a result disagrees with the
recorded `last_run`** (outcome, exit code, `BUG:` line and exception type):
on pull requests each changed script runs at the SymPy commit its entry
records (so a disagreement means the record is wrong); a dispatch runs on
master (a disagreement means the record is out of date). Each script runs in
its own process group, which is killed at the timeout and when it exits.

## Duplicates, related issues and the working diff

A reviewing agent gets every index record, catalogue entry and cluster
record as files and answers one open question: is this issue a duplicate of,
or does it share a root cause with, any other issue; what was checked and
what was not. `duplicates.answer` holds that answer and
`duplicates.considered` the agent's own shortlist: each issue it seriously
considered, the part of it, the verdict (`duplicate`, `same-root-cause`,
`related`, `unrelated`, `uncertain`) and the evidence. No retrieval step
chooses candidates for it.

The agent works on a writable copy of SymPy. Whatever it changed there by the
end of the review is its **working diff**: a record of what it tried while
investigating, **not a proposed fix**. The automation takes it, applies it to
a clean copy of the same commit, and re-runs this issue's script and the
scripts of the issues the agent considered, before and after.
`working_diff` in the entry records the status (`empty` is a normal result),
the files and line counts, the replay (each script's outcome and `BUG:` line
before and after, classified the same way), and the run context (model,
effort, prompt version, and any clusters or entries hidden from the agent for
a held-out test); `working.diff` holds the diff itself when it is complete,
small enough and passes a secret scan. A diff that a text diff cannot fully
carry (cut at the size limit, binary, empty or special files, executable
bits) is `incomplete`, and so is a replay that did not apply cleanly or
skipped scripts; `problems` says what is missing.

**Replay results are recorded for later study.** No evidence level is derived
from them: so far no review has left a non-empty working diff, and the
replay has not been tested on real ones.

## Clusters: shared root causes

`clusters/<NNNN-slug>/` holds one shared root cause:

- `cluster.json` ([schema](schema/cluster.schema.json)): title, evidence
  level, location records of the shared code, and members (issue, which part
  of it, evidence level, which of the cluster's locations that part reaches,
  evidence file, the fix commit for `merged-fix`, provenance);
- `README.md` and `proposals/<issue>.md`: the evidence, in the format of
  [`clusters/TEMPLATE.md`](clusters/TEMPLATE.md): shared root cause, evidence,
  differences, and what was **not** checked. Every section must have content.

A cluster states the **level of evidence** its claim rests on, for each
member and for the cluster as a whole (derived: the lowest member level),
from [`schema/vocabulary.yml`](schema/vocabulary.yml), weakest first:

| Level | Meaning | Checked by the validator |
| --- | --- | --- |
| `code-reading` | judged from reading code (and possibly reproducing each issue) | the reviewer's claim |
| `reproduced-traced` | both reproduced and traced to the same code by experiment | **the reviewer's claim, not verified**: for a model-written member, the model says it ran such an experiment |
| `working-diff-replay` | one working diff, replayed completely on a clean copy, changes the result of both scripts | a member's entry must have a complete replay that changed both scripts; the automation does not assign this level yet |
| `merged-fix` | one merged upstream fix changes both | both members record the same `fix_commit`, which must exist on SymPy master |

There is no queue waiting for a person: a verdict is as good as its level,
and anyone can raise a level by adding the evidence. A pair listed in
`rejected.json` cannot be in one cluster at any level.
[`clusters/rejected.json`](clusters/rejected.json) lists pairs a person
rejected; the automation never proposes them again.

| # | Issues | Shared root cause | Relation | Evidence level |
| --- | --- | --- | --- | --- |
| [0001](clusters/0001-eval-interval-pole-inside-function-argument/README.md) | [sympy#30319](https://github.com/sympy/sympy/issues/30319) (example 4), [sympy#31760](https://github.com/sympy/sympy/issues/31760) | `Expr._eval_interval` misses a jump in the antiderivative when the pole is inside a function's argument | Partial | `code-reading` (hand-written; both reproduced, shared check found by reading; fix untested on example 4) |

## How the pieces fit

```
sync_index.py ──> index/ (all open issues, raw)
                    │
add-issue workflow ─┴─> PR "Catalogue issue N": index record + placeholder entry
                         │   validate check: FAILS (placeholder)
                         ▼
private automation (polls PRs, never runs code from this repo on its host):
  1. Codex in an isolated container, with index/, catalogue/ and clusters/
     as read-only files and a writable SymPy copy: repro.py, entry, and the
     open duplicate question answered with its own shortlist
  2. non-LLM gate: schema, vocabulary, allowed files, secret scan,
     re-runs repro.py in a container, replays the working diff on a clean
     SymPy copy, checks cluster proposals, then pushes to the PR branch
                         │
                         ▼
  push to PR ──> validate (passes once the entry is complete)
             └─> run-repros (re-runs the script at its recorded commit)
                         │
                         ▼
               a person reviews and merges (or rejects)
```

### Workflows (GitHub-hosted runners only)

| Workflow | Trigger | Permissions | What it does |
| --- | --- | --- | --- |
| `add-issue` | dispatch with an issue number | contents, pull-requests, checks: write | `tools/open_issue_pr.sh N`: branch `add-issue/N`, index record, placeholder entry, PR, and a failing `validate` check |
| `add-new-issues` | dispatch; nightly schedule written but commented out | same | the same for every open issue that `index/` lacks or records as closed (new, missed or reopened, at any number), oldest first, up to a limit of PRs actually opened (issues that already have a branch do not count). An issue that already has a catalogue entry gets a PR on `refresh-index/<n>` that only updates its index record |
| `validate` | every PR and push to main | contents: read | the validator's tests, then `tools/validate.py`; on PRs also requires a complete entry for every issue whose `catalogue/` files the PR changes (a change to `index/` alone requires nothing). Required check on `main` |
| `run-repros` | PRs that change `catalogue/`; dispatch for the whole catalogue; nightly schedule commented out | contents: read, no secrets | `tools/run_repros.py`: on PRs each changed script at its recorded SymPy commit, on dispatch against master; results in the job summary and as an artifact. Fails for broken scripts and for any disagreement with the recorded result |

PRs opened with the workflow token do not trigger `pull_request` workflows,
so `add-issue` posts the `validate` result itself. Later pushes by the
automation's own account do trigger `validate` and `run-repros`.

### Tools

| Script | Purpose |
| --- | --- |
| `tools/sync_index.py` | fetch issue metadata into `index/` (`--issue N`, `--all-open`, `--list-missing`) |
| `tools/validate.py` | non-LLM validation of entries, clusters and rejected pairs; with `--sympy-repo`, locations and every recorded commit against a SymPy clone |
| `tools/run_repros.py` | run scripts with the exit-code contract and compare with the record (`--at-recorded-commit`) |
| `tools/tests/` | tests of the validator (`python -m pytest tools/tests`) |
| `tools/derive.py` | re-resolve locations against master; rebuild `derived/` |
| `tools/open_issue_pr.sh` | open an add-issue PR, or an index refresh for a catalogued issue (used by the workflows) |
| `tools/open_missing_prs.sh` | open PRs for a list of issues up to a limit of PRs opened (add-new-issues) |
| `tools/rclib/` | shared library, mirrored from the private automation |

## Adding or confirming by hand

- To catalogue an issue, run the `add-issue` workflow, or write `entry.json`
  and `repro.py` yourself with `"model": "human"` in the provenance.
- To strengthen a cluster member, add the evidence (an experiment that traces
  both to the same code, or a merged fix with its `fix_commit`) to its
  evidence file and raise its `evidence_level`; the cluster's level follows.
  To reject a proposed pair, remove the member and add the pair to
  `clusters/rejected.json`.
