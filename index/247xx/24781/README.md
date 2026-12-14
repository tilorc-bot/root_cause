# 24781: TypeError on simple variance

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24781](https://github.com/sympy/sympy/issues/24781) |
| **State** | open |
| **Labels** | `already solved in master`, `stats` |
| **Opened** | 2023-02-24 |
| **Updated** | 2023-03-05 |

## Body

I am trying to compute the variance of a symbol but it raises a TypeError that I am not able to interpret. The expected values computes well and works as expected

```python
import sys
import sympy as sp
from sympy.stats import E, variance, Normal

print(sys.version)
print(sp.__version__)

Omega_m = sp.symbols("\\bar{\Omega}")

sigma_Omega_v  = sp.symbols('\sigma_{\Omega_v}')
sigma_Omega_h  = sp.symbols('\sigma_{\Omega_h}')
sigma_Omega_vh = sp.symbols('\sigma_{\Omega_{vh}}')

Omega_v_random  = Normal('\Omega_v',    0, sigma_Omega_v)
Omega_h_random  = Normal('\Omega_h',    0, sigma_Omega_h)
Omega_vh_random = Normal('\Omega_{vh}', 0, sigma_Omega_vh)

Omega = Omega_m + Omega_v_random + Omega_h_random + Omega_vh_random
print(E(Omega_m), variance(Omega_m))
print(E(Omega_v_random), variance(Omega_v_random))
print(E(Omega_h_random), variance(Omega_h_random))
print(E(Omega_vh_random), variance(Omega_vh_random))
print(E(Omega)) 
#raises TypeError : variance(Omega)
```
which prints : 
```
3.9.7 (default, Sep 16 2021, 08:50:36) 
[Clang 10.0.0 ]
1.11.1
\bar{\Omega} 0
0 \sigma_{\Omega_h}**2
0 \sigma_{\Omega_h}**2
0 \sigma_{\Omega_{vh}}**2
\bar{\Omega}
```

The error raised : 
```python
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
/var/folders/5k/bf4syt7x1zjbhc6b28srzzym0000gn/T/ipykernel_47486/3130547525.py in <module>
     22 print(E(Omega_vh_random), variance(Omega_vh_random))
     23 print(E(Omega))
---> 24 variance(Omega)

/opt/anaconda3/lib/python3.9/site-packages/sympy/stats/rv_interface.py in variance(X, condition, **kwargs)
     78         return Variance(X, condition)
     79 
---> 80     return cmoment(X, 2, condition, **kwargs)
     81 
     82 

/opt/anaconda3/lib/python3.9/site-packages/sympy/stats/rv_interface.py in cmoment(X, n, condition, evaluate, **kwargs)
    240     from sympy.stats.symbolic_probability import CentralMoment
    241     if evaluate:
--> 242         return CentralMoment(X, n, condition).doit()
    243     return CentralMoment(X, n, condition).rewrite(Integral)
    244 

/opt/anaconda3/lib/python3.9/site-packages/sympy/stats/symbolic_probability.py in doit(self, **hints)
    675 
    676     def doit(self, **hints):
--> 677         return self.rewrite(Expectation).doit(**hints)
    678 
    679     def _eval_rewrite_as_Expectation(self, X, n, condition=None, **kwargs):

/opt/anaconda3/lib/python3.9/site-packages/sympy/stats/symbolic_probability.py in doit(self, **hints)
    281             return self.func(expr)
    282         # Otherwise case is simple, pass work off to the ProbabilitySpace
--> 283         result = pspace(expr).compute_expectation(expr, evaluate=for_rewrite)
    284         if hasattr(result, 'doit') and for_rewrite:
    285             return result.doit(**hints)

/opt/anaconda3/lib/python3.9/site-packages/sympy/stats/rv.py in compute_expectation(self, expr, rvs, evaluate, **kwargs)
    444             expr = space.compute_expectation(expr, rvs & space.values, evaluate=False, **kwargs)
    445         if evaluate and hasattr(expr, 'doit'):
--> 446             return expr.doit(**kwargs)
    447         return expr
    448 

/opt/anaconda3/lib/python3.9/site-packages/sympy/integrals/integrals.py in doit(self, **hints)
    548                         **eval_kwargs)
    549                 else:
--> 550                     antideriv = self._eval_integral(
    551                         function, xab[0], **eval_kwargs)
    552             else:

/opt/anaconda3/lib/python3.9/site-packages/sympy/integrals/integrals.py in _eval_integral(self, f, x, meijerg, risch, manual, heurisch, conds, final)
    939         # Piecewise antiderivatives need to call special integrate.
    940         if isinstance(f, Piecewise):
--> 941             return f.piecewise_integrate(x, **eval_kwargs)
    942 
    943         # let's cut it short if `f` does not depend on `x`; if

/opt/anaconda3/lib/python3.9/site-packages/sympy/functions/elementary/piecewise.py in piecewise_integrate(self, x, **kwargs)
    364         """
    365         from sympy.integrals import integrate
--> 366         return self.func(*[(integrate(e, x, **kwargs), c) for e, c in self.args])
    367 
    368     def _handle_irel(self, x, handler):

/opt/anaconda3/lib/python3.9/site-packages/sympy/functions/elementary/piecewise.py in <listcomp>(.0)
    364         """
    365         from sympy.integrals import integrate
--> 366         return self.func(*[(integrate(e, x, **kwargs), c) for e, c in self.args])
    367 
    368     def _handle_irel(self, x, handler):

/opt/anaconda3/lib/python3.9/site-packages/sympy/integrals/integrals.py in integrate(meijerg, conds, risch, heurisch, manual, *args, **kwargs)
   1565 
   1566     if isinstance(integral, Integral):
-> 1567         return integral.doit(**doit_flags)
   1568     else:
   1569         new_args = [a.doit(**doit_flags) if isinstance(a, Integral) else a

/opt/anaconda3/lib/python3.9/site-packages/sympy/integrals/integrals.py in doit(self, **hints)
    610                     antideriv = None
    611                 else:
--> 612                     antideriv = self._eval_integral(
    613                         function, xab[0], **eval_kwargs)
    614                     if antideriv is None and meijerg is True:

/opt/anaconda3/lib/python3.9/site-packages/sympy/integrals/integrals.py in _eval_integral(self, f, x, meijerg, risch, manual, heurisch, conds, final)
   1105             if h is None and manual is not False:
   1106                 try:
-> 1107                     result = manualintegrate(g, x)
   1108                     if result is not None and not isinstance(result, Integral):
   1109                         if result.has(Integral) and not manual:

/opt/anaconda3/lib/python3.9/site-packages/sympy/integrals/manualintegrate.py in manualintegrate(f, var)
   1911     sympy.integrals.integrals.Integral
   1912     """
-> 1913     result = _manualintegrate(integral_steps(f, var))
   1914     # Clear the cache of u-parts
   1915     _parts_u_cache.clear()

/opt/anaconda3/lib/python3.9/site-packages/sympy/integrals/manualintegrate.py in integral_steps(integrand, symbol, **options)
   1481         return _integral_is_subclass
   1482 
-> 1483     result = do_one(
   1484         null_safe(special_function_rule),
   1485         null_safe(switch(key, {

/opt/anaconda3/lib/python3.9/site-packages/sympy/strategies/core.py in do_one_rl(expr)
     80     def do_one_rl(expr):
     81         for rl in rules:
---> 82             result = rl(expr)
     83             if result != expr:
     84                 return result

/opt/anaconda3/lib/python3.9/site-packages/sympy/strategies/core.py in do_one_rl(expr)
     80     def do_one_rl(expr):
     81         for rl in rules:
---> 82             result = rl(expr)
     83             if result != expr:
     84                 return result

/opt/anaconda3/lib/python3.9/site-packages/sympy/strategies/core.py in null_safe_rl(expr)
     60     """ Return original expr if rule returns None """
     61     def null_safe_rl(expr):
---> 62         result = rule(expr)
     63         if result is None:
     64             return expr

/opt/anaconda3/lib/python3.9/site-packages/sympy/integrals/manualintegrate.py in _alternatives(integral)
    353             debug("Rule {}: {}".format(count, rule))
    354 
--> 355             result = rule(integral)
    356             if (result and not isinstance(result, DontKnowRule) and
    357                 result != integral and result not in alts):

/opt/anaconda3/lib/python3.9/site-packages/sympy/strategies/core.py in conditioned_rl(expr)
     28     def conditioned_rl(expr):
     29         if cond(expr):
---> 30             return rule(expr)
     31         else:
     32             return expr

/opt/anaconda3/lib/python3.9/site-packages/sympy/integrals/manualintegrate.py in _rewriter(integral)
    311             rewritten = rewrite(*integral)
    312             if rewritten != integrand:
--> 313                 substep = integral_steps(rewritten, symbol)
    314                 if not isinstance(substep, DontKnowRule) and substep:
    315                     return RewriteRule(

/opt/anaconda3/lib/python3.9/site-packages/sympy/integrals/manualintegrate.py in integral_steps(integrand, symbol, **options)
   1481         return _integral_is_subclass
   1482 
-> 1483     result = do_one(
   1484         null_safe(special_function_rule),
   1485         null_safe(switch(key, {

/opt/anaconda3/lib/python3.9/site-packages/sympy/strategies/core.py in do_one_rl(expr)
     80     def do_one_rl(expr):
     81         for rl in rules:
---> 82             result = rl(expr)
     83             if result != expr:
     84                 return result

/opt/anaconda3/lib/python3.9/site-packages/sympy/strategies/core.py in null_safe_rl(expr)
     60     """ Return original expr if rule returns None """
     61     def null_safe_rl(expr):
---> 62         result = rule(expr)
     63         if result is None:
     64             return expr

/opt/anaconda3/lib/python3.9/site-packages/sympy/strategies/core.py in switch_rl(expr)
     90     def switch_rl(expr):
     91         rl = ruledict.get(key(expr), identity)
---> 92         return rl(expr)
     93     return switch_rl
     94 

/opt/anaconda3/lib/python3.9/site-packages/sympy/integrals/manualintegrate.py in add_rule(integral)
    559 def add_rule(integral):
    560     integrand, symbol = integral
--> 561     results = [integral_steps(g, symbol)
    562               for g in integrand.as_ordered_terms()]
    563     return None if None in results else AddRule(results, integrand, symbol)

/opt/anaconda3/lib/python3.9/site-packages/sympy/integrals/manualintegrate.py in <listcomp>(.0)
    559 def add_rule(integral):
    560     integrand, symbol = integral
--> 561     results = [integral_steps(g, symbol)
    562               for g in integrand.as_ordered_terms()]
    563     return None if None in results else AddRule(results, integrand, symbol)

/opt/anaconda3/lib/python3.9/site-packages/sympy/integrals/manualintegrate.py in integral_steps(integrand, symbol, **options)
   1481         return _integral_is_subclass
   1482 
-> 1483     result = do_one(
   1484         null_safe(special_function_rule),
   1485         null_safe(switch(key, {

/opt/anaconda3/lib/python3.9/site-packages/sympy/strategies/core.py in do_one_rl(expr)
     80     def do_one_rl(expr):
     81         for rl in rules:
---> 82             result = rl(expr)
     83             if result != expr:
     84                 return result

/opt/anaconda3/lib/python3.9/site-packages/sympy/strategies/core.py in do_one_rl(expr)
     80     def do_one_rl(expr):
     81         for rl in rules:
---> 82             result = rl(expr)
     83             if result != expr:
     84                 return result

/opt/anaconda3/lib/python3.9/site-packages/sympy/strategies/core.py in null_safe_rl(expr)
     60     """ Return original expr if rule returns None """
     61     def null_safe_rl(expr):
---> 62         result = rule(expr)
     63         if result is None:
     64             return expr

/opt/anaconda3/lib/python3.9/site-packages/sympy/integrals/manualintegrate.py in _alternatives(integral)
    353             debug("Rule {}: {}".format(count, rule))
    354 
--> 355             result = rule(integral)
    356             if (result and not isinstance(result, DontKnowRule) and
    357                 result != integral and result not in alts):

/opt/anaconda3/lib/python3.9/site-packages/sympy/integrals/manualintegrate.py in substitution_rule(integral)
   1328                     for expr in could_be_zero:
   1329                         if not fuzzy_not(expr.is_zero):
-> 1330                             substep = integral_steps(manual_subs(integrand, expr, 0), symbol)
   1331 
   1332                             if substep:

/opt/anaconda3/lib/python3.9/site-packages/sympy/integrals/manualintegrate.py in integral_steps(integrand, symbol, **options)
   1481         return _integral_is_subclass
   1482 
-> 1483     result = do_one(
   1484         null_safe(special_function_rule),
   1485         null_safe(switch(key, {

/opt/anaconda3/lib/python3.9/site-packages/sympy/strategies/core.py in do_one_rl(expr)
     80     def do_one_rl(expr):
     81         for rl in rules:
---> 82             result = rl(expr)
     83             if result != expr:
     84                 return result

/opt/anaconda3/lib/python3.9/site-packages/sympy/strategies/core.py in do_one_rl(expr)
     80     def do_one_rl(expr):
     81         for rl in rules:
---> 82             result = rl(expr)
     83             if result != expr:
     84                 return result

/opt/anaconda3/lib/python3.9/site-packages/sympy/strategies/core.py in null_safe_rl(expr)
     60     """ Return original expr if rule returns None """
     61     def null_safe_rl(expr):
---> 62         result = rule(expr)
     63         if result is None:
     64             return expr

/opt/anaconda3/lib/python3.9/site-packages/sympy/integrals/manualintegrate.py in _alternatives(integral)
    353             debug("Rule {}: {}".format(count, rule))
    354 
--> 355             result = rule(integral)
    356             if (result and not isinstance(result, DontKnowRule) and
    357                 result != integral and result not in alts):

/opt/anaconda3/lib/python3.9/site-packages/sympy/integrals/manualintegrate.py in substitution_rule(integral)
   1312                 continue
   1313 
-> 1314             if simplify(c - 1) != 0:
   1315                 _, denom = c.as_numer_denom()
   1316                 if subrule:

/opt/anaconda3/lib/python3.9/site-packages/sympy/simplify/simplify.py in simplify(expr, ratio, measure, rational, inverse, doit, **kwargs)
    758         expr = nfloat(expr, exponent=False)
    759 
--> 760     return done(expr)
    761 
    762 

/opt/anaconda3/lib/python3.9/site-packages/sympy/simplify/simplify.py in done(e)
    583 
    584     def done(e):
--> 585         rv = e.doit() if doit else e
    586         return shorter(rv, collect_abs(rv))
    587 

/opt/anaconda3/lib/python3.9/site-packages/sympy/core/operations.py in doit(self, **hints)
    453     def doit(self, **hints):
    454         if hints.get('deep', True):
--> 455             terms = [term.doit(**hints) for term in self.args]
    456         else:
    457             terms = self.args

/opt/anaconda3/lib/python3.9/site-packages/sympy/core/operations.py in <listcomp>(.0)
    453     def doit(self, **hints):
    454         if hints.get('deep', True):
--> 455             terms = [term.doit(**hints) for term in self.args]
    456         else:
    457             terms = self.args

/opt/anaconda3/lib/python3.9/site-packages/sympy/core/operations.py in doit(self, **hints)
    453     def doit(self, **hints):
    454         if hints.get('deep', True):
--> 455             terms = [term.doit(**hints) for term in self.args]
    456         else:
    457             terms = self.args

/opt/anaconda3/lib/python3.9/site-packages/sympy/core/operations.py in <listcomp>(.0)
    453     def doit(self, **hints):
    454         if hints.get('deep', True):
--> 455             terms = [term.doit(**hints) for term in self.args]
    456         else:
    457             terms = self.args

/opt/anaconda3/lib/python3.9/site-packages/sympy/core/operations.py in doit(self, **hints)
    453     def doit(self, **hints):
    454         if hints.get('deep', True):
--> 455             terms = [term.doit(**hints) for term in self.args]
    456         else:
    457             terms = self.args

/opt/anaconda3/lib/python3.9/site-packages/sympy/core/operations.py in <listcomp>(.0)
    453     def doit(self, **hints):
    454         if hints.get('deep', True):
--> 455             terms = [term.doit(**hints) for term in self.args]
    456         else:
    457             terms = self.args

/opt/anaconda3/lib/python3.9/site-packages/sympy/integrals/integrals.py in doit(self, **hints)
    594                         and not function.is_Poly and
    595                         (xab[1].has(oo, -oo) or xab[2].has(oo, -oo))):
--> 596                     ret = try_meijerg(function, xab)
    597                     if ret is not None:
    598                         function = ret

/opt/anaconda3/lib/python3.9/site-packages/sympy/integrals/integrals.py in try_meijerg(function, xab)
    564                         x, a, b = xab
    565                         try:
--> 566                             res = meijerint_definite(function, x, a, b)
    567                         except NotImplementedError:
    568                             _debug('NotImplementedError '

/opt/anaconda3/lib/python3.9/site-packages/sympy/integrals/meijerint.py in meijerint_definite(f, x, a, b)
   1835         innermost = _find_splitting_points(f, x)
   1836         _debug('  Sensible splitting points:', innermost)
-> 1837         for c in sorted(innermost, key=default_sort_key, reverse=True) + [S.Zero]:
   1838             _debug('  Trying to split at', c)
   1839             if not c.is_extended_real:

/opt/anaconda3/lib/python3.9/site-packages/sympy/core/numbers.py in __lt__(self, other)
   2262         if other.is_Integer:
   2263             return _sympify(self.p < other.p)
-> 2264         return Rational.__lt__(self, other)
   2265 
   2266     def __ge__(self, other):

/opt/anaconda3/lib/python3.9/site-packages/sympy/core/numbers.py in __lt__(self, other)
   1958         elif not isinstance(rv, tuple):
   1959             return rv
-> 1960         return Expr.__lt__(*rv)
   1961 
   1962     def __le__(self, other):

/opt/anaconda3/lib/python3.9/site-packages/sympy/core/decorators.py in _func(self, other)
    234             if not isinstance(other, expectedcls):
    235                 return retval
--> 236             return func(self, other)
    237 
    238         return _func

/opt/anaconda3/lib/python3.9/site-packages/sympy/core/expr.py in __lt__(self, other)
    374     def __lt__(self, other):
    375         from .relational import StrictLessThan
--> 376         return StrictLessThan(self, other)
    377 
    378     def __trunc__(self):

/opt/anaconda3/lib/python3.9/site-packages/sympy/core/relational.py in __new__(cls, lhs, rhs, **options)
    834                     raise TypeError("Invalid comparison of non-real %s" % me)
    835                 if me is S.NaN:
--> 836                     raise TypeError("Invalid NaN comparison")
    837             # First we invoke the appropriate inequality method of `lhs`
    838             # (e.g., `lhs.__lt__`).  That method will try to reduce to

TypeError: Invalid NaN comparison
```
