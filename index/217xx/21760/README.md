# 21760: Poly div is slow

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21760](https://github.com/sympy/sympy/issues/21760) |
| **State** | open |
| **Labels** | `Performance`, `polys` |
| **Opened** | 2021-07-19 |
| **Updated** | 2026-04-08 |

## Body

I noticed that `Poly(x**2016 - x**2015 + x**1008 + x**1003 + 1, x).div(Poly(x-1, x))` is slow. Is it expected?
