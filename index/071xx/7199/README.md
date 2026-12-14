# 7199: chopping occurs too early in Mul

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7199](https://github.com/sympy/sympy/issues/7199) |
| **State** | open |
| **Labels** | `core.evalf`, `imported` |
| **Opened** | 2013-11-09 |
| **Updated** | 2019-04-15 |

## Body

chopping occurs for any number in a Mul, apparently, not only the final result. This is sub-optimal. e.g. (pi/65).n(chop=.01) rounds to
zero because the 1/65 rounds to less than 0.02 and is
replaced with zero even though if the rounding was delayed
until the multiplication by pi occured, it wouldn't have
been rounded.


Original issue for #7199: http://code.google.com/p/sympy/issues/detail?id=4100
Original author: https://code.google.com/u/117933771799683895267/

