# 23677: minimal_polynomial fails for very complicated algebraic number

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23677](https://github.com/sympy/sympy/issues/23677) |
| **State** | open |
| **Labels** | `Performance`, `polys` |
| **Opened** | 2022-06-24 |
| **Updated** | 2022-07-04 |

## Body

I get the following error:

```
    poly = sympy.Poly(sympy.minimal_polynomial(expr))
  File "venv-sympy/lib/python3.8/site-packages/sympy/polys/numberfields/minpoly.py", line 701, in minimal_polynomial
    result = _minpoly_compose(ex, x, domain)
  File "venv-sympy/lib/python3.8/site-packages/sympy/polys/numberfields/minpoly.py", line 581, in _minpoly_compose
    res = _minpoly_add(x, dom, *ex.args)
  File "venv-sympy/lib/python3.8/site-packages/sympy/polys/numberfields/minpoly.py", line 370, in _minpoly_add
    mp = _minpoly_op_algebraic_element(Add, a[0], a[1], x, dom)
  File "venv-sympy/lib/python3.8/site-packages/sympy/polys/numberfields/minpoly.py", line 250, in _minpoly_op_algebraic_element
    mp1 = _minpoly_compose(ex1, x, dom)
  File "venv-sympy/lib/python3.8/site-packages/sympy/polys/numberfields/minpoly.py", line 594, in _minpoly_compose
    mp1 = minimal_polynomial(ex1, x)
  File "venv-sympy/lib/python3.8/site-packages/sympy/polys/numberfields/minpoly.py", line 701, in minimal_polynomial
    result = _minpoly_compose(ex, x, domain)
  File "venv-sympy/lib/python3.8/site-packages/sympy/polys/numberfields/minpoly.py", line 606, in _minpoly_compose
    res = _minpoly_pow(ex.base, ex.exp, x, dom)
  File "venv-sympy/lib/python3.8/site-packages/sympy/polys/numberfields/minpoly.py", line 345, in _minpoly_pow
    mp = _minpoly_compose(ex, x, dom)
  File "venv-sympy/lib/python3.8/site-packages/sympy/polys/numberfields/minpoly.py", line 581, in _minpoly_compose
    res = _minpoly_add(x, dom, *ex.args)
  File "venv-sympy/lib/python3.8/site-packages/sympy/polys/numberfields/minpoly.py", line 373, in _minpoly_add
    mp = _minpoly_op_algebraic_element(Add, p, px, x, dom, mp1=mp)
  File "venv-sympy/lib/python3.8/site-packages/sympy/polys/numberfields/minpoly.py", line 287, in _minpoly_op_algebraic_element
    res = _choose_factor(factors, x, op(ex1, ex2), dom)
  File "venv-sympy/lib/python3.8/site-packages/sympy/polys/numberfields/minpoly.py", line 90, in _choose_factor
    raise NotImplementedError("multiple candidates for the minimal polynomial of %s" % v)
NotImplementedError: multiple candidates for the minimal polynomial of -593391458458356671712000000*CRootOf(4000000*x**3 - 239960000*x**2 + 4782399900*x - 31663998001, 0)*CRootOf(4000000*x**3 - 239960000*x**2 + 4782399900*x - 31663998001, 1)**2 - 593391458458356671712000000*CRootOf(4000000*x**3 - 239960000*x**2 + 4782399900*x - 31663998001, 0)**2*CRootOf(4000000*x**3 - 239960000*x**2 + 4782399900*x - 31663998001, 1) - 1476464424954240000000000*CRootOf(4000000*x**3 - 239960000*x**2 + 4782399900*x - 31663998001, 0)**2*CRootOf(4000000*x**3 - 239960000*x**2 + 4782399900*x - 31663998001, 1)**3 - 1476464424954240000000000*CRootOf(4000000*x**3 - 239960000*x**2 + 4782399900*x - 31663998001, 0)**3*CRootOf(4000000*x**3 - 239960000*x**2 + 4782399900*x - 31663998001, 1)**2 - 39878756418031796275267195200*CRootOf(4000000*x**3 - 239960000*x**2 + 4782399900*x - 31663998001, 1) - 99225501687553535904000000*CRootOf(4000000*x**3 - 239960000*x**2 + 4782399900*x - 31663998001, 1)**3 - 39878756418031796275267195200*CRootOf(4000000*x**3 - 239960000*x**2 + 4782399900*x - 31663998001, 0) - 246896663036160000000000*CRootOf(4000000*x**3 - 239960000*x**2 + 4782399900*x - 31663998001, 0)*CRootOf(4000000*x**3 - 239960000*x**2 + 4782399900*x - 31663998001, 1)**4 - 99225501687553535904000000*CRootOf(4000000*x**3 - 239960000*x**2 + 4782399900*x - 31663998001, 0)**3 - 614323200000000000000*CRootOf(4000000*x**3 - 239960000*x**2 + 4782399900*x - 31663998001, 0)**3*CRootOf(4000000*x**3 - 239960000*x**2 + 4782399900*x - 31663998001, 1)**4 - 246896663036160000000000*CRootOf(4000000*x**3 - 239960000*x**2 + 4782399900*x - 31663998001, 0)**4*CRootOf(4000000*x**3 - 239960000*x**2 + 4782399900*x - 31663998001, 1) - 614323200000000000000*CRootOf(4000000*x**3 - 239960000*x**2 + 4782399900*x - 31663998001, 0)**4*CRootOf(4000000*x**3 - 239960000*x**2 + 4782399900*x - 31663998001, 1)**3 + 7680000000000000000*CRootOf(4000000*x**3 - 239960000*x**2 + 4782399900*x - 31663998001, 0)**4*CRootOf(4000000*x**3 - 239960000*x**2 + 4782399900*x - 31663998001, 1)**4 + 1240473830323209600000000*CRootOf(4000000*x**3 - 239960000*x**2 + 4782399900*x - 31663998001, 0)**4 + 1240473830323209600000000*CRootOf(4000000*x**3 - 239960000*x**2 + 4782399900*x - 31663998001, 1)**4 + 200361370275616536577343808012 + 18458112576000000000000*CRootOf(4000000*x**3 - 239960000*x**2 + 4782399900*x - 31663998001, 0)**4*CRootOf(4000000*x**3 - 239960000*x**2 + 4782399900*x - 31663998001, 1)**2 + 18458112576000000000000*CRootOf(4000000*x**3 - 239960000*x**2 + 4782399900*x - 31663998001, 0)**2*CRootOf(4000000*x**3 - 239960000*x**2 + 4782399900*x - 31663998001, 1)**4 + 2981354896834339226880720000*CRootOf(4000000*x**3 - 239960000*x**2 + 4782399900*x - 31663998001, 0)**2 + 2981354896834339226880720000*CRootOf(4000000*x**3 - 239960000*x**2 + 4782399900*x - 31663998001, 1)**2
```
Basically, I am trying to simplify a complicated expression with many `CRootOf` terms by replacing it with one root of its minimal polynomial. The original expression can be seen in the error message. It is even more complicated than the algebraic number in #19732 and it seems that like in that case `prec` in `_choose_factor` is not sufficient for my purpose. How can I increase `prec`? Is there an alternative way to simplify such a complicated expression?
