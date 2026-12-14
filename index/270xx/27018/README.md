# 27018: KeyError: RisingFactorial(_t + 0.8, 1.0)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27018](https://github.com/sympy/sympy/issues/27018) |
| **State** | open |
| **Labels** | `floats`, `integrals.meijerg`, `solvers.solveset` |
| **Opened** | 2024-08-29 |
| **Updated** | 2024-08-29 |

## Body

The following code gives the errors below. Thanks!

```
import sympy as sp

# Define the variable
x = sp.symbols('x')

# Define the integrand
integrand = (1 - 1 / (x**(1/5))) / (1 - x)

# Define the integral
integral = sp.integrate(integrand, (x, 0, 1))

# Display the result
integral

```

Errors:

```
{
	"name": "PolynomialError",
	"message": "RisingFactorial(_t + 0.8, 1.0) contains an element of the set of generators.",
	"stack": "---------------------------------------------------------------------------
KeyError                                  Traceback (most recent call last)
File ~/myenv/lib64/python3.12/site-packages/sympy/polys/polyutils.py:229, in _parallel_dict_from_expr_if_gens(exprs, opt)
    227         base, exp = decompose_power_rat(factor)
--> 229     monom[indices[base]] = exp
    230 except KeyError:

KeyError: RisingFactorial(_t + 0.8, 1.0)

During handling of the above exception, another exception occurred:

PolynomialError                           Traceback (most recent call last)
File ~/myenv/lib64/python3.12/site-packages/sympy/polys/partfrac.py:81, in apart(f, x, full, **options)
     80 try:
---> 81     (P, Q), opt = parallel_poly_from_expr((P, Q), x, **options)
     82 except PolynomialError as msg:

File ~/myenv/lib64/python3.12/site-packages/sympy/polys/polytools.py:4538, in parallel_poly_from_expr(exprs, *gens, **args)
   4537 opt = options.build_options(gens, args)
-> 4538 return _parallel_poly_from_expr(exprs, opt)

File ~/myenv/lib64/python3.12/site-packages/sympy/polys/polytools.py:4589, in _parallel_poly_from_expr(exprs, opt)
   4587         exprs[i] = exprs[i].as_expr()
-> 4589 reps, opt = _parallel_dict_from_expr(exprs, opt)
   4590 if not opt.gens:

File ~/myenv/lib64/python3.12/site-packages/sympy/polys/polyutils.py:350, in _parallel_dict_from_expr(exprs, opt)
    349 if opt.gens:
--> 350     reps, gens = _parallel_dict_from_expr_if_gens(exprs, opt)
    351 else:

File ~/myenv/lib64/python3.12/site-packages/sympy/polys/polyutils.py:234, in _parallel_dict_from_expr_if_gens(exprs, opt)
    233             else:
--> 234                 raise PolynomialError(\"%s contains an element of \"
    235                                       \"the set of generators.\" % factor)
    237 monom = tuple(monom)

PolynomialError: RisingFactorial(_t + 0.8, 1.0) contains an element of the set of generators.

During handling of the above exception, another exception occurred:

PolynomialError                           Traceback (most recent call last)
Cell In[3], line 10
      7 integrand = (1 - 1 / (x**(1/5))) / (1 - x)
      9 # Define the integral
---> 10 integral = sp.integrate(integrand, (x, 0, 1))
     12 # Display the result
     13 integral

File ~/myenv/lib64/python3.12/site-packages/sympy/integrals/integrals.py:1574, in integrate(meijerg, conds, risch, heurisch, manual, *args, **kwargs)
   1571 integral = Integral(*args, **kwargs)
   1573 if isinstance(integral, Integral):
-> 1574     return integral.doit(**doit_flags)
   1575 else:
   1576     new_args = [a.doit(**doit_flags) if isinstance(a, Integral) else a
   1577         for a in integral.args]

File ~/myenv/lib64/python3.12/site-packages/sympy/integrals/integrals.py:506, in Integral.doit(self, **hints)
    504 if reps:
    505     undo = {v: k for k, v in reps.items()}
--> 506     did = self.xreplace(reps).doit(**hints)
    507     if isinstance(did, tuple):  # when separate=True
    508         did = tuple([i.xreplace(undo) for i in did])

File ~/myenv/lib64/python3.12/site-packages/sympy/integrals/integrals.py:619, in Integral.doit(self, **hints)
    617     antideriv = None
    618 else:
--> 619     antideriv = self._eval_integral(
    620         function, xab[0], **eval_kwargs)
    621     if antideriv is None and meijerg is True:
    622         ret = try_meijerg(function, xab)

File ~/myenv/lib64/python3.12/site-packages/sympy/integrals/integrals.py:1157, in Integral._eval_integral(self, f, x, meijerg, risch, manual, heurisch, conds, final)
   1152     f = sincos_to_sum(f).expand(mul=True, deep=False)
   1153     if f.is_Add:
   1154         # Note: risch will be identical on the expanded
   1155         # expression, but maybe it will be able to pick out parts,
   1156         # like x*(exp(x) + erf(x)).
-> 1157         return self._eval_integral(f, x, **eval_kwargs)
   1159 if h is not None:
   1160     parts.append(coeff * h)

File ~/myenv/lib64/python3.12/site-packages/sympy/integrals/integrals.py:1105, in Integral._eval_integral(self, f, x, meijerg, risch, manual, heurisch, conds, final)
   1102 if meijerg is not False and h is None:
   1103     # rewrite using G functions
   1104     try:
-> 1105         h = meijerint_indefinite(g, x)
   1106     except NotImplementedError:
   1107         _debug('NotImplementedError from meijerint_definite')

File ~/myenv/lib64/python3.12/site-packages/sympy/integrals/meijerint.py:1669, in meijerint_indefinite(f, x)
   1667 results = []
   1668 for a in sorted(_find_splitting_points(f, x) | {S.Zero}, key=default_sort_key):
-> 1669     res = _meijerint_indefinite_1(f.subs(x, x + a), x)
   1670     if not res:
   1671         continue

File ~/myenv/lib64/python3.12/site-packages/sympy/integrals/meijerint.py:1736, in _meijerint_indefinite_1(f, x)
   1734 else:
   1735     place = None
-> 1736 r = hyperexpand(r.subs(t, a*x**b), place=place)
   1738 # now substitute back
   1739 # Note: we really do want the powers of x to combine.
   1740 res += powdenest(fac_*r, polar=True)

File ~/myenv/lib64/python3.12/site-packages/sympy/simplify/hyperexpand.py:2494, in hyperexpand(f, allow_hyper, rewrite, place)
   2492     if not r.has(nan, zoo, oo, -oo):
   2493         return r
-> 2494 return f.replace(hyper, do_replace).replace(meijerg, do_meijer)

File ~/myenv/lib64/python3.12/site-packages/sympy/core/basic.py:1749, in Basic.replace(self, query, value, map, simultaneous, exact)
   1746             expr = v
   1747     return expr
-> 1749 rv = walk(self, rec_replace)
   1750 return (rv, mapping) if map else rv

File ~/myenv/lib64/python3.12/site-packages/sympy/core/basic.py:1734, in Basic.replace.<locals>.walk(rv, F)
   1732                     if rv == e and e != newargs[i]:
   1733                         return rv
-> 1734     rv = F(rv)
   1735 return rv

File ~/myenv/lib64/python3.12/site-packages/sympy/core/basic.py:1742, in Basic.replace.<locals>.rec_replace(expr)
   1740 result = _query(expr)
   1741 if result or result == {}:
-> 1742     v = _value(expr, result)
   1743     if v is not None and v != expr:
   1744         if map:

File ~/myenv/lib64/python3.12/site-packages/sympy/core/basic.py:1671, in Basic.replace.<locals>.<lambda>(expr, result)
   1669     _value = lambda expr, result: value(*expr.args)
   1670 elif callable(value):
-> 1671     _value = lambda expr, result: value(*expr.args)
   1672 else:
   1673     raise TypeError(
   1674         \"given a type, replace() expects another \"
   1675         \"type or a callable\")

File ~/myenv/lib64/python3.12/site-packages/sympy/simplify/hyperexpand.py:2490, in hyperexpand.<locals>.do_meijer(ap, bq, z)
   2489 def do_meijer(ap, bq, z):
-> 2490     r = _meijergexpand(G_Function(ap[0], ap[1], bq[0], bq[1]), z,
   2491                allow_hyper, rewrite=rewrite, place=place)
   2492     if not r.has(nan, zoo, oo, -oo):
   2493         return r

File ~/myenv/lib64/python3.12/site-packages/sympy/simplify/hyperexpand.py:2368, in _meijergexpand(func, z0, allow_hyper, rewrite, place)
   2365     return res, cond
   2367 t = Dummy('t')
-> 2368 slater1, cond1 = do_slater(func.an, func.bm, func.ap, func.bq, z, z0)
   2370 def tr(l):
   2371     return [1 - x for x in l]

File ~/myenv/lib64/python3.12/site-packages/sympy/simplify/hyperexpand.py:2301, in _meijergexpand.<locals>.do_slater(an, bm, ap, bq, z, zfinal)
   2298     # NOTE even though k \"is\" +-1, this has to be t/k instead of
   2299     #      t*k ... we are using polar numbers for consistency!
   2300     premult = (t/k)**bh
-> 2301     hyp = _hyperexpand(Hyper_Function(nap, nbq), harg, ops,
   2302                        t, premult, bh, rewrite=None)
   2303     res += fac * hyp
   2304 else:

File ~/myenv/lib64/python3.12/site-packages/sympy/simplify/hyperexpand.py:2042, in _hyperexpand(func, z, ops0, z0, premult, prem, rewrite)
   2040 # Now try a lerch phi formula
   2041 if formula is None:
-> 2042     formula = try_lerchphi(func)
   2044 if formula is None:
   2045     debug('  Could not find an origin. ',
   2046           'Will return answer in terms of '
   2047           'simpler hypergeometric functions.')

File ~/myenv/lib64/python3.12/site-packages/sympy/simplify/hyperexpand.py:1779, in try_lerchphi(func)
   1773             denom *= rf(a + t, k)
   1775 # Now do a partial fraction decomposition.
   1776 # We assemble two structures: a list monomials of pairs (a, b) representing
   1777 # a*t**b (b a non-negative integer), and a dict terms, where
   1778 # terms[a] = [(b, c)] means that there is a term b/(t-a)**c.
-> 1779 part = apart(numer/denom, t)
   1780 args = Add.make_args(part)
   1781 monomials = []

File ~/myenv/lib64/python3.12/site-packages/sympy/utilities/decorator.py:34, in threaded_factory.<locals>.threaded_func(expr, *args, **kwargs)
     31     return expr.__class__(func(expr.lhs, *args, **kwargs),
     32                           func(expr.rhs, *args, **kwargs))
     33 else:
---> 34     return func(expr, *args, **kwargs)

File ~/myenv/lib64/python3.12/site-packages/sympy/polys/partfrac.py:84, in apart(f, x, full, **options)
     82 except PolynomialError as msg:
     83     if f.is_commutative:
---> 84         raise PolynomialError(msg)
     85     # non-commutative
     86     if f.is_Mul:

PolynomialError: RisingFactorial(_t + 0.8, 1.0) contains an element of the set of generators."
}

```
