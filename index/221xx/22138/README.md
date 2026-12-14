# 22138: interaction between diffgeom/non-commutative during `factor_nc` call

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22138](https://github.com/sympy/sympy/issues/22138) |
| **State** | open |
| **Labels** | `diffgeom` |
| **Opened** | 2021-09-23 |
| **Updated** | 2021-10-04 |

## Body

```python
from sympy.diffgeom.rn import R2
from sympy.abc import z
factor_nc(z + R2.x*z) #works
factor_nc(z + R2.x*R2.e_y) #gives Traceback (and R2.e_y is noncommutative; it will also fail if Dummy('y') is used)
```
gives
```
Traceback (most recent call last):
  File "/opt/virtualenvs/python3/lib/python3.8/site-packages/sympy/polys/polytools.py", line 6390, in factor
    return _generic_factor(f, gens, args, method='factor')
  File "/opt/virtualenvs/python3/lib/python3.8/site-packages/sympy/polys/polytools.py", line 6062, in _generic_factor
    return _symbolic_factor(sympify(expr), opt, method)
  File "/opt/virtualenvs/python3/lib/python3.8/site-packages/sympy/polys/polytools.py", line 6002, in _symbolic_factor
    coeff, factors = _symbolic_factor_list(together(expr, fraction=opt['fraction']), opt, method)
  File "/opt/virtualenvs/python3/lib/python3.8/site-packages/sympy/polys/polytools.py", line 5961, in _symbolic_factor_list
    poly, _ = _poly_from_expr(base, opt)
  File "/opt/virtualenvs/python3/lib/python3.8/site-packages/sympy/polys/polytools.py", line 4315, in _poly_from_expr
    rep, opt = _dict_from_expr(expr, opt)
  File "/opt/virtualenvs/python3/lib/python3.8/site-packages/sympy/polys/polyutils.py", line 348, in _dict_from_expr
    raise PolynomialError('non-commutative expressions are not supported')
sympy.polys.polyerrors.PolynomialError: non-commutative expressions are not supported

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/opt/virtualenvs/python3/lib/python3.8/site-packages/sympy/polys/polytools.py", line 6390, in factor
    return _generic_factor(f, gens, args, method='factor')
  File "/opt/virtualenvs/python3/lib/python3.8/site-packages/sympy/polys/polytools.py", line 6062, in _generic_factor
    return _symbolic_factor(sympify(expr), opt, method)
  File "/opt/virtualenvs/python3/lib/python3.8/site-packages/sympy/polys/polytools.py", line 6002, in _symbolic_factor
    coeff, factors = _symbolic_factor_list(together(expr, fraction=opt['fraction']), opt, method)
  File "/opt/virtualenvs/python3/lib/python3.8/site-packages/sympy/polys/polytools.py", line 5961, in _symbolic_factor_list
    poly, _ = _poly_from_expr(base, opt)
  File "/opt/virtualenvs/python3/lib/python3.8/site-packages/sympy/polys/polytools.py", line 4315, in _poly_from_expr
    rep, opt = _dict_from_expr(expr, opt)
  File "/opt/virtualenvs/python3/lib/python3.8/site-packages/sympy/polys/polyutils.py", line 348, in _dict_from_expr
    raise PolynomialError('non-commutative expressions are not supported')
sympy.polys.polyerrors.PolynomialError: non-commutative expressions are not supported

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/opt/virtualenvs/python3/lib/python3.8/site-packages/sympy/core/exprtools.py", line 1434, in factor_nc
    return factor(expr).subs(rep)
  File "/opt/virtualenvs/python3/lib/python3.8/site-packages/sympy/polys/polytools.py", line 6394, in factor
    return factor_nc(f)
  File "/opt/virtualenvs/python3/lib/python3.8/site-packages/sympy/core/exprtools.py", line 1434, in factor_nc
    return factor(expr).subs(rep)
  File "/opt/virtualenvs/python3/lib/python3.8/site-packages/sympy/polys/polytools.py", line 6394, in factor
    return factor_nc(f)
  File "/opt/virtualenvs/python3/lib/python3.8/site-packages/sympy/core/exprtools.py", line 1444, in factor_nc
    c = gcd(c, Mul._from_args(a[0]))
  File "/opt/virtualenvs/python3/lib/python3.8/site-packages/sympy/polys/polytools.py", line 5306, in gcd
    (F, G), opt = parallel_poly_from_expr((f, g), *gens, **args)
  File "/opt/virtualenvs/python3/lib/python3.8/site-packages/sympy/polys/polytools.py", line 4340, in parallel_poly_from_expr
    return _parallel_poly_from_expr(exprs, opt)
  File "/opt/virtualenvs/python3/lib/python3.8/site-packages/sympy/polys/polytools.py", line 4393, in _parallel_poly_from_expr
    reps, opt = _parallel_dict_from_expr(exprs, opt)
  File "/opt/virtualenvs/python3/lib/python3.8/site-packages/sympy/polys/polyutils.py", line 334, in _parallel_dict_from_expr
    reps, gens = _parallel_dict_from_expr_no_gens(exprs, opt)
  File "/opt/virtualenvs/python3/lib/python3.8/site-packages/sympy/polys/polyutils.py", line 276, in _parallel_dict_from_expr_no_gens
    gens = _sort_gens(gens, opt=opt)
  File "/opt/virtualenvs/python3/lib/python3.8/site-packages/sympy/polys/polyutils.py", line 102, in _sort_gens
    gens = sorted(gens, key=order_key)
  File "/opt/virtualenvs/python3/lib/python3.8/site-packages/sympy/polys/polyutils.py", line 74, in order_key
    gen = str(gen)
  File "/opt/virtualenvs/python3/lib/python3.8/site-packages/sympy/core/_print_helpers.py", line 29, in __str__
    return sstr(self, order=None)
  File "/opt/virtualenvs/python3/lib/python3.8/site-packages/sympy/printing/printer.py", line 373, in __call__
    return self.__wrapped__(*args, **kwargs)
  File "/opt/virtualenvs/python3/lib/python3.8/site-packages/sympy/printing/str.py", line 916, in sstr
    s = p.doprint(expr)
  File "/opt/virtualenvs/python3/lib/python3.8/site-packages/sympy/printing/printer.py", line 291, in doprint
    return self._str(self._print(expr))
  File "/opt/virtualenvs/python3/lib/python3.8/site-packages/sympy/printing/printer.py", line 329, in _print
    return getattr(self, printmethod)(expr, **kwargs)
  File "/opt/virtualenvs/python3/lib/python3.8/site-packages/sympy/printing/str.py", line 871, in _print_BaseScalarField
    return field._coord_sys.symbols[field._index].name
AttributeError: 'Dummy' object has no attribute 'symbols'
```
