# 19575: Meijerint fails with float input

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19575](https://github.com/sympy/sympy/issues/19575) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2020-06-17 |
| **Updated** | 2020-06-18 |

## Body

From stackoverflow:
https://stackoverflow.com/questions/62427258/sympy-typeerror-cannot-interpret-float-object-as-integer/62427652#62427652

```julia
In [63]: Integral(0.0625*x**3.0*exp(-x/2), (x, 0, Rn))                                                                                                        
Out[63]: 
Rn                    
⌠                     
⎮               -x    
⎮               ───   
⎮          3.0   2    
⎮  0.0625⋅x   ⋅ℯ    dx
⌡                     
0                     

In [64]: Integral(0.0625*x**3.0*exp(-x/2), (x, 0, Rn)).doit()                                                                                                 
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
<ipython-input-64-af398b95e17a> in <module>
----> 1 Integral(0.0625*x**3.0*exp(-x/2), (x, 0, Rn)).doit()

~/current/sympy/sympy/sympy/integrals/integrals.py in doit(self, **hints)
    591                     antideriv = None
    592                 else:
--> 593                     antideriv = self._eval_integral(
    594                         function, xab[0], **eval_kwargs)
    595                     if antideriv is None and meijerg is True:

~/current/sympy/sympy/sympy/integrals/integrals.py in _eval_integral(self, f, x, meijerg, risch, manual, heurisch, conds)
   1067                 # rewrite using G functions
   1068                 try:
-> 1069                     h = meijerint_indefinite(g, x)
   1070                 except NotImplementedError:
   1071                     from sympy.integrals.meijerint import _debug

~/current/sympy/sympy/sympy/integrals/meijerint.py in meijerint_indefinite(f, x)
   1619     results = []
   1620     for a in sorted(_find_splitting_points(f, x) | {S.Zero}, key=default_sort_key):
-> 1621         res = _meijerint_indefinite_1(f.subs(x, x + a), x)
   1622         if not res:
   1623             continue

~/current/sympy/sympy/sympy/integrals/meijerint.py in _meijerint_indefinite_1(f, x)
   1685         else:
   1686             place = None
-> 1687         r = hyperexpand(r.subs(t, a*x**b), place=place)
   1688 
   1689         # now substitute back

~/current/sympy/sympy/sympy/simplify/hyperexpand.py in hyperexpand(f, allow_hyper, rewrite, place)
   2489         if not r.has(nan, zoo, oo, -oo):
   2490             return r
-> 2491     return f.replace(hyper, do_replace).replace(meijerg, do_meijer)

~/current/sympy/sympy/sympy/core/basic.py in replace(self, query, value, map, simultaneous, exact)
   1519             return expr
   1520 
-> 1521         rv = walk(self, rec_replace)
   1522         return (rv, mapping) if map else rv
   1523 

~/current/sympy/sympy/sympy/core/basic.py in walk(rv, F)
   1503                                 if rv == e and e != newargs[i]:
   1504                                     return rv
-> 1505                 rv = F(rv)
   1506             return rv
   1507 

~/current/sympy/sympy/sympy/core/basic.py in rec_replace(expr)
   1512             result = _query(expr)
   1513             if result or result == {}:
-> 1514                 v = _value(expr, result)
   1515                 if v is not None and v != expr:
   1516                     if map:

~/current/sympy/sympy/sympy/core/basic.py in <lambda>(expr, result)
   1441                 _value = lambda expr, result: value(*expr.args)
   1442             elif callable(value):
-> 1443                 _value = lambda expr, result: value(*expr.args)
   1444             else:
   1445                 raise TypeError(

~/current/sympy/sympy/sympy/simplify/hyperexpand.py in do_meijer(ap, bq, z)
   2485 
   2486     def do_meijer(ap, bq, z):
-> 2487         r = _meijergexpand(G_Function(ap[0], ap[1], bq[0], bq[1]), z,
   2488                    allow_hyper, rewrite=rewrite, place=place)
   2489         if not r.has(nan, zoo, oo, -oo):

~/current/sympy/sympy/sympy/simplify/hyperexpand.py in _meijergexpand(func, z0, allow_hyper, rewrite, place)
   2363 
   2364     t = Dummy('t')
-> 2365     slater1, cond1 = do_slater(func.an, func.bm, func.ap, func.bq, z, z0)
   2366 
   2367     def tr(l):

~/current/sympy/sympy/sympy/simplify/hyperexpand.py in do_slater(an, bm, ap, bq, z, zfinal)
   2296                 #      t*k ... we are using polar numbers for consistency!
   2297                 premult = (t/k)**bh
-> 2298                 hyp = _hyperexpand(Hyper_Function(nap, nbq), harg, ops,
   2299                                    t, premult, bh, rewrite=None)
   2300                 res += fac * hyp

~/current/sympy/sympy/sympy/simplify/hyperexpand.py in _hyperexpand(func, z, ops0, z0, premult, prem, rewrite)
   2017     # Try to recognise a shifted sum.
   2018     p = S.Zero
-> 2019     res = try_shifted_sum(func, z0)
   2020     if res is not None:
   2021         func, nops, p = res

~/current/sympy/sympy/sympy/simplify/hyperexpand.py in try_shifted_sum(func, z)
   1671 
   1672     ops = []
-> 1673     for n in range(r - 1):
   1674         ops.append(ShiftA(n + 1))
   1675     ops.reverse()

~/current/sympy/sympy/sympy/simplify/hyperexpand.py in try_shifted_sum(func, z)
   1671 
   1672     ops = []
-> 1673     for n in range(r - 1):
   1674         ops.append(ShiftA(n + 1))
   1675     ops.reverse()

TypeError: 'Float' object cannot be interpreted as an integer
```
