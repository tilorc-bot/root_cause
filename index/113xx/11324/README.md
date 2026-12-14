# 11324: str representation of HolonomicFunction should be valid Python

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11324](https://github.com/sympy/sympy/issues/11324) |
| **State** | open |
| **Labels** | `holonomic` |
| **Opened** | 2016-06-29 |
| **Updated** | 2016-08-06 |

## Body

the str representation of HolonomicFunction should be valid Python, using Function('f'), so I can just ode.subs(f(x), (cos(x)/x)**2) to evaluate it.

This came up in https://github.com/sympy/sympy/issues/11320#issuecomment-229497355

