# 12345: nonlinsolve (solve_biquadratic) gives no solution with radical

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12345](https://github.com/sympy/sympy/issues/12345) |
| **State** | open |
| **Labels** | `Wrong Result`, `polys`, `solvers.solveset` |
| **Opened** | 2017-03-18 |
| **Updated** | 2021-08-21 |

## Body

solve_biquadratic is called in the process of using nonlinsolve but it does not give a solution (or error) when an equation contains a radical:

```
>>> nonlinsolve((x**2-y-sqrt(2), x**2+x*y-y**2), x,y)
EmptySet()
```

Replacing the radical with a rational approximation gives

```
>>> for i in nonlinsolve((x**2-y-1414/S(1000), x**2+x*y-y**2), x,y):
...     Point(i).n(2)
...
Point2D(-1.5, 0.95)
Point2D(2.2, 3.6)
Point2D(0.92, -0.57)
Point2D(-0.63, -1.0)
```

(and those roots were checked visually by graphing)
