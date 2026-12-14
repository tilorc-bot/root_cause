# 26082: solve() trig function with one solution missing

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26082](https://github.com/sympy/sympy/issues/26082) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2024-01-16 |
| **Updated** | 2024-01-16 |

## Body

on master: 
```python
In [3]: solve(sin(x)+cos(x), x)
Out[3]: [-pi/4]
```

where the output should be `[-pi/4, 3*pi/4]` since the periodicity of given expression is `2*pi`
