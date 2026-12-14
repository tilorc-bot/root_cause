# 14431: integrate((x-t)**(-1/2)*t,(t,0,x)) raises ValueError

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14431](https://github.com/sympy/sympy/issues/14431) |
| **State** | open |
| **Labels** | `floats`, `integrals` |
| **Opened** | 2018-03-08 |
| **Updated** | 2020-03-28 |

## Body

I ran this in the current master branch and I got following `ValueError`

```
In [1]: integrate((x-t)**(-1/2)*t,(t,0,x))
---------------------------------------------------------------------------
ValueError                                Traceback (most recent call last)
<ipython-input-1-72a531799a51> in <module>()
----> 1 integrate((x-t)**(-1/2)*t,(t,0,x))

F:\Git\sympy\sympy\integrals\integrals.py in integrate(*args, **kwargs)
   1388     if isinstance(integral, Integral):
   1389         return integral.doit(deep=False, meijerg=meijerg, conds=conds,
-> 1390                              risch=risch, manual=manual)
   1391     else:
   1392         return integral

F:\Git\sympy\sympy\integrals\integrals.py in doit(self, **hints)
    528                 else:
    529                     antideriv = self._eval_integral(
--> 530                         function, xab[0], **eval_kwargs)
    531                     if antideriv is None and meijerg is True:
    532                         ret = try_meijerg(function, xab)

F:\Git\sympy\sympy\integrals\integrals.py in _eval_integral(self, f, x, meijerg, risch, manual, conds)
    989                 # rewrite using G functions
    990                 try:
--> 991                     h = meijerint_indefinite(g, x)
    992                 except NotImplementedError:
    993                     from sympy.integrals.meijerint import _debug

F:\Git\sympy\sympy\integrals\meijerint.py in meijerint_indefinite(f, x)
   1619     results = []
   1620     for a in sorted(_find_splitting_points(f, x) | {S(0)}, key=default_sort_key):
-> 1621         res = _meijerint_indefinite_1(f.subs(x, x + a), x)
   1622         if not res:
   1623             continue

F:\Git\sympy\sympy\integrals\meijerint.py in _meijerint_indefinite_1(f, x)
   1684         if b < 0 or f.subs(x, 0).has(nan, zoo):
   1685             place = None
-> 1686         r = hyperexpand(r.subs(t, a*x**b), place=place)
   1687
   1688         # now substitute back

F:\Git\sympy\sympy\simplify\hyperexpand.py in hyperexpand(f, allow_hyper, rewrite, place)
   2471         if not r.has(nan, zoo, oo, -oo):
   2472             return r
-> 2473     return f.replace(hyper, do_replace).replace(meijerg, do_meijer)

F:\Git\sympy\sympy\core\basic.py in replace(self, query, value, map, simultaneous, exact)
   1409             return expr
   1410
-> 1411         rv = bottom_up(self, rec_replace, atoms=True)
   1412
   1413         # restore original expressions for Dummy symbols

F:\Git\sympy\sympy\simplify\simplify.py in bottom_up(rv, F, atoms, nonbasic)
   1085             if args != rv.args:
   1086                 rv = rv.func(*args)
-> 1087             rv = F(rv)
   1088         elif atoms:
   1089             rv = F(rv)

F:\Git\sympy\sympy\core\basic.py in rec_replace(expr)
   1394             result = _query(expr)
   1395             if result or result == {}:
-> 1396                 new = _value(expr, result)
   1397                 if new is not None and new != expr:
   1398                     mapping[expr] = new

F:\Git\sympy\sympy\core\basic.py in <lambda>(expr, result)
   1337                 _value = lambda expr, result: value(*expr.args)
   1338             elif callable(value):
-> 1339                 _value = lambda expr, result: value(*expr.args)
   1340             else:
   1341                 raise TypeError(

F:\Git\sympy\sympy\simplify\hyperexpand.py in do_meijer(ap, bq, z)
   2468     def do_meijer(ap, bq, z):
   2469         r = _meijergexpand(G_Function(ap[0], ap[1], bq[0], bq[1]), z,
-> 2470                    allow_hyper, rewrite=rewrite, place=place)
   2471         if not r.has(nan, zoo, oo, -oo):
   2472             return r

F:\Git\sympy\sympy\simplify\hyperexpand.py in _meijergexpand(func, z0, allow_hyper, rewrite, place)
   2353         op._poly = Poly(op._poly.subs({z: 1/t, _x: -_x}), _x)
   2354     slater2, cond2 = do_slater(tr(func.bm), tr(func.an), tr(func.bq), tr(func.ap),
-> 2355                                t, 1/z0)
   2356
   2357     slater1 = powdenest(slater1.subs(z, z0), polar=True)

F:\Git\sympy\sympy\simplify\hyperexpand.py in do_slater(an, bm, ap, bq, z, zfinal)
   2279                 premult = (t/k)**bh
   2280                 hyp = _hyperexpand(Hyper_Function(nap, nbq), harg, ops,
-> 2281                                    t, premult, bh, rewrite=None)
   2282                 res += fac * hyp
   2283             else:

F:\Git\sympy\sympy\simplify\hyperexpand.py in _hyperexpand(func, z, ops0, z0, premult, prem, rewrite)
   2036
   2037     # We need to find the operators that convert formula into func.
-> 2038     ops += devise_plan(func, formula.func, z0)
   2039
   2040     # Now carry out the plan.

F:\Git\sympy\sympy\simplify\hyperexpand.py in devise_plan(target, origin, z)
   1613
   1614             if nbk[0] - namax <= 0 or bk[0] - amax <= 0:
-> 1615                 raise ValueError('Non-suitable parameters.')
   1616
   1617             if namax - amax > 0:

ValueError: Non-suitable parameters.
```
