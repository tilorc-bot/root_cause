# 9472: A simple equation that requires an enormous amount of computation to be solved

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9472](https://github.com/sympy/sympy/issues/9472) |
| **State** | open |
| **Labels** | `Performance`, `floats`, `solvers.solve` |
| **Opened** | 2015-06-04 |
| **Updated** | 2019-03-21 |

## Body

In the following excerpt:

```
x, y = symbols('x y', real=True, positive=True)
solve(x**0.43-y, x)
```

The call to `solve` takes ages to return the solution.

