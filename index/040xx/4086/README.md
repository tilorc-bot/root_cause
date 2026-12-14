# 4086: make Integral().subs() smarter

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4086](https://github.com/sympy/sympy/issues/4086) |
| **State** | open |
| **Labels** | `Enhancement`, `Matching`, `imported` |
| **Opened** | 2008-08-02 |
| **Updated** | 2021-11-19 |

## Body

bc.. I think Integral.subs should be smart enough that if you do subs(x, y) and
x is a
variable of integration, it just performs a plain substitution, but if you
subs(x,
1/y), it should call transform (because an expression like Integral(1/y,
(1/y, 1, 2))
just doesn't make any sense).

p. Original issue for "#4086":https://github.com/sympy/sympy/issues/4086: "http://code.google.com/p/sympy/issues/detail?id=987":http://code.google.com/p/sympy/issues/detail?id=987

p. Original author: "https://code.google.com/u/104039945248245758823/":https://code.google.com/u/104039945248245758823/

