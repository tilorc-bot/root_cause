# 22393: Problem with sympy simplify and symp Piecewise

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22393](https://github.com/sympy/sympy/issues/22393) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise`, `simplify` |
| **Opened** | 2021-10-31 |
| **Updated** | 2021-11-01 |

## Body

The following code:

```
import sympy as sp
x = sp.Symbol('x')
pw = sp.Piecewise((0, 1 < sp.Max(-0.5, x+0.5)), (1, True))
a = sp.simplify(pw)
```

leads to:

```
---------------------------------------------------------------------------
KeyError                                  Traceback (most recent call last)
~/pystencils/sympy/sympy/polys/polyutils.py in _parallel_dict_from_expr_if_gens(exprs, opt)
    210 
--> 211                         monom[indices[base]] = exp
    212                     except KeyError:

KeyError: Max(-0.5, x + 0.5)

During handling of the above exception, another exception occurred:

PolynomialError                           Traceback (most recent call last)
~/pystencils/sympy/sympy/solvers/inequalities.py in _solve_inequality(ie, s, linear)
    824     try:
--> 825         p = Poly(expr, s)
    826         if p.degree() == 0:

~/pystencils/sympy/sympy/polys/polytools.py in __new__(cls, rep, *gens, **args)
    168             else:
--> 169                 return cls._from_expr(rep, opt)
    170 

~/pystencils/sympy/sympy/polys/polytools.py in _from_expr(cls, rep, opt)
    297         """Construct a polynomial from an expression. """
--> 298         rep, opt = _dict_from_expr(rep, opt)
    299         return cls._from_dict(rep, opt)

~/pystencils/sympy/sympy/polys/polyutils.py in _dict_from_expr(expr, opt)
    367     if opt.gens:
--> 368         rep, gens = _dict_from_expr_if_gens(expr, opt)
    369     else:

~/pystencils/sympy/sympy/polys/polyutils.py in _dict_from_expr_if_gens(expr, opt)
    306     """Transform an expression into a multinomial form given generators. """
--> 307     (poly,), gens = _parallel_dict_from_expr_if_gens((expr,), opt)
    308     return poly, gens

~/pystencils/sympy/sympy/polys/polyutils.py in _parallel_dict_from_expr_if_gens(exprs, opt)
    215                         else:
--> 216                             raise PolynomialError("%s contains an element of "
    217                                                   "the set of generators." % factor)

PolynomialError: Max(-0.5, x + 0.5) contains an element of the set of generators.

During handling of the above exception, another exception occurred:

KeyError                                  Traceback (most recent call last)
~/pystencils/sympy/sympy/polys/polyutils.py in _parallel_dict_from_expr_if_gens(exprs, opt)
    210 
--> 211                         monom[indices[base]] = exp
    212                     except KeyError:

KeyError: Max(-0.5, x + 0.5)

During handling of the above exception, another exception occurred:

PolynomialError                           Traceback (most recent call last)
~/pystencils/sympy/sympy/solvers/inequalities.py in reduce_rational_inequalities(exprs, gen, relational)
    245             try:
--> 246                 (numer, denom), opt = parallel_poly_from_expr(
    247                     (numer, denom), gen)

~/pystencils/sympy/sympy/polys/polytools.py in parallel_poly_from_expr(exprs, *gens, **args)
   4350     opt = options.build_options(gens, args)
-> 4351     return _parallel_poly_from_expr(exprs, opt)
   4352 

~/pystencils/sympy/sympy/polys/polytools.py in _parallel_poly_from_expr(exprs, opt)
   4403 
-> 4404     reps, opt = _parallel_dict_from_expr(exprs, opt)
   4405     if not opt.gens:

~/pystencils/sympy/sympy/polys/polyutils.py in _parallel_dict_from_expr(exprs, opt)
    331     if opt.gens:
--> 332         reps, gens = _parallel_dict_from_expr_if_gens(exprs, opt)
    333     else:

~/pystencils/sympy/sympy/polys/polyutils.py in _parallel_dict_from_expr_if_gens(exprs, opt)
    215                         else:
--> 216                             raise PolynomialError("%s contains an element of "
    217                                                   "the set of generators." % factor)

PolynomialError: Max(-0.5, x + 0.5) contains an element of the set of generators.

During handling of the above exception, another exception occurred:

PolynomialError                           Traceback (most recent call last)
~/pystencils/sympy/sympy/solvers/inequalities.py in _solve_inequality(ie, s, linear)
    833             try:
--> 834                 rv = reduce_rational_inequalities([[ie]], s)
    835             except PolynomialError:

~/pystencils/sympy/sympy/solvers/inequalities.py in reduce_rational_inequalities(exprs, gen, relational)
    248             except PolynomialError:
--> 249                 raise PolynomialError(filldedent('''
    250                     only polynomials and rational functions are

PolynomialError: 
only polynomials and rational functions are supported in this context.

During handling of the above exception, another exception occurred:

RecursionError                            Traceback (most recent call last)
/var/folders/07/0d7kq8fd0sx24cs53zz90_qc0000gp/T/ipykernel_10720/2974236209.py in <module>
      3 x = sp.Symbol('x')
      4 pw = sp.Piecewise((0, 1 < sp.Max(-0.5, x+0.5)), (1, True))
----> 5 a = sp.simplify(pw)

~/pystencils/sympy/sympy/simplify/simplify.py in simplify(expr, ratio, measure, rational, inverse, doit, **kwargs)
    598     _eval_simplify = getattr(expr, '_eval_simplify', None)
    599     if _eval_simplify is not None:
--> 600         return _eval_simplify(**kwargs)
    601 
    602     original_expr = expr = collect_abs(signsimp(expr))

~/pystencils/sympy/sympy/functions/elementary/piecewise.py in _eval_simplify(self, **kwargs)
    306 
    307     def _eval_simplify(self, **kwargs):
--> 308         return piecewise_simplify(self, **kwargs)
    309 
    310     def _eval_as_leading_term(self, x, logx=None, cdir=0):

~/pystencils/sympy/sympy/functions/elementary/piecewise.py in piecewise_simplify(expr, **kwargs)
   1267 
   1268 def piecewise_simplify(expr, **kwargs):
-> 1269     expr = piecewise_simplify_arguments(expr, **kwargs)
   1270     if not isinstance(expr, Piecewise):
   1271         return expr

~/pystencils/sympy/sympy/functions/elementary/piecewise.py in piecewise_simplify_arguments(expr, **kwargs)
   1219         # and it won't handle symbols treated as
   1220         # booleans
-> 1221         ok, abe_ = expr._intervals(x, err_on_Eq=True)
   1222         if ok:
   1223             args = []

~/pystencils/sympy/sympy/functions/elementary/piecewise.py in _intervals(self, sym, err_on_Eq)
    706         reps = {}
    707         for r in keys:
--> 708             ok, s = _solve_relational(r)
    709             if ok != True:
    710                 return False, ok

~/pystencils/sympy/sympy/functions/elementary/piecewise.py in _solve_relational(r)
    677                 return nonsymfail(r)
    678             try:
--> 679                 rv = _solve_inequality(r, sym)
    680             except NotImplementedError:
    681                 return False, 'Unable to solve relational %s for %s.' % (r, sym)

~/pystencils/sympy/sympy/solvers/inequalities.py in _solve_inequality(ie, s, linear)
    834                 rv = reduce_rational_inequalities([[ie]], s)
    835             except PolynomialError:
--> 836                 rv = solve_univariate_inequality(ie, s)
    837             # remove restrictions wrt +/-oo that may have been
    838             # applied when using sets to simplify the relationship

~/pystencils/sympy/sympy/solvers/inequalities.py in solve_univariate_inequality(expr, gen, relational, domain, continuous)
    496     else:
    497         e = expr.lhs - expr.rhs
--> 498         period = periodicity(e, gen)
    499         if period == S.Zero:
    500             e = expand_mul(e)

~/pystencils/sympy/sympy/calculus/util.py in periodicity(f, symbol, check)
    498         k, g = f.as_independent(symbol)
    499         if k is not S.Zero:
--> 500             return periodicity(g, symbol)
    501 
    502         period = _periodicity(g.args, symbol)

~/pystencils/sympy/sympy/calculus/util.py in periodicity(f, symbol, check)
    518 
    519     elif period is None:
--> 520         g_s = decompogen(f, symbol)
    521         num_of_gs = len(g_s)
    522         if num_of_gs > 1:

~/pystencils/sympy/sympy/solvers/decompogen.py in decompogen(f, symbol)
     60         f1 = f.subs(gens[0], symbol)
     61         f2 = gens[0]
---> 62         result += [f1] + decompogen(f2, symbol)
     63         return result
     64 

~/pystencils/sympy/sympy/solvers/decompogen.py in decompogen(f, symbol)
     60         f1 = f.subs(gens[0], symbol)
     61         f2 = gens[0]
---> 62         result += [f1] + decompogen(f2, symbol)
     63         return result
     64 

~/pystencils/sympy/sympy/solvers/decompogen.py in decompogen(f, symbol)
     60         f1 = f.subs(gens[0], symbol)
     61         f2 = gens[0]
---> 62         result += [f1] + decompogen(f2, symbol)
     63         return result
     64 

... last 3 frames repeated, from the frame below ...

~/pystencils/sympy/sympy/solvers/decompogen.py in decompogen(f, symbol)
     60         f1 = f.subs(gens[0], symbol)
     61         f2 = gens[0]
---> 62         result += [f1] + decompogen(f2, symbol)
     63         return result
     64 

RecursionError: maximum recursion depth exceeded
```


Problem was introduced with: https://github.com/sympy/sympy/commit/34289ce4d92cc9424b05a01b7fa74d156853c392

mention #22286, @mkuron und @smichr
