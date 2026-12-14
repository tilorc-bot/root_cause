# 10681: TypeError: 'Float' object cannot be interpreted as an integer from integrate(r**2*(R**2-r**2)**0.5, r)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10681](https://github.com/sympy/sympy/issues/10681) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2016-02-24 |
| **Updated** | 2016-03-01 |

## Body

```
In [37]: integrate(r**2*(R**2-r**2)**0.5, r)
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
<ipython-input-37-4d17d87a9ef1> in <module>()
----> 1 integrate(r**2*(R**2-r**2)**0.5, r)

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/integrals/integrals.py in integrate(*args, **kwargs)
   1278     if isinstance(integral, Integral):
   1279         return integral.doit(deep=False, meijerg=meijerg, conds=conds,
-> 1280                              risch=risch, manual=manual)
   1281     else:
   1282         return integral

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/integrals/integrals.py in doit(self, **hints)
    484                     function, xab[0],
    485                     meijerg=meijerg1, risch=risch, manual=manual,
--> 486                     conds=conds)
    487                 if antideriv is None and meijerg1 is True:
    488                     ret = try_meijerg(function, xab)

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/integrals/integrals.py in _eval_integral(self, f, x, meijerg, risch, manual, conds)
    899                 # rewrite using G functions
    900                 try:
--> 901                     h = meijerint_indefinite(g, x)
    902                 except NotImplementedError:
    903                     from sympy.integrals.meijerint import _debug

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/integrals/meijerint.py in meijerint_indefinite(f, x)
   1607     results = []
   1608     for a in sorted(_find_splitting_points(f, x) | set([S(0)]), key=default_sort_key):
-> 1609         res = _meijerint_indefinite_1(f.subs(x, x + a), x)
   1610         if not res:
   1611             continue

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/integrals/meijerint.py in _meijerint_indefinite_1(f, x)
   1667             r = meijerg(
   1668                 tr(g.an) + [1], tr(g.aother), tr(g.bm), tr(g.bother) + [0], t)
-> 1669         r = hyperexpand(r.subs(t, a*x**b))
   1670
   1671         # now substitute back

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/simplify/hyperexpand.py in hyperexpand(f, allow_hyper, rewrite)
   2453         if not r.has(nan, zoo, oo, -oo):
   2454             return r
-> 2455     return f.replace(hyper, do_replace).replace(meijerg, do_meijer)

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/basic.py in replace(self, query, value, map, simultaneous, exact)
   1370             return expr
   1371
-> 1372         rv = bottom_up(self, rec_replace, atoms=True)
   1373
   1374         # restore original expressions for Dummy symbols

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/simplify/simplify.py in bottom_up(rv, F, atoms, nonbasic)
    928             if args != rv.args:
    929                 rv = rv.func(*args)
--> 930             rv = F(rv)
    931         elif atoms:
    932             rv = F(rv)

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/basic.py in rec_replace(expr)
   1355             result = _query(expr)
   1356             if result or result == {}:
-> 1357                 new = _value(expr, result)
   1358                 if new is not None and new != expr:
   1359                     mapping[expr] = new

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/basic.py in <lambda>(expr, result)
   1298                 _value = lambda expr, result: value(*expr.args)
   1299             elif callable(value):
-> 1300                 _value = lambda expr, result: value(*expr.args)
   1301             else:
   1302                 raise TypeError(

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/simplify/hyperexpand.py in do_meijer(ap, bq, z)
   2450     def do_meijer(ap, bq, z):
   2451         r = _meijergexpand(G_Function(ap[0], ap[1], bq[0], bq[1]), z,
-> 2452                            allow_hyper, rewrite=rewrite)
   2453         if not r.has(nan, zoo, oo, -oo):
   2454             return r

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/simplify/hyperexpand.py in _meijergexpand(func, z0, allow_hyper, rewrite)
   2346         op._poly = Poly(op._poly.subs({z: 1/t, _x: -_x}), _x)
   2347     slater2, cond2 = do_slater(tr(func.bm), tr(func.an), tr(func.bq), tr(func.ap),
-> 2348                                t, 1/z0)
   2349
   2350     slater1 = powdenest(slater1.subs(z, z0), polar=True)

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/simplify/hyperexpand.py in do_slater(an, bm, ap, bq, z, zfinal)
   2305                 # XXX This speeds up some cases - is it a good idea?
   2306                 integrand = expand_func(integrand)
-> 2307                 for r in range(lu):
   2308                     resid = residue(integrand, s, b_ + r)
   2309                     resid = apply_operators(resid, ops, lambda f: z*f.diff(z))

TypeError: 'Float' object cannot be interpreted as an integer
```

See https://stackoverflow.com/questions/35548441/sympy-fails-wxmaxima-not/35611637#35611637. 

