# 11119: ``Pow`` and ``Mod`` are non-commutative, but the ``is_commutative`` property is always True.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11119](https://github.com/sympy/sympy/issues/11119) |
| **State** | open |
| **Labels** | `NonCommutative`, `assumptions` |
| **Opened** | 2016-05-17 |
| **Updated** | 2025-03-03 |

## Body

When I test for commutativity of `Pow` and `Mod`, I always get `True`:

``` python
>>> Pow(x,y).is_commutative
True
>>> Mod(x,y).is_commutative
True
```

Should it be `False` in both cases, or is the `is_commutative` attribute not meant to be applicable to `Pow` (inheriting `Expr`) and `Mod` (inheriting `Function`)?

