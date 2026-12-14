# 13534: solve dict=True ignored

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13534](https://github.com/sympy/sympy/issues/13534) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2017-10-25 |
| **Updated** | 2019-11-19 |

## Body

```
In [22]: solve(Eq(2*x,1), dict=true)
Out[22]: [{x: 1/2}]

In [23]: solve([Eq(x**2-1,0),Gt(x,0)],(x,),dict=True)
Out[23]: x = 1
```
