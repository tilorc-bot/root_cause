# 7052: simplify returns a complicated factored form instead of a simpler result

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7052](https://github.com/sympy/sympy/issues/7052) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `simplify` |
| **Opened** | 2013-07-24 |
| **Updated** | 2021-11-19 |

## Body

```
Given the code snippet:

from sympy import S, simplify, symbols
w, x, y, z = symbols('w x y z')
q = -2*x*y*(z/2 - S(1)/2) + z + z/w
simplify(q)

This used to simplify to
-x*y*(z - 1) + z + z/w
but now it simplifies to
(w*(-x*y*(z - 1) + z) + z)/w
which looks more complicated to me.

Bisect leads me to commit 3305c73b265691be4a411971cdbbd8e39e8810ca
Author: Chris Smith <smichr@gmail.com>
Date:   Wed Mar 27 22:41:50 2013 +0545

    modifications to simplify

    == add quick exit for simplify if expr is Atom

    == 3712: try return factored expression more often

    == 3730: use as_content_primitive and cancel

from https://github.com/sympy/sympy/pull/1925
```

Original issue for #7052: http://code.google.com/p/sympy/issues/detail?id=3953
Original author: https://code.google.com/u/102137482174297837682/

