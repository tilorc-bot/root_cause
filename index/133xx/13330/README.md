# 13330: Matrix .subs does not properly handle generators

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13330](https://github.com/sympy/sympy/issues/13330) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2017-09-20 |
| **Updated** | 2019-02-28 |

## Body

It seems that only the first element of the matrix is substituted when using a generator as an argument:

    >>> from sympy import *
    >>> from sympy.abc import x,y,z,t
    >>> matrix = Matrix([[x], [y], [z]])
    >>> expression = x + y + z
    >>> expression.subs(zip((x,y,z), (t,t,t)))
    3*t
    >>> matrix.subs(zip((x,y,z), (t,t,t)))
    Matrix([
    [t],
    [y],
    [z]])
    >>> matrix.subs(list(zip((x,y,z), (t,t,t))))
    Matrix([
    [t],
    [t],
    [t]])

