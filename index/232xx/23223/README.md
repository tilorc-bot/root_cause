# 23223: Wrong integration results of trigonometric functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23223](https://github.com/sympy/sympy/issues/23223) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise`, `integrals.definite` |
| **Opened** | 2022-03-09 |
| **Updated** | 2024-09-15 |

## Body

I have a lot of problems using trigonometric functions, Piecewise, Abs and Integral.

Here's the simplest case :
```
from sympy import *

theta = Symbol("theta", real=True)
theta_range = (theta, -pi / 2, pi / 2)

f = Abs(cos(theta))

I = Integral(f, theta_range)
I.doit()
```

It outputs :
```
0
```

I use sympy 1.10 and python 3.9.7.

