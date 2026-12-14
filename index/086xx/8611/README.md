# 8611: str(x**4 - x**3 + 5*x**2) with commutative=False|True and evaluate=False

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8611](https://github.com/sympy/sympy/issues/8611) |
| **State** | open |
| **Labels** | `Needs Decision`, `printing` |
| **Opened** | 2014-12-13 |
| **Updated** | 2014-12-18 |

## Body

Version: 0.7.6-git

``` python
In [19]: x = Symbol('x', commutative=True)
In [22]: print x**4 - x**3 + 5*x**2
x**4 - x**3 + 5*x**2
In [21]: with evaluate(False):
    print x**4 - x**3 + 5*x**2
   ....:
5*x**2 + x**4 - x**3
```

and

``` python
In [19]: x = Symbol('x', commutative=False)
In [22]: print x**4 - x**3 + 5*x**2
5*x**2 + x**4 - x**3
In [21]: with evaluate(False):
    print x**4 - x**3 + 5*x**2
   ....:
5*x**2 + x**4 - x**3
```

