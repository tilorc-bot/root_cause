# 8593: Subtyping Expr may lead to wrong behavior of polytools

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8593](https://github.com/sympy/sympy/issues/8593) |
| **State** | open |
| **Labels** | `NonCommutative` |
| **Opened** | 2014-12-09 |
| **Updated** | 2019-03-23 |

## Body

```
In [17]: class A(Expr):
   ....:     def __new__(cls, arg):
   ....:         return Expr.__new__(cls, arg)
   ....:     

In [18]: a = A(S.One)

In [19]: a.is_commutative

In [20]: b = A(S.Half)

In [21]: simplify(a*b)
Out[21]: 1
```

In this example, class `A` does not define `is_commutative`, which is `None`.

In polytools
https://github.com/sympy/sympy/blob/b165d3c680eb29167bcd6c5406f3904a3346eb37/sympy/polys/polytools.py#L6283

Expression `lambda x: x.is_commutative and not x.has(Piecewise)` returns `None` instead of True/False, the following line filters True and False results. This means that the `a, b` variables in this example are lost, yielding a wrong result by `simplify`.

Possible fixes:
- create a default `is_commutative = False` in `Expr`
- change something in the metaclass?

