# 19789: Is there a difference between And(a,b) and a and b?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19789](https://github.com/sympy/sympy/issues/19789) |
| **State** | open |
| **Labels** | `gotcha`, `logic` |
| **Opened** | 2020-07-17 |
| **Updated** | 2020-07-31 |

## Body

In some cases `And(a,b)` returns `a`, while `a and b` return `True`.
