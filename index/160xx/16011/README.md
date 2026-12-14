# 16011: TypeError in as_independent

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16011](https://github.com/sympy/sympy/issues/16011) |
| **State** | open |
| **Labels** | `SymPy Live` |
| **Opened** | 2019-02-17 |
| **Updated** | 2019-02-17 |

## Body

`sqrt(144*x**6 + 408*x**3 + 290).as_independent(Symbol('x', positive=True), as_Add=False)` raises `TypeError`. Without `as_Add=False` error is the same.
