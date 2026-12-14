# 8029: Minimal unsatisfiable subset

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8029](https://github.com/sympy/sympy/issues/8029) |
| **State** | open |
| **Labels** | `Enhancement`, `logic` |
| **Opened** | 2014-09-13 |
| **Updated** | 2014-09-13 |

## Body

The SAT solver should provide a way to give a minimal unsatisfiable subset of clauses for unsatisfiable set of clauses, also known as a unsatisfiable core. Note that "minimal" here means locally minimal, not globally minimal. A minimal unsatisfiable subset of clauses is a subset of an unsatisfiable subset of clauses for which every proper subset if satisfiable. These are useful for giving "hints" about why a given logic expression is unsatisfiable, and for the assumptions it can give clues as to why a given expression is true or false, or why a new fact creates an inconsistency, because it removes everything except those clauses that are necessary to "prove" the given thing. 

For the DPLL solver, we should add support to generate this from the internal information in the solver, since this is the most efficient way to do it. If/when we add support for external black-box solvers that don't provide this functionality like pycosat, we can use a bisection algorithm described at http://www.slideshare.net/pvcpvc9/lecture17-31382688. See https://github.com/conda/conda/blob/25ef0c604170727c424c98b0a279f69a730cb3c5/conda/logic.py#L616-L714 for an implementation. This is significantly faster than the naive way of "remove one clause at a time until the subset is unsatisfiable, then repeat until you no longer find a smaller one", as you may have thousands of clauses, but the unsatisfiable core is typically only a few dozen tops (at least for the SAT problems found in conda).

This algorithm is also a lot easier to implement than modifying the DPLL algorithm, so if this is needed it is a good start. 

