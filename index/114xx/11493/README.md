# 11493: solve hangs/fails when constants are replaced with floats

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11493](https://github.com/sympy/sympy/issues/11493) |
| **State** | open |
| **Labels** | `floats`, `solvers`, `solvers.solve`, `solvers.solveset` |
| **Opened** | 2016-08-08 |
| **Updated** | 2020-03-09 |

## Body

This is from https://stackoverflow.com/questions/38817305/sympy-works-with-int-params-but-spins-with-floats

This works:

``` py
x = symbols('x')
a = 500
b = 10
c = 333

y = a + b * (x - c) - (a * (x / c) + x * b * log(x / c))

solution = solve(y, x)
```

This hangs:

``` py
a = 500.0
b = 10.0
c = 333.0
y = a + b * (x - c) - (a * (x / c) + x * b * log(x / c))

solution = solve(y, x)
```

And this fails with `NotImplementedError: multiple generators [x, log(x)] No algorithms are implemented to solve equation -10.0*x*log(0.003003003003003*x) + 8.4984984984985*x - 2830.0`

``` py
a = 500.0
b = 10.0
c = 333.0
y = a + b * (x - c) - (a * (x / c) + x * b * log(x / c))

solution = solve(y, x, rational=False)
```

`solveset` doesn't seem to be able to handle it either:

```
In [27]: solveset(y, x)
Out[27]: {x | x ∊ ℂ ∧ -10.0⋅x⋅log(0.003003003003003⋅x) + 8.4984984984985⋅x - 2830.0 = 0}
```

