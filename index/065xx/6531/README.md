# 6531: powsimp with Assumptions does not work.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6531](https://github.com/sympy/sympy/issues/6531) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `simplify` |
| **Opened** | 2012-10-11 |
| **Updated** | 2019-04-19 |

## Body

```
(tested in sympy0.7.2-RC1)

>>> powsimp((sqrt(Symbol('x', real=True))*sqrt(Symbol('y', real=True))), force=True)
sqrt(x*y)
// This is ok

>>> powsimp((sqrt(Symbol('x', real=True, positive=True))*sqrt(Symbol('y', real=True, positive=True))))
sqrt(x)*sqrt(y)
// This should also return 'sqrt(x*y)' since x and y are both positive

>>> powsimp((sqrt(Symbol('x', real=True, positive=True))*sqrt(Symbol('y', real=True, positive=True))), force=True)
sqrt(x)*sqrt(y)
// This should defenitly return sqrt(x*y), because force is True and x and y are positive
```

Original issue for #6531: http://code.google.com/p/sympy/issues/detail?id=3432
Original author: https://code.google.com/u/103368556974859032297/

