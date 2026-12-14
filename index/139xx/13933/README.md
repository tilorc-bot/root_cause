# 13933: how to use "rs_series" to get the correct result for multivariate expressions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13933](https://github.com/sympy/sympy/issues/13933) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2018-01-15 |
| **Updated** | 2019-02-27 |

## Body

I wrote the following code:
```
>>>from sympy import *
>>>from sympy.polys.ring_series import rs_series
>>>lambda_, t, x =symbols(lambda_, t,x)
>>>rs_series(-lambda_**2*x**3*exp(t) - lambda_**2*x**3*exp(-t), lambda_, 4)
```
but I can the following result:
```
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "C:\opt\Python27\lib\site-packages\sympy\polys\ring_series.py", line 1984, in rs_series
    series = _rs_series(expr, series, a, prec)
  File "C:\opt\Python27\lib\site-packages\sympy\polys\ring_series.py", line 1926, in _rs_series
    _series = _rs_series(args[i], R(args[i]), a, prec)
  File "C:\opt\Python27\lib\site-packages\sympy\polys\rings.py", line 339, in ring_new
    return self.from_expr(element)
  File "C:\opt\Python27\lib\site-packages\sympy\polys\rings.py", line 387, in from_expr
    raise ValueError("expected an expression convertible to a polynomial in %s, got %s" % (self, expr))
ValueError: expected an expression convertible to a polynomial in Polynomial ring in x, exp(t), lambda_ over QQ with lex order, got -lambda_**2*x**3*exp(-t)
```

How can I get the correct result ?
