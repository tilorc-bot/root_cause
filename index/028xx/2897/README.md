# 2897: Solve has problems with some assumptions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#2897](https://github.com/sympy/sympy/issues/2897) |
| **State** | open |
| **Labels** | `assumptions`, `solvers.solve` |
| **Opened** | 2014-02-09 |
| **Updated** | 2020-03-07 |

## Body

The fragment:

``` python
 x = Symbol('x', positive=True, integer=True); 
 solve((x+1)*(x+2)*(x+3)/6-34, x)
```

returns non-integer solutions.  This appears to be a regression from a previous version of SymPy.

