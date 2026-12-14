# 24418: identify composite generators when solving

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24418](https://github.com/sympy/sympy/issues/24418) |
| **State** | open |
| **Labels** | `solvers`, `solvers.solve` |
| **Opened** | 2022-12-23 |
| **Updated** | 2022-12-23 |

## Body

from this [SO](https://stackoverflow.com/questions/74895963/solving-equations-with-sympy/74896087#74896087) the following error is received
```python
NotImplementedError: multiple generators [s, log(s**2 + x**2)]
No algorithms are implemented to solve equation -5*s**2 - 5*x**2 + 5*log(s**2 + x**2) + 7
```
But if you replace `s**2` with `y - x**2` (recognizing the combined generator of `s**2 + x**2`) and solve for `y` an answer can be found. I think this can/should happen automatically.
