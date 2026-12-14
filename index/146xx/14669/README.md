# 14669: #13361 causes performance regression in subs, count_ops, dsolve

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14669](https://github.com/sympy/sympy/issues/14669) |
| **State** | open |
| **Labels** | `Performance`, `core`, `core.evalf` |
| **Opened** | 2018-04-29 |
| **Updated** | 2019-02-10 |

## Body

Offending PR: #13361

dsolve 153% increase in speed

Benchmark results:

- http://www.moorepants.info/misc/sympy-asv/#logic.LogicSuite.time_dpll2
- http://www.moorepants.info/misc/sympy-asv/#large_exprs.TimeLargeExpressionOperations.time_count_ops
- http://www.moorepants.info/misc/sympy-asv/#large_exprs.TimeLargeExpressionOperations.time_subs
