# 9843: rs_series fails if input involves division

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9843](https://github.com/sympy/sympy/issues/9843) |
| **State** | open |
| **Labels** | `ringseries` |
| **Opened** | 2015-08-21 |
| **Updated** | 2017-12-04 |

## Body

```
In [31]: rs_series(sin(a)/a**2,a,5)
---------------------------------------------------------------------------
ValueError                                Traceback (most recent call last)
<ipython-input-31-e542bef2079e> in <module>()
----> 1 rs_series(sin(a)/a**2,a,5)

/home/aries/foss/sympy/sympy/polys/ring_series.pyc in rs_series(expr, a, prec)
   1907 
   1908         for i in range(n):
-> 1909             _series = _rs_series(args[i], R(args[i]), a, prec - sum_pows +
   1910                 min_pows[i])
   1911             R = R.compose(_series.ring)

/home/aries/foss/sympy/sympy/polys/ring_series.pyc in _rs_series(expr, series_rs, a, prec)
   1834     if dp:
   1835         q = q*x**dp
-> 1836     return q
   1837 
   1838 

/home/aries/foss/sympy/sympy/polys/rings.pyc in ring_new(self, element)
    321                 return self.from_list(element)
    322         elif isinstance(element, Expr):
--> 323             return self.from_expr(element)
    324         else:
    325             return self.ground_new(element)

/home/aries/foss/sympy/sympy/polys/rings.pyc in from_expr(self, expr)
    369             poly = self._rebuild_expr(expr, mapping)
    370         except CoercionFailed:
--> 371             raise ValueError("expected an expression convertible to a polynomial in %s, got %s" % (self, expr))
    372         else:
    373             return self.ring_new(poly)

ValueError: expected an expression convertible to a polynomial in Polynomial ring in 1/a, sin(a), a over QQ with lex order, got a**(-2)
```

