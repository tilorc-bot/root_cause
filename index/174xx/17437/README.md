# 17437: RR[x].is_PID is False

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17437](https://github.com/sympy/sympy/issues/17437) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2019-08-16 |
| **Updated** | 2025-03-03 |

## Body

There's a condition at,
https://github.com/sympy/sympy/blob/ab14b02dba5a7e3e4fb1e807fc8a954f1047a1a1/sympy/polys/domains/polynomialring.py#L38
which requires `ring.domain.is_Exact`. I'm not sure it's needed.

cc @valglad 
