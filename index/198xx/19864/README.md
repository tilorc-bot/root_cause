# 19864: integrate(ln(cos(x)), [x, 0, pi/2]) ?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19864](https://github.com/sympy/sympy/issues/19864) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2020-07-31 |
| **Updated** | 2020-08-10 |

## Body

[the answer](https://www.wolframalpha.com/input/?i=integrate+ln+sin+x+dx+from+x%3D0+to+pi%2F2) is said to be (-π/2)ln2. But how can I get it with sympy? I have tested the following in sympy and live.sympy.org. Thanks
```
>>> from sympy import *
>>> x = symbols('x')
>>> integrate(ln(cos(x)), [x, 0, pi/2])
Integral(log(cos(x)), (x, 0, pi/2))
>>> simplify(integrate(ln(cos(x)), [x, 0, pi/2]))
Integral(log(cos(x)), (x, 0, pi/2))
```
