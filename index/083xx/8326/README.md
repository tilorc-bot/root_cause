# 8326: refine won't work on non simple expressions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8326](https://github.com/sympy/sympy/issues/8326) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2014-10-26 |
| **Updated** | 2019-03-24 |

## Body

Perhaps related to #5918

```
In [1]: from sympy import symbols

In [2]: x, y = symbols('x y')

In [3]: a, b = symbols('a b', positive=True)

In [4]: from sympy import Q

In [5]: abs(a + b)
Out[5]: a + b

In [6]: abs(x + y).refine(Q.positive(x) & Q.positive(y))
Out[6]: Abs(x + y)

In [7]: from sympy import sqrt

In [8]: sqrt(a ** 2 * b ** 2)
Out[8]: a*b

In [9]: sqrt(x ** 2 * y ** 2).refine(Q.positive(x) & Q.positive(y))
Out[9]: sqrt(x**2*y**2)
```

