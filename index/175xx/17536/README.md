# 17536: Calling ordered with potentially incomparable keys in _solve

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17536](https://github.com/sympy/sympy/issues/17536) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2019-08-28 |
| **Updated** | 2019-08-28 |

## Body

https://github.com/sympy/sympy/blob/5c643041e29fab8f5ad47e9a0ce57cd621a12dce/sympy/solvers/solvers.py#L1687

`i.subs(t, s)` could return `nan`- for example:

```
>>> solve(csc(2 * pi / x), x)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/home/eward/se/sympy/solvers/solvers.py", line 1171, in solve
    solution = _solve(f[0], *symbols, **flags)
  File "/home/eward/se/sympy/solvers/solvers.py", line 1687, in _solve
    soln = list(ordered({i.subs(t, s) for i in iv for s in soln}))
  File "/home/eward/se/sympy/core/compatibility.py", line 715, in ordered
    for v in d[k]:
  File "/home/eward/se/sympy/core/compatibility.py", line 715, in ordered
    for v in d[k]:
  File "/home/eward/se/sympy/core/compatibility.py", line 702, in ordered
    for k in sorted(d.keys()):
  File "/home/eward/se/sympy/core/expr.py", line 412, in __lt__
    raise TypeError("Invalid NaN comparison")
TypeError: Invalid NaN comparison
```
