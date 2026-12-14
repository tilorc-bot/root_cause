# 11429: sympy.stats assumes independence

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11429](https://github.com/sympy/sympy/issues/11429) |
| **State** | open |
| **Labels** | `stats` |
| **Opened** | 2016-07-24 |
| **Updated** | 2019-03-13 |

## Body

For example:

``` python
>>> from sympy.stats import Normal, P
>>> X = Normal("X", 0, 1)
>>> Y = Normal("Y", 0, 1)
>>> P(X > Y)
1/2
```

The true probability may not be 1/2 if _X_ and _Y_ are dependent. For example, if _X_ = _Y_, then _P_(_X_ > _Y_) = 0.

No mention of an implicit assumption of independence seems to be in the documentation for the `stats` module.

