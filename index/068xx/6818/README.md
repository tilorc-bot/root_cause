# 6818: checksol seems to hang when checking solutions of this eq:

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6818](https://github.com/sympy/sympy/issues/6818) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2013-03-29 |
| **Updated** | 2020-03-07 |

## Body

```
>>> print filldedent(eq)

sqrt(Abs(-5*x*(0.19*x*y + 0.05*y)/(x**2 + 25) + (1 - 25/(x**2 +
25))*(-x**2/10 - 0.01*x*y - 0.05*y))**2 + Abs(-5*x*(-x**2/10 -
0.01*x*y - 0.05*y)/(x**2 + 25) + (0.19*x*y + 0.05*y)*(-x**2/(x**2 +
25) + 1))**2) == 0

>>> print filldedent(nsimplify(eq))
sqrt(Abs(-5*x*(19*x*y/100 + y/20)/(x**2 + 25) + (1 - 25/(x**2 +
25))*(-x**2/10 - x*y/100 - y/20))**2 + Abs(-5*x*(-x**2/10 - x*y/100 -
y/20)/(x**2 + 25) + (19*x*y/100 + y/20)*(-x**2/(x**2 + 25) + 1))**2)
== 0

>>> sol=solve(nsimplify(eq), check=0)
>>> checksol(nsimplify(eq).subs(sol[2]),{})  # hangs, too
```

Original issue for #6818: http://code.google.com/p/sympy/issues/detail?id=3719
Original author: https://code.google.com/u/117933771799683895267/

