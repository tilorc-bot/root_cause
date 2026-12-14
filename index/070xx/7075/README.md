# 7075: Solve solves implicitly for Derivatives and Integrals even when implicit is flagged as False.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7075](https://github.com/sympy/sympy/issues/7075) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2013-08-14 |
| **Updated** | 2020-03-07 |

## Body

```
Take this example.
eq = y - Integral(f(y), y)
solve(eq, y)
[Integral(f(y), y)]

Also,
eq = y - Derivative(f(x), x)
solve(eq, y)
[Integral(f(x), x)]

Should it not simply return a NotImplementedError saying that solve cannot solve the equation explicitly?
```

Original issue for #7075: http://code.google.com/p/sympy/issues/detail?id=3976
Original author: https://code.google.com/u/105190071149446960830/

