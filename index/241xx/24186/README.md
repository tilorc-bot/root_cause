# 24186: NoConvergence in betainc_regularized

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24186](https://github.com/sympy/sympy/issues/24186) |
| **State** | open |
| **Labels** | `core.evalf` |
| **Opened** | 2022-10-27 |
| **Updated** | 2022-10-27 |

## Body

`betainc_regularized(128, 1048704, 0, S.Half).evalf()` raises `mpmath.libmp.libhyper.NoConvergence: Hypergeometric series converges too slowly. Try increasing maxterms.`

Where should I increase maxterms?
