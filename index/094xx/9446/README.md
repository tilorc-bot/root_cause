# 9446: dsolve TypeError: doit() got an unexpected keyword argument 'manual'

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9446](https://github.com/sympy/sympy/issues/9446) |
| **State** | open |
| **Labels** | `solvers.dsolve` |
| **Opened** | 2015-05-31 |
| **Updated** | 2021-07-27 |

## Body

It appears there is a regression in `dsolve`. I see the following under `0.7.6` and the current `master`:

`````` python
In [1]: import sympy

In [2]: f = sympy.Function('f')

In [3]: x = sympy.Symbol('x')

In [4]: sympy.dsolve(sympy.Eq(f(2 * x), sympy.sin(sympy.Derivative(f(x)))), f(x))
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
<ipython-input-4-b63e9ece1683> in <module>()
----> 1 sympy.dsolve(sympy.Eq(f(2 * x), sympy.sin(sympy.Derivative(f(x)))), f(x))

/usr/lib/python2.7/site-packages/sympy-0.7.6-py2.7.egg/sympy/solvers/ode.pyc in dsolve(eq, func, hint, simplify, ics, xi, eta, x0, n, **kwargs)
    652             # The key 'hint' stores the hint needed to be solved for.
    653             hint = hints['hint']
--> 654             return _helper_simplify(eq, hint, hints, simplify)
    655 
    656 def _helper_simplify(eq, hint, match, simplify=True, **kwargs):

/usr/lib/python2.7/site-packages/sympy-0.7.6-py2.7.egg/sympy/solvers/ode.pyc in _helper_simplify(eq, hint, match, simplify, **kwargs)
    674         # attempt to solve for func, and apply any other hint specific
    675         # simplifications
--> 676         sols = solvefunc(eq, func, order, match)
    677         free = eq.free_symbols
    678         cons = lambda s: s.free_symbols.difference(free)

/usr/lib/python2.7/site-packages/sympy-0.7.6-py2.7.egg/sympy/solvers/ode.pyc in ode_lie_group(eq, func, order, match)
   5373                         if sep:
   5374                             # Trying to separate, r and s coordinates
-> 5375                             deq = integrate((1/sep[s]), s) + C1 - integrate(sep['coeff']*sep[r], r)
   5376                             # Substituting and reverting back to original coordinates
   5377                             deq = deq.subs([(r, rcoord), (s, scoord)])

/usr/lib/python2.7/site-packages/sympy-0.7.6-py2.7.egg/sympy/utilities/decorator.pyc in threaded_func(expr, *args, **kwargs)
     33                                       func(expr.rhs, *args, **kwargs))
     34             else:
---> 35                 return func(expr, *args, **kwargs)
     36 
     37     return threaded_func

/usr/lib/python2.7/site-packages/sympy-0.7.6-py2.7.egg/sympy/integrals/integrals.pyc in integrate(*args, **kwargs)
   1230     if isinstance(integral, Integral):
   1231         return integral.doit(deep=False, meijerg=meijerg, conds=conds,
-> 1232                              risch=risch, manual=manual)
   1233     else:
   1234         return integral

/usr/lib/python2.7/site-packages/sympy-0.7.6-py2.7.egg/sympy/integrals/integrals.pyc in doit(self, **hints)
    485                     function, xab[0],
    486                     meijerg=meijerg1, risch=risch, manual=manual,
--> 487                     conds=conds)
    488                 if antideriv is None and meijerg1 is True:
    489                     ret = try_meijerg(function, xab)

/usr/lib/python2.7/site-packages/sympy-0.7.6-py2.7.egg/sympy/integrals/integrals.pyc in _eval_integral(self, f, x, meijerg, risch, manual, conds)
    892                             result = result.func(*[
    893                                 arg.doit(manual=False) if arg.has(Integral) else arg
--> 894                                 for arg in result.args
    895                             ]).expand(multinomial=False,
    896                                       log=False,

/usr/lib/python2.7/site-packages/sympy-0.7.6-py2.7.egg/sympy/core/basic.pyc in doit(self, **hints)
   1505         if hints.get('deep', True):
   1506             terms = [ term.doit(**hints) if isinstance(term, Basic) else term
-> 1507                                          for term in self.args ]
   1508             return self.func(*terms)
   1509         else:

/usr/lib/python2.7/site-packages/sympy-0.7.6-py2.7.egg/sympy/integrals/integrals.pyc in doit(self, **hints)
    399         function = self.function
    400         if deep:
--> 401             function = function.doit(**hints)
    402         if function.is_zero:
    403             return S.Zero

/usr/lib/python2.7/site-packages/sympy-0.7.6-py2.7.egg/sympy/core/basic.pyc in doit(self, **hints)
   1505         if hints.get('deep', True):
   1506             terms = [ term.doit(**hints) if isinstance(term, Basic) else term
-> 1507                                          for term in self.args ]
   1508             return self.func(*terms)
   1509         else:

TypeError: doit() got an unexpected keyword argument 'manual'```
``````

