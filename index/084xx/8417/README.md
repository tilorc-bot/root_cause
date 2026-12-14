# 8417: Product(k, (k, 1, n)).evalf() fails with a TypeError

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8417](https://github.com/sympy/sympy/issues/8417) |
| **State** | open |
| **Labels** | `core.evalf` |
| **Opened** | 2014-11-09 |
| **Updated** | 2019-08-05 |

## Body

The following

``` python
In [3]: n = Symbol('n', integer=True, positive=True)

In [4]: k = Symbol('k', integer=True, nonnegative=True)

In [5]: Product(k, (k, 1, n)).evalf()
```

raises

``` pytb
Traceback (most recent call last):
  File "<ipython-input-5-b0753b881327>", line 1, in <module>
    Product(k, (k, 1, n)).evalf()
  File "sympy/core/evalf.py", line 1322, in evalf
    result = evalf(self, prec + 4, options)
  File "sympy/core/evalf.py", line 1216, in evalf
    r = rf(x, prec, options)
  File "sympy/core/evalf.py", line 1098, in evalf_prod
    re, im, re_acc, im_acc = evalf(expr.rewrite(C.Sum), prec=prec, options=options)
  File "sympy/core/evalf.py", line 1216, in evalf
    r = rf(x, prec, options)
  File "sympy/core/evalf.py", line 1185, in <lambda>
    evaluate=False), prec, options),
  File "sympy/core/evalf.py", line 662, in evalf_pow
    yre, yim, _, _ = evalf(exp, prec, options)
  File "sympy/core/evalf.py", line 1216, in evalf
    r = rf(x, prec, options)
  File "sympy/core/evalf.py", line 1128, in evalf_sum
    eval_integral=False)
  File "sympy/concrete/summations.py", line 325, in euler_maclaurin
    if (eps and term and abs(term.evalf(3)) < eps) or (k > n):
  File "sympy/core/relational.py", line 103, in __nonzero__
    raise TypeError("cannot determine truth value of\n%s" % self)
TypeError: cannot determine truth value of
Abs(0.000617 - 0.0833/n) < 6.7762635780344e-21
```

while

``` python
Product(k, (k, 1, n)).doit()
```

is smart enought to output `factorial(n)`.

