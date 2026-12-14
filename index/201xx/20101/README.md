# 20101: can't get abs of sin

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20101](https://github.com/sympy/sympy/issues/20101) |
| **State** | open |
| **Labels** | `calculus`, `solvers.solveset` |
| **Opened** | 2020-09-17 |
| **Updated** | 2020-09-19 |

## Body

Version: sympy 1.6.2

```python
from sympy import *

f = 1 + 2 * sin(x)

print(
    maximum(abs(diff(f, x, 2)), x),
)
```

```
Exception has occurred: NotImplementedError
as_set is not implemented for relationals with periodic solutions
```
