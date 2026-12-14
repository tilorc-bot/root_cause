# 17478: solve with variable real=True returns results of lists of single element tuples in certain cases

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17478](https://github.com/sympy/sympy/issues/17478) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2019-08-21 |
| **Updated** | 2019-08-21 |

## Body

```
>>> y = Symbol('y', real=True)
>>> solve(y*(I*y - 5), y)
[(0,)]
>>> solve(-y/tan(acot(y) - I), y)
[(0,)]
>>> solve(-I*cos(y) + pi, y)
[(pi/2,), (3*pi/2,)]
```

The final example is also not a correct solution.
