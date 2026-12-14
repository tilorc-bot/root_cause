# 19469: integration: "Invalid NaN comparison" exception

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19469](https://github.com/sympy/sympy/issues/19469) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2020-06-01 |
| **Updated** | 2020-06-01 |

## Body

The backtrace below results from the following code:

```
from sympy import *
from sympy.stats import *

x, y = symbols('x y')
X, Y = Normal('X', 0, x), Normal('Y', 0, y)
covariance(X, Y)
```

This is on Python 3.7.6 through Anaconda on macOS Catalina 10.15.4, verified on the current master branch of sympy/sympy as of this filing. I took a look through the stack trace, but my limited understand of symbolic math makes it hard for me to distinguish craziness from correct operation.

But some comments:

This bug seems to have something to do with static state. If you repeat the calculation, it works the second time instead of raising an exception.

I don't think the statistics package has anything to do with it. The issue appears to be somewhere in the guts of the integration code. You can reproduce the same problem by directly evaluating

![Screen Shot 2020-05-31 at 4 44 50 PM](https://user-images.githubusercontent.com/443181/83365604-261e6180-a35e-11ea-8af9-5c81e2b5ba36.png)

That is, `Integral(sqrt(2)*exp(-Y**2/(2*y**2))*Integral(sqrt(2)*X*Y*exp(-X**2/(2*x**2))/(2*sqrt(pi)*x), (X, -oo, oo))/(2*sqrt(pi)*y), (Y, -oo, oo))`. (Here, you must define X and Y as generic symbols, not distributions as above.)

The bug does not occur if x and y are flagged as real. The actual answer if they are potentially complex is piecewise. (It may well be invalid to have a complex or negative standard deviation for a probability distribution. Nevertheless, the derived integral is still well-formed and shouldn't cause the system to crash.)

The backtrace goes through integral_steps() in manualintegrate.py, which seems peculiar. As far as I know, I am not doing anything to request "demo integration".

Possibly, the part where things go off the rails is in the frame immediately preceding integral_steps(), substitution_rule() in manualintegrate.py. In the expression

![Screen Shot 2020-05-31 at 4 55 37 PM](https://user-images.githubusercontent.com/443181/83365789-a85b5580-a35f-11ea-897e-f40dcd574ac2.png),

zero is substituted for x to produce

![Screen Shot 2020-05-31 at 4 55 48 PM](https://user-images.githubusercontent.com/443181/83365800-b7da9e80-a35f-11ea-97ab-a407ea3d6351.png)

Is that even a defined value?

Traceback:

```
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
<ipython-input-1-aae1d730ba2e> in <module>
      4 x, y = symbols('x y')
      5 X, Y = Normal('X', 0, x), Normal('Y', 0, y)
----> 6 covariance(X, Y)

/usr/local/anaconda3/lib/python3.7/site-packages/sympy/stats/rv_interface.py in covariance(X, Y, condition, **kwargs)
    149         (X - expectation(X, condition, **kwargs)) *
    150         (Y - expectation(Y, condition, **kwargs)),
--> 151         condition, **kwargs)
    152 
    153 

/usr/local/anaconda3/lib/python3.7/site-packages/sympy/stats/rv.py in expectation(expr, condition, numsamples, evaluate, **kwargs)
    724 
    725     # Otherwise case is simple, pass work off to the ProbabilitySpace
--> 726     result = pspace(expr).compute_expectation(expr, evaluate=evaluate, **kwargs)
    727     if evaluate and hasattr(result, 'doit'):
    728         return result.doit(**kwargs)

/usr/local/anaconda3/lib/python3.7/site-packages/sympy/stats/rv.py in compute_expectation(self, expr, rvs, evaluate, **kwargs)
    375             expr = space.compute_expectation(expr, rvs & space.values, evaluate=False, **kwargs)
    376         if evaluate and hasattr(expr, 'doit'):
--> 377             return expr.doit(**kwargs)
    378         return expr
    379 

/usr/local/anaconda3/lib/python3.7/site-packages/sympy/integrals/integrals.py in doit(self, **hints)
    514                 else:
    515                     antideriv = self._eval_integral(
--> 516                         function, xab[0], **eval_kwargs)
    517             else:
    518                 # There are a number of tradeoffs in using the

/usr/local/anaconda3/lib/python3.7/site-packages/sympy/integrals/integrals.py in _eval_integral(self, f, x, meijerg, risch, manual, heurisch, conds)
    890         # Piecewise antiderivatives need to call special integrate.
    891         if isinstance(f, Piecewise):
--> 892             return f.piecewise_integrate(x, **eval_kwargs)
    893 
    894         # let's cut it short if `f` does not depend on `x`; if

/usr/local/anaconda3/lib/python3.7/site-packages/sympy/functions/elementary/piecewise.py in piecewise_integrate(self, x, **kwargs)
    374         """
    375         from sympy.integrals import integrate
--> 376         return self.func(*[(integrate(e, x, **kwargs), c) for e, c in self.args])
    377 
    378     def _handle_irel(self, x, handler):

/usr/local/anaconda3/lib/python3.7/site-packages/sympy/functions/elementary/piecewise.py in <listcomp>(.0)
    374         """
    375         from sympy.integrals import integrate
--> 376         return self.func(*[(integrate(e, x, **kwargs), c) for e, c in self.args])
    377 
    378     def _handle_irel(self, x, handler):

/usr/local/anaconda3/lib/python3.7/site-packages/sympy/integrals/integrals.py in integrate(*args, **kwargs)
   1520 
   1521     if isinstance(integral, Integral):
-> 1522         return integral.doit(**doit_flags)
   1523     else:
   1524         new_args = [a.doit(**doit_flags) if isinstance(a, Integral) else a

/usr/local/anaconda3/lib/python3.7/site-packages/sympy/integrals/integrals.py in doit(self, **hints)
    574                 else:
    575                     antideriv = self._eval_integral(
--> 576                         function, xab[0], **eval_kwargs)
    577                     if antideriv is None and meijerg is True:
    578                         ret = try_meijerg(function, xab)

/usr/local/anaconda3/lib/python3.7/site-packages/sympy/integrals/integrals.py in _eval_integral(self, f, x, meijerg, risch, manual, heurisch, conds)
   1054             if h is None and manual is not False:
   1055                 try:
-> 1056                     result = manualintegrate(g, x)
   1057                     if result is not None and not isinstance(result, Integral):
   1058                         if result.has(Integral) and not manual:

/usr/local/anaconda3/lib/python3.7/site-packages/sympy/integrals/manualintegrate.py in manualintegrate(f, var)
   1644     sympy.integrals.integrals.Integral
   1645     """
-> 1646     result = _manualintegrate(integral_steps(f, var))
   1647     # Clear the cache of u-parts
   1648     _parts_u_cache.clear()

/usr/local/anaconda3/lib/python3.7/site-packages/sympy/integrals/manualintegrate.py in integral_steps(integrand, symbol, **options)
   1321             null_safe(trig_substitution_rule)
   1322         ),
-> 1323         fallback_rule)(integral)
   1324     del _integral_cache[cachekey]
   1325     return result

/usr/local/anaconda3/lib/python3.7/site-packages/sympy/strategies/core.py in do_one_rl(expr)
     83     def do_one_rl(expr):
     84         for rl in rules:
---> 85             result = rl(expr)
     86             if result != expr:
     87                 return result

/usr/local/anaconda3/lib/python3.7/site-packages/sympy/strategies/core.py in do_one_rl(expr)
     83     def do_one_rl(expr):
     84         for rl in rules:
---> 85             result = rl(expr)
     86             if result != expr:
     87                 return result

/usr/local/anaconda3/lib/python3.7/site-packages/sympy/strategies/core.py in null_safe_rl(expr)
     63     """ Return original expr if rule returns None """
     64     def null_safe_rl(expr):
---> 65         result = rule(expr)
     66         if result is None:
     67             return expr

/usr/local/anaconda3/lib/python3.7/site-packages/sympy/integrals/manualintegrate.py in _alternatives(integral)
    314             debug("Rule {}: {}".format(count, rule))
    315 
--> 316             result = rule(integral)
    317             if (result and not isinstance(result, DontKnowRule) and
    318                 result != integral and result not in alts):

/usr/local/anaconda3/lib/python3.7/site-packages/sympy/integrals/manualintegrate.py in substitution_rule(integral)
   1114                     for expr in could_be_zero:
   1115                         if not fuzzy_not(expr.is_zero):
-> 1116                             substep = integral_steps(manual_subs(integrand, expr, 0), symbol)
   1117 
   1118                             if substep:

/usr/local/anaconda3/lib/python3.7/site-packages/sympy/integrals/manualintegrate.py in integral_steps(integrand, symbol, **options)
   1321             null_safe(trig_substitution_rule)
   1322         ),
-> 1323         fallback_rule)(integral)
   1324     del _integral_cache[cachekey]
   1325     return result

/usr/local/anaconda3/lib/python3.7/site-packages/sympy/strategies/core.py in do_one_rl(expr)
     83     def do_one_rl(expr):
     84         for rl in rules:
---> 85             result = rl(expr)
     86             if result != expr:
     87                 return result

/usr/local/anaconda3/lib/python3.7/site-packages/sympy/strategies/core.py in do_one_rl(expr)
     83     def do_one_rl(expr):
     84         for rl in rules:
---> 85             result = rl(expr)
     86             if result != expr:
     87                 return result

/usr/local/anaconda3/lib/python3.7/site-packages/sympy/strategies/core.py in null_safe_rl(expr)
     63     """ Return original expr if rule returns None """
     64     def null_safe_rl(expr):
---> 65         result = rule(expr)
     66         if result is None:
     67             return expr

/usr/local/anaconda3/lib/python3.7/site-packages/sympy/integrals/manualintegrate.py in _alternatives(integral)
    314             debug("Rule {}: {}".format(count, rule))
    315 
--> 316             result = rule(integral)
    317             if (result and not isinstance(result, DontKnowRule) and
    318                 result != integral and result not in alts):

/usr/local/anaconda3/lib/python3.7/site-packages/sympy/integrals/manualintegrate.py in substitution_rule(integral)
   1098                 continue
   1099 
-> 1100             if sympy.simplify(c - 1) != 0:
   1101                 _, denom = c.as_numer_denom()
   1102                 if subrule:

/usr/local/anaconda3/lib/python3.7/site-packages/sympy/simplify/simplify.py in simplify(expr, ratio, measure, rational, inverse, doit, **kwargs)
    715         expr = nfloat(expr, exponent=False)
    716 
--> 717     return done(expr)
    718 
    719 

/usr/local/anaconda3/lib/python3.7/site-packages/sympy/simplify/simplify.py in done(e)
    539 
    540     def done(e):
--> 541         rv = e.doit() if doit else e
    542         return shorter(rv, collect_abs(rv))
    543 

/usr/local/anaconda3/lib/python3.7/site-packages/sympy/core/basic.py in doit(self, **hints)
   1689         if hints.get('deep', True):
   1690             terms = [term.doit(**hints) if isinstance(term, Basic) else term
-> 1691                                          for term in self.args]
   1692             return self.func(*terms)
   1693         else:

/usr/local/anaconda3/lib/python3.7/site-packages/sympy/core/basic.py in <listcomp>(.0)
   1689         if hints.get('deep', True):
   1690             terms = [term.doit(**hints) if isinstance(term, Basic) else term
-> 1691                                          for term in self.args]
   1692             return self.func(*terms)
   1693         else:

/usr/local/anaconda3/lib/python3.7/site-packages/sympy/core/basic.py in doit(self, **hints)
   1689         if hints.get('deep', True):
   1690             terms = [term.doit(**hints) if isinstance(term, Basic) else term
-> 1691                                          for term in self.args]
   1692             return self.func(*terms)
   1693         else:

/usr/local/anaconda3/lib/python3.7/site-packages/sympy/core/basic.py in <listcomp>(.0)
   1689         if hints.get('deep', True):
   1690             terms = [term.doit(**hints) if isinstance(term, Basic) else term
-> 1691                                          for term in self.args]
   1692             return self.func(*terms)
   1693         else:

/usr/local/anaconda3/lib/python3.7/site-packages/sympy/integrals/integrals.py in doit(self, **hints)
    557                         and not function.is_Poly and
    558                         (xab[1].has(oo, -oo) or xab[2].has(oo, -oo))):
--> 559                     ret = try_meijerg(function, xab)
    560                     if ret is not None:
    561                         function = ret

/usr/local/anaconda3/lib/python3.7/site-packages/sympy/integrals/integrals.py in try_meijerg(function, xab)
    529                         x, a, b = xab
    530                         try:
--> 531                             res = meijerint_definite(function, x, a, b)
    532                         except NotImplementedError:
    533                             from sympy.integrals.meijerint import _debug

/usr/local/anaconda3/lib/python3.7/site-packages/sympy/integrals/meijerint.py in meijerint_definite(f, x, a, b)
   1788         innermost = _find_splitting_points(f, x)
   1789         _debug('  Sensible splitting points:', innermost)
-> 1790         for c in sorted(innermost, key=default_sort_key, reverse=True) + [S.Zero]:
   1791             _debug('  Trying to split at', c)
   1792             if not c.is_extended_real:

/usr/local/anaconda3/lib/python3.7/site-packages/sympy/core/numbers.py in __lt__(self, other)
   2267         if other.is_Integer:
   2268             return _sympify(self.p < other.p)
-> 2269         return Rational.__lt__(self, other)
   2270 
   2271     def __ge__(self, other):

/usr/local/anaconda3/lib/python3.7/site-packages/sympy/core/numbers.py in __lt__(self, other)
   1957         elif not type(rv) is tuple:
   1958             return rv
-> 1959         return Expr.__lt__(*rv)
   1960 
   1961     def __le__(self, other):

/usr/local/anaconda3/lib/python3.7/site-packages/sympy/core/expr.py in __lt__(self, other)
    397     def __lt__(self, other):
    398         from sympy import StrictLessThan
--> 399         return self._cmp(other, "<", StrictLessThan)
    400 
    401     def __trunc__(self):

/usr/local/anaconda3/lib/python3.7/site-packages/sympy/core/expr.py in _cmp(self, other, op, cls)
    340                 raise TypeError("Invalid comparison of non-real %s" % me)
    341             if me is S.NaN:
--> 342                 raise TypeError("Invalid NaN comparison")
    343 
    344         n2 = _n2(self, other)

TypeError: Invalid NaN comparison
```
