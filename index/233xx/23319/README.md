# 23319: testing limit of n*tan(pi/n) results in incorrect answer in 1.7rc1+

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23319](https://github.com/sympy/sympy/issues/23319) |
| **State** | open |
| **Labels** | `limits` |
| **Opened** | 2022-04-05 |
| **Updated** | 2026-06-07 |

## Body

from __future__ import division
from sympy import *
x, y, z, t = symbols('x y z t')
k, m, n = symbols('k m n', integer=True)
f, g, h = symbols('f g h', cls=Function)
init_printing()
A_n = n*tan(pi/n)
limit(A_n, n, oo)

The result should be pi, but sympy returns 0 in versions later than 1.6.2.  I used maxima and live.sympy.org to confirm the correct answer.

A git bisect between 1.6.2 and 1.7rc1 returns '[267a4fdc881cfb6c9b3ad6db7d41266b94d65692] Using is_meromorphic() for limit evaluations' as the commit which causes the break.

Let me know if you need more information on this.
