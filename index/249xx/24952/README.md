# 24952: Strange integration

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24952](https://github.com/sympy/sympy/issues/24952) |
| **State** | open |
| **Labels** | `Performance`, `integrals`, `polys` |
| **Opened** | 2023-03-22 |
| **Updated** | 2023-03-22 |

## Body

Consider the following example:

```
from sympy import *

s = Symbol('s')
t = Symbol('t', positive = True)

A = Matrix([[-2, 1],[1,-1]])
B = exp(-A*s)*Matrix([[1+cos(2*pi*s)],[0]])
C = B[0]
C

integrate(C, (s, 0, t)).doit()
```

There are two things that surprised me. First, the calculation takes a lot of time, despite the integral not really looking complicated. But more interestingly, the result - despite the fact that I applied `doit()` - still contains `Integral` terms, which, even more surprisingly, are actually [easy to calculate](https://www.wolframalpha.com/input?i=integrate+exp%283*s%2F2%29*exp%28-sqrt%285%29%2F2*s%29*cos%282*pi*s%29+s%3D0+to+t) and only contain elementary functions.

I couldn't figure out what is going on...
