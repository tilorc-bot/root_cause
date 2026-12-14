# 25001: add algorithm to solve equations involving `floor`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25001](https://github.com/sympy/sympy/issues/25001) |
| **State** | open |
| **Labels** | `solvers` |
| **Opened** | 2023-04-01 |
| **Updated** | 2023-04-02 |

## Body

from #24368,
```
>>> sympy.solve(floor(x/2 - S(1)/2) + 1, s2)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/./sympy/solvers/solvers.py", line 1144, in solve
    solution = _solve(f[0], *symbols, **flags)
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/./sympy/solvers/solvers.py", line 1690, in _solve
    raise NotImplementedError('\n'.join([msg, not_impl_msg % f]))
NotImplementedError:
No algorithms are implemented to solve equation floor(x/2 - 1/2) + 1
```
Solving `floor(expr) = n` means solving `n <= expr < n+1` -- the solver should be improved to do that.

