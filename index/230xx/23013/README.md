# 23013: Solve sin(x)**cos(x)=2 for real x

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23013](https://github.com/sympy/sympy/issues/23013) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2022-02-04 |
| **Updated** | 2022-02-04 |

## Body

Recently I saw this https://www.youtube.com/watch?v=Tf0jetLbFX4 and was wondering if SymPy could solve it. However, an unexpected result came up:
```python
>>> from sympy import Symbol, sin, cos, Eq, solve
>>> x = Symbol('x', real = True)
>>> solve(sin(x)**cos(x)-2, x)
[]
```
This seems to suggest to me that SymPy thinks that there is no solution, but there certainly is a solution (although I am not sure there exists a symbolic solution). I would expect SymPy to either throw an error or give some symbolic solution, but not an empty list.

Wolframalpha gives a real numerical solution: https://www.wolframalpha.com/input?i=sin%28x%29%5Ecos%28x%29%3D2+real
