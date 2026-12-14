# 15705: Max(0, Min(-a, a)) unchanged

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15705](https://github.com/sympy/sympy/issues/15705) |
| **State** | open |
| **Labels** | `functions`, `functions.elementary.piecewise` |
| **Opened** | 2018-12-28 |
| **Updated** | 2019-04-03 |

## Body

Similarly, `Min(0, Max(-a,a))` is unchanged. Both expressions should simplify to zero.
