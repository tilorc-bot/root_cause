# 20973: cancel raises PolynomialError for exp(1+O(x))

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20973](https://github.com/sympy/sympy/issues/20973) |
| **State** | open |
| **Labels** | `polys`, `series` |
| **Opened** | 2021-02-18 |
| **Updated** | 2022-02-10 |

## Body

`cancel` raises `PolynomialError` for expressions like `exp(1+O(x))`.
This issue came across in [20936(comment)](https://github.com/sympy/sympy/pull/20936#discussion_r575637283).

Traceback looks like:
```
In [1]: cancel(exp(1+O(x)))
---------------------------------------------------------------------------
PolynomialError                           Traceback (most recent call last)
~\sympy\sympy\polys\polytools.py in cancel(f, *gens, **args)
   6685             raise PolynomialError()
-> 6686         R, (F, G) = sring((p, q), *gens, **args)
   6687         if not R.ngens:

~\sympy\sympy\polys\rings.py in sring(exprs, *symbols, **options)
    163     # TODO: rewrite this so that it doesn't use expand() (see poly()).
--> 164     reps, opt = _parallel_dict_from_expr(exprs, opt)
    165

~\sympy\sympy\polys\polyutils.py in _parallel_dict_from_expr(exprs, opt)
    327     if any(expr.is_commutative is False for expr in exprs):
--> 328         raise PolynomialError('non-commutative expressions are not supported')
    329

PolynomialError: non-commutative expressions are not supported

During handling of the above exception, another exception occurred:

PolynomialError                           Traceback (most recent call last)
<ipython-input-1-b44f9c4ed12f> in <module>
----> 1 cancel(exp(1+O(x)))

~\sympy\sympy\polys\polytools.py in cancel(f, *gens, **args)
   6692     except PolynomialError as msg:
   6693         if f.is_commutative and not f.has(Piecewise):
-> 6694             raise PolynomialError(msg)
   6695         # Handling of noncommutative and/or piecewise expressions
   6696         if f.is_Add or f.is_Mul:

PolynomialError: non-commutative expressions are not supported

```
The main issue is: 
```
In [1]: s = exp(1+O(x))

In [2]: s.is_commutative
Out[2]: True

In [3]: s = exp(1)*exp(O(x))

In [4]: s.is_commutative
Out[4]: False
```
