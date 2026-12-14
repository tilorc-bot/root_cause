# 22839: Simple system of polynomial equations hangs 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22839](https://github.com/sympy/sympy/issues/22839) |
| **State** | open |
| **Labels** | `Performance`, `solvers.nonlinsolve` |
| **Opened** | 2022-01-11 |
| **Updated** | 2022-01-11 |

## Body

```
nonlinsolve([x*y**5-67, x*y**164-70],x,y)
```
