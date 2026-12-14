# 21865: Coeff incorrect result

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21865](https://github.com/sympy/sympy/issues/21865) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2021-08-12 |
| **Updated** | 2021-08-14 |

## Body

expr = (t*x + 1) / z
expr.coeff(t) should return x/z, but returns zero
expr.expand().coeff(t) returns the correct value
