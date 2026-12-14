# 22063: Better assumptions on stats variables

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22063](https://github.com/sympy/sympy/issues/22063) |
| **State** | open |
| **Labels** | `assumptions`, `stats` |
| **Opened** | 2021-09-09 |
| **Updated** | 2021-09-09 |

## Body

```

In [1]: from sympy import *

In [3]: from sympy.stats import *

In [4]: x = Symbol('x')

In [5]: x = Uniform(x, 0, 1)

In [6]: x.is_real
Out[6]: True

In [7]: x.is_nonnegative

In [8]: y = Symbol('y', nonnegative=True)

In [9]: y = Uniform(y, 0, 1)

In [11]: y.is_nonnegative

In [12]: z = Symbol('z', positive=True)

In [13]: z = Uniform(z, 0, 1)

In [14]: z.is_positive
Out[14]: True
```
The `True` answers comes from these lines https://github.com/sympy/sympy/blob/9cb75ab9f41024df8ad46a81a3d7d135a84c064b/sympy/stats/rv.py#L294-L301

However, it would make sense that there is a mechanism to derive these from the distributions as a) it is a bit of a hassle to do and not so obvious that one should put these assumptions on the `Symbol` (not the random variable) b) will help in computations of e.g. density if as many of the possible assumptions are known.

One can of course add `_eval_is_negative` methods here, that just looks at the symbol, but it would make much more sense to me if they are automatically determined by the distribution and the parameters of the distribution.
