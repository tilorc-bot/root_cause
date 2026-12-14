# 26461: How to solve `-1/x + 1/(log(x)^2)` equation via sympy ? wolfram able to solve the once

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26461](https://github.com/sympy/sympy/issues/26461) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2024-04-05 |
| **Updated** | 2024-04-05 |

## Body

```python
from sympy import solve, log, Eq
from sympy.abc import x

solve(Eq(1/x - 1/log(x)**2, 0))
```

Traceback:
```python
  File "sympy/solvers/solvers.py", line 1145, in solve
    solution = _solve(f[0], *symbols, **flags)
  File "sympy/solvers/solvers.py", line 1693, in _solve
    raise NotImplementedError('\n'.join([msg, not_impl_msg % f]))
NotImplementedError: multiple generators [x, log(x)]
No algorithms are implemented to solve equation -1/log(x)**2 + 1/x

```


Wolfram solution (real and complexes):

https://www.wolframalpha.com/input?i=-1%2Fx+%2B+1%2F%28log%28x%29%5E2%29+%3D+0

I need real solution, for example:

```
x = e^(-2 W(1/2))

x == E^(-2 ProductLog[1/2])
```
