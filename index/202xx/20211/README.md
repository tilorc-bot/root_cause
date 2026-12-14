# 20211: Weird behaviour with solve

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20211](https://github.com/sympy/sympy/issues/20211) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2020-10-06 |
| **Updated** | 2020-10-08 |

## Body

```python
>>> from sympy import *
>>> var('x')
x
>>> eq = Eq(x**5 + 2*x + 1, 0)

>>> solve(eq, x)  # this works
[CRootOf(x**5 + 2*x + 1, 0), CRootOf(x**5 + 2*x + 1, 1), CRootOf(x**5 + 2*x + 1, 2), CRootOf(x**5 + 2*x + 1, 3), CRootOf(x**5 + 2*x + 1, 4)]

>>> solve([eq], x)  # this doesn't for some reason?
[]
```

Shouldn't the result be the same, regardless of whether the Expression is sent in an iterable?

I was using `1.6.1`, but it's the same on the current master.
