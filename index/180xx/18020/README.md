# 18020: Evalf doesn't evaluate all expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18020](https://github.com/sympy/sympy/issues/18020) |
| **State** | open |
| **Labels** | `core.evalf` |
| **Opened** | 2019-12-08 |
| **Updated** | 2019-12-08 |

## Body

`(-1/(2*sqrt(x)*tan(pi*sqrt(x)))).evalf()` returns `-0.5*x**(0.5)/tan(pi*sqrt(x))`. One sqrt is not evaluated.
