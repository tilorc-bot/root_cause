# 15296: Solving for symbols with large exponents is slow

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15296](https://github.com/sympy/sympy/issues/15296) |
| **State** | open |
| **Labels** | `floats`, `solvers`, `solvers.solve` |
| **Opened** | 2018-09-26 |
| **Updated** | 2020-03-08 |

## Body

The following MWE takes 100% of a CPU core and does not find the solution after a full minute:

```python
from sympy import Symbol
from sympy.solvers import solve

r = Symbol('r')
eq = (1+r)**30 - 1.5
solve(eq, r)
```
