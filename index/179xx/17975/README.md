# 17975: -cos(15*pi/7) - 3*cos(17*pi/7) + 3*sin(pi/14) + cos(pi/7)!=0

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17975](https://github.com/sympy/sympy/issues/17975) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2019-11-27 |
| **Updated** | 2019-11-27 |

## Body

```
>>> from sympy import *
>>> R=Rational
>>> start
[-cos(15*pi/7) - 3*cos(17*pi/7) + 3*sin(pi/14) + cos(pi/7), 0, pi/2]
>>> float(start[0])
1.1818212630765742e-125
>>> -cos(15*pi/7) - 3*cos(17*pi/7) + 3*sin(pi/14) + cos(pi/7)==0
False
>>> float(cos(17*pi/7)),float(sin(pi/14))
(0.2225209339563144, 0.2225209339563144)
>>> simplify(-cos(15*pi/7) - 3*cos(17*pi/7) + 3*sin(pi/14) + cos(pi/7))
-cos(15*pi/7) - 3*cos(17*pi/7) + 3*sin(pi/14) + cos(pi/7)
>>> -cos(R(15)*pi/R(7)) - R(3)*cos(R(17)*pi/R(7)) + R(3)*sin(pi/R(14)) + cos(pi/R(7))
-cos(15*pi/7) - 3*cos(17*pi/7) + 3*sin(pi/14) + cos(pi/7)
>>> simplify(-cos(R(15)*pi/R(7)) - R(3)*cos(R(17)*pi/R(7)) + R(3)*sin(pi/R(14)) + cos(pi/R(7)))
-cos(15*pi/7) - 3*cos(17*pi/7) + 3*sin(pi/14) + cos(pi/7)
>>> -cos(R(15)*pi/R(7)) - R(3)*cos(R(17)*pi/R(7)) + R(3)*sin(pi/R(14)) + cos(pi/R(7))==0
False
>>> trigsimp(-cos(R(15)*pi/R(7)) - R(3)*cos(R(17)*pi/R(7)) + R(3)*sin(pi/R(14)) + cos(pi/R(7)))
-cos(15*pi/7) - 3*cos(17*pi/7) + 3*sin(pi/14) + cos(pi/7)
