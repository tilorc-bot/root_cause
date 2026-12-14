# 13634: integrate(exp(-x**2 - 1/x**2), x) isn't computed

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13634](https://github.com/sympy/sympy/issues/13634) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2017-11-22 |
| **Updated** | 2019-02-27 |

## Body

It could not solve `integrate(exp(-x**2-1/x**2),x)`, where as maxima and mathematica could do it.
