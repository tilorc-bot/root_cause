# 8533: sin(x) + 1 is nonnegative

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8533](https://github.com/sympy/sympy/issues/8533) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2014-11-27 |
| **Updated** | 2019-03-23 |

## Body

For any real `x`, both `sin(x) + 1` and `cos(x) + 1` should be known to be nonnegative; or, at least, it would be nice to `solve(cos(x) + 1 >= 0)`.

Would be even nicer if `floor(sin(x)/3 + 1/3)` would simplify to 0 (wolfram alpha does that).

