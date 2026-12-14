# 18367: Multiplication of non-commutative and commutative symbols

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18367](https://github.com/sympy/sympy/issues/18367) |
| **State** | open |
| **Labels** | `NonCommutative`, `core` |
| **Opened** | 2020-01-17 |
| **Updated** | 2021-10-12 |

## Body

I am working with both commutative and non-commutative Symbols. I am kind of surprised that the following problem has not been addressed before (at least I have not found it).
```
>>> import sympy as sp
>>> sp.__version__
'1.5.1'
>>> a = sp.Symbol("a")
>>> a.is_commutative
True
>>> b = sp.Symbol("b", commutative=False)
>>> b.is_commutative
False
>>> c = b*a
>>> c
a*b
>>> c.is_commutative
False
>>> d = b*c
>>> d
a*b**2
```
Unfortunately this problem results in very ugly work arounds (casting every symbol to a non-commutative symbol, multiply, and perhaps cast back, etc.) that I do not find satisfying.
