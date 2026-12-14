# 23110: missing/extra solutions in systems with common factors passed to solve

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23110](https://github.com/sympy/sympy/issues/23110) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2022-02-19 |
| **Updated** | 2022-03-01 |

## Body

the second solution in the following should not be present since it is implied by the first solution:
```python
>>> solve([x*y,x*z,x*v],manual=1)
[{x: 0}, {v: 0, x: 0}, {v: 0, y: 0, z: 0}]
```
the solution `{x: 0}` should be included in the following:
```python
>>> solve([x*y,x*z,x*v])
[{v: 0, y: 0, z: 0}]
```

cf #20210
