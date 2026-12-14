# 10497: next(iter(S.Integers*S.Integers)) hangs (expected (0, 0), ...)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10497](https://github.com/sympy/sympy/issues/10497) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2016-01-30 |
| **Updated** | 2019-03-20 |

## Body

While having finite and infinite set does not cause problems, having only two does

``` python
>>> next(iter(Range(3,5)*Range(1,3)))
(3, 1)
>>> next(iter(Range(3,5)*S.Integers))
(3, 0)
>>> next(iter(Range(3,5)*S.Integers*S.Integers))
(3, 0, 0)
>>> next(iter(S.Integers*S.Integers))
...hangs
```

