# 6731: New assumptions should be fast

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6731](https://github.com/sympy/sympy/issues/6731) |
| **State** | open |
| **Labels** | `Bug`, `assumptions`, `imported` |
| **Opened** | 2013-02-13 |
| **Updated** | 2021-11-19 |

## Body

```
Old assumptions

In [1]: x = Symbol('x', positive=True)

In [2]: y = Symbol('y', positive=True)

In [3]: (x+y).is_positive
Out[3]: True

In [4]: timeit (x+y).is_positive
100000 loops, best of 3: 3.69 us per loop

New assumptionsIn [1]: x = Symbol('x')

In [2]: y = Symbol('y')

In [3]: ctxt = Q.positive(x) & Q.positive(y)

In [4]: ask(Q.positive(x+y), ctxt)
Out[4]: True

In [5]: timeit ask(Q.positive(x+y), ctxt)
1000 loops, best of 3: 219 us per loop

New assumptions is 60 times slower.  Is this important?  If so how should it be fixed?
```

Original issue for #6731: http://code.google.com/p/sympy/issues/detail?id=3632
Original author: https://code.google.com/u/109882876523836932473/

