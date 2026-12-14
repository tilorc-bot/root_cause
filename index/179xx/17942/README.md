# 17942: KeyError in Series

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17942](https://github.com/sympy/sympy/issues/17942) |
| **State** | open |
| **Labels** | `concrete` |
| **Opened** | 2019-11-21 |
| **Updated** | 2019-11-22 |

## Body

`Sum((-1)**n*((1/n)+1),(n, 1, oo)).doit()`
