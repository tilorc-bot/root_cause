# 17042: New integer math functions comb and isqrt in Python 3.8

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17042](https://github.com/sympy/sympy/issues/17042) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2019-06-17 |
| **Updated** | 2020-07-02 |

## Body

In Python 3.8, the math module now has `comb` (the same as SymPy's `binomial` for nonnegative integer arguments) and `isqrt`. Since these are implemented in C, we should use them internally when Python is 3.8, as they should be faster than our pure Python implementations. 
