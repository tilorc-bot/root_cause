# 23967: User Warning: expression is problematic

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23967](https://github.com/sympy/sympy/issues/23967) |
| **State** | open |
| **Labels** | `plotting`, `utilities.lambdify` |
| **Opened** | 2022-08-25 |
| **Updated** | 2022-09-01 |

## Body

I tried evaluating an expression that sympy registered as problematic and asked to do a bug report. It looks like the fallback method produced realistic results but for completeness, here the expression and the evaluation:
```
length = 20
s, n1 = smp.symbols('s, n1', nonnegative=True)
curvature_of_s_expr = (sqrt(4*s**2 + 1)/2 + 3/2)/(sqrt(4*s**2 + 1)/2 + 1/2)**1.5
integral = smp.integrate(curvature_of_s_expr,(s,0,n1))
smp.plot(integral,(n1,0,length), axis_center=(0,0))
```

