# 2526: Bug in solve?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#2526](https://github.com/sympy/sympy/issues/2526) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2013-10-10 |
| **Updated** | 2020-03-07 |

## Body

I need to solve several systems of 9 equations in 9 unknowns. Using the same code that worked when instead of 9 it was 4, `solve` enters an infinite loop. Maxima solves it right away.

Here is one of these systems of equations:

```
a_0, a_15, a_24, a_3, a_35, a_48, a_63, a_8, a_80 = symbols('a_0, a_15, a_24, a_3, a_35, a_48, a_63, a_8, a_80')

coefList = [a_0, a_15, a_24, a_3, a_35, a_48, a_63, a_8, a_80]

eqs = [-sqrt(2)*a_0/3 - sqrt(6)*a_15/6 - sqrt(10)*a_24/10 - a_3 - sqrt(15)*a_35/15 - sqrt(21)*a_48/21 - sqrt(7)*a_63/14 - sqrt(3)*a_8/3 - a_80/6 + 1, -sqrt(2)*a_0/3 - sqrt(6)*a_15/6 - sqrt(10)*a_24/10 + a_3 - sqrt(15)*a_35/15 - sqrt(21)*a_48/21 - sqrt(7)*a_63/14 - sqrt(3)*a_8/3 - a_80/6 + 1, -sqrt(2)*a_0/3 - sqrt(6)*a_15/6 - sqrt(10)*a_24/10 - sqrt(15)*a_35/15 - sqrt(21)*a_48/21 - sqrt(7)*a_63/14 + 2*sqrt(3)*a_8/3 - a_80/6 + 1, -sqrt(2)*a_0/3 + sqrt(6)*a_15/2 - sqrt(10)*a_24/10 - sqrt(15)*a_35/15 - sqrt(21)*a_48/21 - sqrt(7)*a_63/14 - a_80/6 + 1, -sqrt(2)*a_0/3 + 2*sqrt(10)*a_24/5 - sqrt(15)*a_35/15 - sqrt(21)*a_48/21 - sqrt(7)*a_63/14 - a_80/6 + 1, -sqrt(2)*a_0/3 + sqrt(15)*a_35/3 - sqrt(21)*a_48/21 - sqrt(7)*a_63/14 - a_80/6 + 1, -sqrt(2)*a_0/3 + 2*sqrt(21)*a_48/7 - sqrt(7)*a_63/14 - a_80/6 + 1, -sqrt(2)*a_0/3 + sqrt(7)*a_63/2 - a_80/6 + 1, -sqrt(2)*a_0/3 + 4*a_80/3 + 1]

solve(eqs, coefList)
```

I tried with sympy 0.7.3 from the Arch Linux package manager and with the git version.

