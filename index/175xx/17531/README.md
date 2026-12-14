# 17531: is_rational doesn't work for sqrt(5 - 2*sqrt(5))

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17531](https://github.com/sympy/sympy/issues/17531) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2019-08-27 |
| **Updated** | 2025-02-28 |

## Body

```py
>>> a = sqrt(5 - 2*sqrt(5))
>>> print(a.is_rational)
None
>>> print(ask(Q.rational(a)))
None
```

The computation may be too much for the old assumptions, but it should work for `ask`. One way it could work would be to notice that the number is algebraic and check its `minpoly`. An algebraic number (pure number with no variables) is rational iff its minpoly is linear.
