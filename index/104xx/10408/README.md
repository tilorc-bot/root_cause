# 10408: Can't solve simple equation with Unequality

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10408](https://github.com/sympy/sympy/issues/10408) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2016-01-17 |
| **Updated** | 2019-03-20 |

## Body

I trying to validate some simple math expressions, such as `[a=1, b=2, a!=b]`, with `solve` function.
But instead of True, False, or empty list I got `NotImplementedError: only univariate inequalities are supported`

```
>>> from sympy.core.relational import Eq, Ne
>>> from sympy.core.symbol import Symbol
>>> from sympy.solvers.solvers import solve
>>> a = Symbol('a', integer=True)
>>> b = Symbol('b', integer=True)
>>> solve([Eq(a, 1), Eq(b, 2), Eq(a, b)])
[]
>>> solve([Eq(a, 1), Eq(b, 1), Eq(a, b)])
[{a: 1, b: 1}]
>>> solve([Eq(a, 1), Eq(b, 2), Ne(a, b)])
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/usr/lib64/python2.7/site-packages/sympy/solvers/solvers.py", line 691, in solve
    return reduce_inequalities(f, symbols=symbols)
  File "/usr/lib64/python2.7/site-packages/sympy/solvers/inequalities.py", line 491, in reduce_inequalities
    "only univariate inequalities are supported")
NotImplementedError: only univariate inequalities are supported
```

Is there some other way to validate such simple expressions?

