# 8651: x/x is simplified to 1, even if x is not known to be nonzero

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8651](https://github.com/sympy/sympy/issues/8651) |
| **State** | open |
| **Labels** | `Needs Decision`, `core` |
| **Opened** | 2014-12-19 |
| **Updated** | 2026-10-27 |

## Body

See this:

``` python
>>> x = Symbol('x', real=True)
>>> x/x
1
```

I think this behaviour is generally wrong, as we do not know that `x != 0`. This should, in my opinion, stay unevaluated, unless `x.is_nonzero` is `True`. Otherwise, the following two lines, which should return the same value, return different values:

``` python
>>> (x/x).subs(x, 0)
1
>>> x.subs(x, 0)/x.subs(x, 0)
nan
```

