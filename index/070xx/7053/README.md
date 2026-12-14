# 7053: simplify result of solve((-a*sin(theta)*cos(phi) - b*cos(theta)*sin(phi)), theta)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7053](https://github.com/sympy/sympy/issues/7053) |
| **State** | open |
| **Labels** | `simplify`, `solvers` |
| **Opened** | 2013-07-25 |
| **Updated** | 2022-01-25 |

## Body

```
In [81]: print solve(trigsimp((-a*sin(theta)*cos(phi) - b*cos(theta)*sin(phi))/cos(theta)), theta)
[-atan(b*tan(phi)/a)]

In [82]: print solve((-a*sin(theta)*cos(phi) - b*cos(theta)*sin(phi)), theta)
[2*atan((-a*tan(phi/2)**2 + a + sqrt(a**2*tan(phi/2)**4 - 2*a**2*tan(phi/2)**2 + a**2 + 4*b**2*tan(phi/2)**2))/(2*b*tan(phi/2))), -2*atan((a*tan(phi/2)**2 - a + sqrt(a**2*tan(phi/2)**4 - 2*a**2*tan(phi/2)**2 + a**2 + 4*b**2*tan(phi/2)**2))/(2*b*tan(phi/2)))]
```
The two solutions should be the same (at least they should be, since the equations differ only by a factor of 1/cos(phi)).  But I can't for the life of me get the second one to simplify (to anything).
