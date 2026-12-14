# 19271: should match ignore bound symbols?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19271](https://github.com/sympy/sympy/issues/19271) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2020-05-07 |
| **Updated** | 2020-05-09 |

## Body

Is there any reason that `match` should regard the identity of bound symbols? 
```python
>>> from sympy.abc import a, x, chi
>>> Sum(x, (x, 1, a)).match(Sum(chi, (chi, 1, Wild('a'))))
```
That failed because `x != chi` but it doesn't matter because these are bound symbols, not free. So currently the match will only succeed if the bound symbols are also the same:
```python
>>> Sum(x, (x, 1, a)).match(Sum(x, (x, 1, Wild('a'))))
{a_: a}
```
If match would always start by making bound symbols canonical, the match would succeed even if different names were used for the bound symbols:
```python
Sum(x, (x, 1, a)).as_dummy().match(Sum(chi, (chi, 1, Wild('a'))).as_dummy())
{a_: a}
```
