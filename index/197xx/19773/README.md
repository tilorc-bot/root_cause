# 19773: AttributeError: 'Add' object has no attribute '_prec' from hyperexpand

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19773](https://github.com/sympy/sympy/issues/19773) |
| **State** | open |
| **Labels** | `integrals.transforms` |
| **Opened** | 2020-07-14 |
| **Updated** | 2020-07-18 |

## Body

```
>>> equ_laplace
470.0*s**2/(1.0*s**4 + 18.7*s**3 + 17.9*s**2 + 4.68*s + 0.131)
>>> inverse_laplace_transform(apart((equ_laplace), s, full=True).doit(), s, t)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "./sympy/integrals/transforms.py", line 1293, in inverse_laplace_transform
    return InverseLaplaceTransform(F, s, t, plane).doit(**hints)
  File "./sympy/integrals/transforms.py", line 121, in doit
    self.function_variable, self.transform_variable, **hints)
  File "./sympy/integrals/transforms.py", line 1245, in _compute_transform
    return _inverse_laplace_transform(F, s, t, self.fundamental_plane, **hints)
  File "./sympy/integrals/transforms.py", line 206, in wrapper
    res = func(*args, **kwargs)
  File "./sympy/integrals/transforms.py", line 1172, in _inverse_laplace_transform
    needeval=True, noconds=False)
  File "./sympy/integrals/transforms.py", line 875, in inverse_mellin_transform
    return InverseMellinTransform(F, s, x, strip[0], strip[1]).doit(**hints)
  File "./sympy/integrals/transforms.py", line 121, in doit
    self.function_variable, self.transform_variable, **hints)
  File "./sympy/integrals/transforms.py", line 819, in _compute_transform
    return _inverse_mellin_transform(F, s, x, strip, **hints)
  File "./sympy/integrals/transforms.py", line 206, in wrapper
    res = func(*args, **kwargs)
  File "./sympy/integrals/transforms.py", line 746, in _inverse_mellin_transform
    h = hyperexpand(G)
  File "./sympy/simplify/hyperexpand.py", line 2491, in hyperexpand
    return f.replace(hyper, do_replace).replace(meijerg, do_meijer)
  File "./sympy/core/basic.py", line 1492, in replace
    rv = walk(self, rec_replace)
  File "./sympy/core/basic.py", line 1476, in walk
    rv = F(rv)
  File "./sympy/core/basic.py", line 1485, in rec_replace
    v = _value(expr, result)
  File "./sympy/core/basic.py", line 1414, in <lambda>
    _value = lambda expr, result: value(*expr.args)
  File "./sympy/simplify/hyperexpand.py", line 2488, in do_meijer
    allow_hyper, rewrite=rewrite, place=place)
  File "./sympy/simplify/hyperexpand.py", line 2373, in _meijergexpand
    t, 1/z0)
  File "./sympy/simplify/hyperexpand.py", line 2299, in do_slater
    t, premult, bh, rewrite=None)
  File "./sympy/simplify/hyperexpand.py", line 2048, in _hyperexpand
    formula = build_hypergeometric_formula(func)
  File "./sympy/simplify/hyperexpand.py", line 1875, in build_hypergeometric_formula
    poly = Poly(expr, _x)
  File "./sympy/polys/polytools.py", line 163, in __new__
    return cls._from_expr(rep, opt)
  File "./sympy/polys/polytools.py", line 293, in _from_expr
    return cls._from_dict(rep, opt)
  File "./sympy/polys/polytools.py", line 237, in _from_dict
    domain, rep = construct_domain(rep, opt=opt)
  File "./sympy/polys/constructor.py", line 275, in construct_domain
    result = _construct_composite(coeffs, opt)
  File "./sympy/polys/constructor.py", line 200, in _construct_composite
    max_prec = max([c._prec for c in coeffs])
  File "./sympy/polys/constructor.py", line 200, in <listcomp>
    max_prec = max([c._prec for c in coeffs])
AttributeError: 'Add' object has no attribute '_prec'
>>> apart((equ_laplace), s, full=True).doit()
1.0*(4668.2356255633 - 20625.6381858767*(-0.482231200549273 - 0.0283089619304889*I)**2 - 1132.17600946867*(-0.482231200549273 - 0.0283089619304889*I)**3 + 292.024336992219*I)/(s + 0.482231200549273 + 0.0283089619304889*I) + 1.0*(4668.2356255633 - 292.024336992219*I - 1132.17600946867*(-0.482231200549273 + 0.0283089619304889*I)**3 - 20625.6381858767*(-0.482231200549273 + 0.0283089619304889*I)**2)/(s + 0.482231200549273 - 0.0283089619304889*I) - 28.1057785843441/(s + 17.7038273656911) + 0.131240160737718/(s + 0.0317102332103131)
```
