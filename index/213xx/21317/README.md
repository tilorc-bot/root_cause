# 21317: recast Float to Rational when using `real_roots` on an expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21317](https://github.com/sympy/sympy/issues/21317) |
| **State** | open |
| **Labels** | `solvers.nsolve` |
| **Opened** | 2021-04-14 |
| **Updated** | 2021-05-19 |

## Body

I did not expect spurious solutions from an equation with Floats, but see example [here](https://stackoverflow.com/a/67083991/1089161)
