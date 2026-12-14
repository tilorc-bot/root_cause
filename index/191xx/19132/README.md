# 19132: stats: Max of three Logistic RV returns -oo

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19132](https://github.com/sympy/sympy/issues/19132) |
| **State** | open |
| **Labels** | `Could Close`, `stats` |
| **Opened** | 2020-04-16 |
| **Updated** | 2020-07-25 |

## Body

Using git version a8eec2f93992cbee6eb666d9dc461ea30a56898b

from sympy.stats import *

a = Logistic('a', 0, 1)
b = Logistic('b', 0, 1)
c = Logistic('c', 0, 1)
E(Max(a, b, c)) evaluates to -oo

(but E(Max(a, b)) evaluates to 1)

It seems to me that the E(Max(a,b,c)) result is wrong -- or am I doing something wrong?

