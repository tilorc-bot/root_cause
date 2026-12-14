# 23865: solve with real and imaginary parts gives wrong solution

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23865](https://github.com/sympy/sympy/issues/23865) |
| **State** | open |
| **Labels** | `solvers`, `solvers.solve` |
| **Opened** | 2022-08-01 |
| **Updated** | 2022-08-01 |

## Body

```python
>>> x = Symbol('x', real=True)
>>> y = Symbol('y', imaginary=True)
>>> solve(x+y,x)
{x: 0}
```
There should be no solution given since there is no value of `x` that will make this zero.
```python
>>> solve(x+I,x)
[]
```

