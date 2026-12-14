# 15795: Legendre functions for non-integer arguments

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15795](https://github.com/sympy/sympy/issues/15795) |
| **State** | open |
| **Labels** | `Easy to Fix`, `functions` |
| **Opened** | 2019-01-17 |
| **Updated** | 2026-09-18 |

## Body

In module `mpmath`, Legendre functions of first and second kind are provided with `legenp` and `legenq`, they are callable with non-integer argument:
```
>>> legenp(2.2,1.1,0.1)
0.316775546015185
```
In Sympy, only the first kind seems to be available with `legendre` and `assoc_legendre`. Moreover, they seem to be callable with integer only argument:
```
>>> assoc_legendre(2.2,1.1,0.1)
assoc_legendre(2.2, 1.1, 0.1)
```
Would it be possible to add support for first and second kind Legendre functions and associated Legendre functions with non-integer arguments ?
