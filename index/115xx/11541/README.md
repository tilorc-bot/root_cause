# 11541: expr_to_holonomic(sqrt(a*x), x=x).to_expr() gives incorrect result

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11541](https://github.com/sympy/sympy/issues/11541) |
| **State** | open |
| **Labels** | `holonomic` |
| **Opened** | 2016-08-23 |
| **Updated** | 2016-08-23 |

## Body

```
In [6]: expr_to_holonomic(sqrt(a*x), x=x).to_expr()
Out[6]: √a⋅√x
```

Which gives a different expression than the original. That `sqrt(x*y) != sqrt(x)*sqrt(y)` can be seen from this example:

```
>>> from cmath import sqrt
>>> x = -1
>>> y = -1
>>> sqrt(x*y)
(1+0j)
>>> sqrt(x)*sqrt(y)
(-1+0j)
```

I am suspecting that already this is wrong:

```
In [9]: expr_to_holonomic(sqrt(a*x), x=x)
Out[9]: HolonomicFunction((-1/2) + (x)*Dx, x, 0, {1/2: [sqrt(a)]})
```

