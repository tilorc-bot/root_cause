# 22723: nonlinsolve has trouble getting full solution

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22723](https://github.com/sympy/sympy/issues/22723) |
| **State** | open |
| **Labels** | `solvers.nonlinsolve` |
| **Opened** | 2021-12-20 |
| **Updated** | 2022-02-04 |

## Body

cf #22717 
From this [SO post](https://stackoverflow.com/questions/70413564/sympy-seems-to-fail-solving-a-system-of-non-linear-equations-while-being-able-to/70416346#70416346):
```python
>>> eqs = Tuple(-y**2 + log(y**2/x) + 2, -2*x*y + 2*x/y)
>>> nonlinsolve((-y**2 + log(y**2/x) + 2, -2*x*y + 2*x/y), (x, y))
FiniteSet((Complement({y**2*exp(2 - y**2)}, {0}), y))
```
If `x` and `y` are real, then `y**2*exp(2 - y**2)` is obtained for `x`. This solution sets the first equation to 0 but not the second except for values of `y` equal to +/-1. The manual option for solve resolves the solutions:
```python
>>> solve((-y**2 + log(y**2/x) + 2, -2*x*y + 2*x/y), manual=True)
[{y: -1, x: E}, {y: 1, x: E}]
```
