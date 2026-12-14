# 28246: Improve `satisfiable` API for SMT theories

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28246](https://github.com/sympy/sympy/issues/28246) |
| **State** | open |
| **Labels** | `assumptions`, `logic` |
| **Opened** | 2025-07-14 |
| **Updated** | 2025-07-28 |

## Body

Currently the [satisfiable](https://docs.sympy.org/latest/modules/logic.html#sympy.logic.inference.satisfiable) function has a parameter called `use_lra_theory` for checking the satisfiability of boolean formulas containing inequalities. As we are planning to add a EUF theory and perhaps other SMT theories, it would be good to have one simple uniform way of indicating which SMT theories should be used, and we should depreciate the `use_lra_theory` parameter. 

Alternatively, as the main purpose of these theories is for the assumption system, it may be better to simply not have a way to use `satisfiable` as a theory solver and implement this functionality at level of the SAT solver class. If we're planning on using the SAT solver in an incremental way, the assumptions would need to interact with the SAT solver function instead of `satisfiable` anyway.
