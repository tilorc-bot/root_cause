# 16830: Should is_square be in the main namespace?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16830](https://github.com/sympy/sympy/issues/16830) |
| **State** | open |
| **Labels** | `Needs Decision`, `ntheory` |
| **Opened** | 2019-05-13 |
| **Updated** | 2019-05-14 |

## Body

We have `is_square` in sympy.ntheory.primetest, but it isn't included in the main `__init__.py`. 

It seems to do a lot more than the naive test that most people would use, and also more than `perfect_power(x, [2])`, which it falls back on. 

Should we add it to the main namespace? 
