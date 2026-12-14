# 11048: evaluate(False) and Matrix wrong result

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11048](https://github.com/sympy/sympy/issues/11048) |
| **State** | open |
| **Labels** | `core`, `matrices` |
| **Opened** | 2016-04-24 |
| **Updated** | 2019-03-17 |

## Body

Sympy with latest version

``` python
In [1]: from sympy import *
In [2]: from sympy.abc import *
In [3]: with evaluate(False):
   ...:     expr = Matrix([[0, 1, 2]]) - Rational(1, 2)*Matrix([[2, 3, 4]])
   ...:
In [4]: expr
Out[4]: Matrix([[-1, -1/2, 0]])
In [5]: print pretty(expr)
[-1  -1/2  0]
```

Must be pretty print result:

``` python
[0  1  2] - 1/2*[2  3  4]
```

