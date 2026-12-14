# 27886: Optimizing subs() Performance: Single-Pass Substitution and Delayed Evaluation Strategies

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27886](https://github.com/sympy/sympy/issues/27886) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-04-03 |
| **Updated** | 2025-04-03 |

## Body

## subs() Performance Roadmap

|── **Problem Statement**
│   |─ Long-standing Issue (opened Oct 9, 2021 by @nguyenthanhvuh)
│   │     - `.subs() `is significantly slower than `.xreplace() `for large expressions.
│   │     - Example: 27.35s for subs vs. 0.058s for xreplace.
│   |─ @oscarbenjamin's Comments (Oct 9-10, 2021)
│         - Each `subs()` call re-evaluates the expression (e.g., Add.flatten),
│           causing repeated computation.
│         - Suggests that delaying evaluation until after substitutions
│           might help, but notes challenges due to automatic evaluation.
│         - Recommends exploring a new `_eval_subs_dict` method to support
│           batched substitutions.
|── **Incremental Improvement Plan**
│   |─ **Step 1: Expand Substitution Dictionary**
│   │     - Create an expand_substitution_dict() function to fully resolve chained substitutions.
│   │     - Example:
│   │       { x: x + y, y: y + 2*z, z: z + 1 }  →  { x: x + y + 2*z + 1, y: y + 2*z + 1, z: z + 1 }
│   |─ **Step 2: Single-Pass Substitution Function**
│   │     - Implement a single_pass_subs() function that uses the expanded dictionary
│   │       to perform substitutions in one traversal.
│   |─ **Step 3: Benchmark and Testing**
│         - Add comprehensive benchmarks comparing subs() and xreplace() on various expressions.
│         - Ensure regression tests maintain correctness.
|── **Alternative API Proposal (Long-term Strategy)**
│   |─ **`_eval_subs_dict` Method**
│   │     - Develop a new API method (`_eval_subs_dict`) that handles a dict of replacements
│   │       in one pass, while preserving backward compatibility.
│   |─ **Delayed Evaluation**
│         - Explore delaying evaluation (e.g., using `evaluate`/`doit`) until after all substitutions are applied.
│         - Assess the impact on SymPy’s automatic evaluation model.
|── Integration & Documentation


## Additional Details

**Why Not Just Use xreplace()?**
Although xreplace() is fast, it lacks the evaluation behavior of subs(). Our goal is not to have people simply switch to xreplace(), but to provide a robust, high-performance substitution method that preserves the symbolic evaluation semantics of subs().

**References:**

- Original Issue: [subs is slow](https://github.com/sympy/sympy/issues/22240) (Oct 9, 2021)
- Oscar’s Comments: Oct 9-10, 2021
- Related Discussions: [#17280](https://github.com/sympy/sympy/issues/17280) and subsequent PRs in pharmpy and PyTorch (e.g., [pytorch#124208](https://github.com/pytorch/pytorch/issues/124208)).
