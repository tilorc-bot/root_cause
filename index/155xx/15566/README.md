# 15566: Exception while evaluating an integral similar to expectation of normal distribution

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15566](https://github.com/sympy/sympy/issues/15566) |
| **State** | open |
| **Labels** | `integrals`, `integrals.manualintegrate` |
| **Opened** | 2018-11-29 |
| **Updated** | 2025-12-17 |

## Body

Previously (though now fixed) Sympy fails to evaluate the following integral:

![image](https://user-images.githubusercontent.com/1315874/49205755-0dc43400-f3c1-11e8-85a1-82f456b74a39.png)

<details><summary>CLICK ME TO SEE</summary>
<p>

This is almost exactly the expectation of normal distribution, with the exception that the integral is taken from `a` instead of `-∞`.

```
In [1]: import sympy as sp

In [2]: sp.init_session()
IPython console for SymPy 1.3 (Python 3.7.1-64-bit) (ground types: gmpy)

These commands were executed:
>>> from __future__ import division
>>> from sympy import *
>>> x, y, z, t = symbols('x y z t')
>>> k, m, n = symbols('k m n', integer=True)
>>> f, g, h = symbols('f g h', cls=Function)
>>> init_printing()

Documentation can be found at http://docs.sympy.org/1.3/

In [3]: a, m, s = sp.symbols('a m s', real=True); integrate((1 / sqrt(2 * pi * s**2)) * t * exp(-(t - m)**2 / (2 * s**2)), (t, a, sp.oo))
Out[3]: 
         ∞                
         ⌠                
      2  ⎮      2         
    -m   ⎮    -t    m⋅t   
    ──── ⎮    ────  ───   
       2 ⎮       2    2   
    2⋅s  ⎮    2⋅s    s    
√2⋅ℯ    ⋅⎮ t⋅ℯ    ⋅ℯ    dt
         ⌡                
         a                
──────────────────────────
         2⋅√π⋅│s│
```

Rearranging the terms (performing the substitution `t → t + m`) and obtaining the following integral

![image](https://user-images.githubusercontent.com/1315874/49205971-a65ab400-f3c1-11e8-926f-b78a36687b89.png)

I get this exception:

```
In [4]: a, m, s = sp.symbols('a m s', real=True); integrate((1 / sqrt(2 * pi * s**2)) * (t + m) * exp(-t**2 / (2 * s**2)), (t, a - m, sp.oo))
---------------------------------------------------------------------------
NotImplementedError                       Traceback (most recent call last)
/usr/lib/python3.7/site-packages/sympy/series/limits.py in doit(self, **hints)
    212         try:
--> 213             r = gruntz(e, z, z0, dir)
    214             if r is S.NaN:

/usr/lib/python3.7/site-packages/sympy/series/gruntz.py in gruntz(e, z, z0, dir)
    647     if z0 == oo:
--> 648         r = limitinf(e, z)
    649     elif z0 == -oo:

/usr/lib/python3.7/site-packages/sympy/core/cache.py in wrapper(*args, **kwargs)
     92                 try:
---> 93                     retval = cfunc(*args, **kwargs)
     94                 except TypeError:

/usr/lib/python3.7/site-packages/sympy/series/gruntz.py in limitinf(e, x)
    427         x = p
--> 428     c0, e0 = mrv_leadterm(e, x)
    429     sig = sign(e0, x)

/usr/lib/python3.7/site-packages/sympy/core/cache.py in wrapper(*args, **kwargs)
     92                 try:
---> 93                     retval = cfunc(*args, **kwargs)
     94                 except TypeError:

/usr/lib/python3.7/site-packages/sympy/series/gruntz.py in mrv_leadterm(e, x)
    511     w = Dummy("w", real=True, positive=True, finite=True)
--> 512     f, logw = rewrite(exps, Omega, x, w)
    513     series = calculate_series(f, w, logx=logw)

/usr/lib/python3.7/site-packages/sympy/series/gruntz.py in rewrite(e, Omega, x, wsym)
    583         if sig != 1 and sig != -1:
--> 584             raise NotImplementedError('Result depends on the sign of %s' % sig)
    585     if sig == 1:

NotImplementedError: Result depends on the sign of -sign(s**(-2))

During handling of the above exception, another exception occurred:

KeyError                                  Traceback (most recent call last)
/usr/lib/python3.7/site-packages/sympy/core/assumptions.py in getit(self)
    243         try:
--> 244             return self._assumptions[fact]
    245         except KeyError:

KeyError: 'zero'

During handling of the above exception, another exception occurred:

KeyError                                  Traceback (most recent call last)
/usr/lib/python3.7/site-packages/sympy/core/assumptions.py in getit(self)
    243         try:
--> 244             return self._assumptions[fact]
    245         except KeyError:

KeyError: 'integer'

During handling of the above exception, another exception occurred:

KeyError                                  Traceback (most recent call last)
/usr/lib/python3.7/site-packages/sympy/core/assumptions.py in getit(self)
    243         try:
--> 244             return self._assumptions[fact]
    245         except KeyError:

KeyError: 'rational'

During handling of the above exception, another exception occurred:

KeyError                                  Traceback (most recent call last)
/usr/lib/python3.7/site-packages/sympy/core/assumptions.py in getit(self)
    243         try:
--> 244             return self._assumptions[fact]
    245         except KeyError:

KeyError: 'rational'

During handling of the above exception, another exception occurred:

KeyError                                  Traceback (most recent call last)
/usr/lib/python3.7/site-packages/sympy/core/assumptions.py in getit(self)
    243         try:
--> 244             return self._assumptions[fact]
    245         except KeyError:

KeyError: 'zero'

During handling of the above exception, another exception occurred:

KeyError                                  Traceback (most recent call last)
/usr/lib/python3.7/site-packages/sympy/core/assumptions.py in getit(self)
    243         try:
--> 244             return self._assumptions[fact]
    245         except KeyError:

KeyError: 'zero'

During handling of the above exception, another exception occurred:

RecursionError                            Traceback (most recent call last)
<ipython-input-8-75a3c2e8653c> in <module>()
----> 1 a, m, s = sp.symbols('a m s', real=True); integrate((1 / sqrt(2 * pi * s**2)) * (t + m) * exp(-t**2 / (2 * s**2)), (t, a - m, sp.oo))

/usr/lib/python3.7/site-packages/sympy/integrals/integrals.py in integrate(*args, **kwargs)
   1463     if isinstance(integral, Integral):
   1464         return integral.doit(deep=False, meijerg=meijerg, conds=conds,
-> 1465                              risch=risch, manual=manual)
   1466     else:
   1467         return integral

/usr/lib/python3.7/site-packages/sympy/integrals/integrals.py in doit(self, **hints)
    630                                        for f in integrals])
    631                         try:
--> 632                             evalued = Add(*others)._eval_interval(x, a, b)
    633                             evalued_pw = piecewise_fold(Add(*piecewises))._eval_interval(x, a, b)
    634                             function = uneval + evalued + evalued_pw

/usr/lib/python3.7/site-packages/sympy/core/expr.py in _eval_interval(self, x, a, b)
    854             if B.has(S.NaN, S.Infinity, S.NegativeInfinity, S.ComplexInfinity, AccumBounds):
    855                 if (a < b) != False:
--> 856                     B = limit(self, x, b,"-")
    857                 else:
    858                     B = limit(self, x, b,"+")

/usr/lib/python3.7/site-packages/sympy/series/limits.py in limit(e, z, z0, dir)
     66                     % (llim, rlim))
     67     else:
---> 68         return Limit(e, z, z0, dir).doit(deep=False)
     69 
     70 

/usr/lib/python3.7/site-packages/sympy/series/limits.py in doit(self, **hints)
    222             if hints.get('sequence', True) and z0 is S.Infinity:
    223                 trials = hints.get('trials', 5)
--> 224                 r = limit_seq(e, z, trials)
    225                 if r is None:
    226                     raise NotImplementedError()

/usr/lib/python3.7/site-packages/sympy/series/limitseq.py in limit_seq(expr, n, trials)
    215                 return L1
    216     else:
--> 217         return _limit_seq(expr.xreplace({n: n_}), n_, trials)

/usr/lib/python3.7/site-packages/sympy/series/limitseq.py in _limit_seq(expr, n, trials)
    134         num, den = expr.as_numer_denom()
    135 
--> 136         num = dominant(num, n)
    137         if num is None:
    138             return None

/usr/lib/python3.7/site-packages/sympy/series/limitseq.py in dominant(expr, n)
     88     for t in terms[:-1]:
     89         e = (term0 / t).gammasimp()
---> 90         l = limit_seq(e, n)
     91         if l is S.Zero:
     92             term0 = t

/usr/lib/python3.7/site-packages/sympy/series/limitseq.py in limit_seq(expr, n, trials)
    215                 return L1
    216     else:
--> 217         return _limit_seq(expr.xreplace({n: n_}), n_, trials)

/usr/lib/python3.7/site-packages/sympy/series/limitseq.py in _limit_seq(expr, n, trials)
    134         num, den = expr.as_numer_denom()
    135 
--> 136         num = dominant(num, n)
    137         if num is None:
    138             return None

/usr/lib/python3.7/site-packages/sympy/series/limitseq.py in dominant(expr, n)
     88     for t in terms[:-1]:
     89         e = (term0 / t).gammasimp()
---> 90         l = limit_seq(e, n)
     91         if l is S.Zero:
     92             term0 = t

/usr/lib/python3.7/site-packages/sympy/series/limitseq.py in limit_seq(expr, n, trials)
    215                 return L1
    216     else:
--> 217         return _limit_seq(expr.xreplace({n: n_}), n_, trials)

/usr/lib/python3.7/site-packages/sympy/series/limitseq.py in _limit_seq(expr, n, trials)
    134         num, den = expr.as_numer_denom()
    135 
--> 136         num = dominant(num, n)
    137         if num is None:
    138             return None

/usr/lib/python3.7/site-packages/sympy/series/limitseq.py in dominant(expr, n)
     88     for t in terms[:-1]:
     89         e = (term0 / t).gammasimp()
---> 90         l = limit_seq(e, n)
     91         if l is S.Zero:
     92             term0 = t

/usr/lib/python3.7/site-packages/sympy/series/limitseq.py in limit_seq(expr, n, trials)
    215                 return L1
    216     else:
--> 217         return _limit_seq(expr.xreplace({n: n_}), n_, trials)

/usr/lib/python3.7/site-packages/sympy/series/limitseq.py in _limit_seq(expr, n, trials)
    134         num, den = expr.as_numer_denom()
    135 
--> 136         num = dominant(num, n)
    137         if num is None:
    138             return None

/usr/lib/python3.7/site-packages/sympy/series/limitseq.py in dominant(expr, n)
     88     for t in terms[:-1]:
     89         e = (term0 / t).gammasimp()
---> 90         l = limit_seq(e, n)
     91         if l is S.Zero:
     92             term0 = t

/usr/lib/python3.7/site-packages/sympy/series/limitseq.py in limit_seq(expr, n, trials)
    215                 return L1
    216     else:
--> 217         return _limit_seq(expr.xreplace({n: n_}), n_, trials)

/usr/lib/python3.7/site-packages/sympy/series/limitseq.py in _limit_seq(expr, n, trials)
    134         num, den = expr.as_numer_denom()
    135 
--> 136         num = dominant(num, n)
    137         if num is None:
    138             return None

/usr/lib/python3.7/site-packages/sympy/series/limitseq.py in dominant(expr, n)
     88     for t in terms[:-1]:
     89         e = (term0 / t).gammasimp()
---> 90         l = limit_seq(e, n)
     91         if l is S.Zero:
     92             term0 = t

/usr/lib/python3.7/site-packages/sympy/series/limitseq.py in limit_seq(expr, n, trials)
    215                 return L1
    216     else:
--> 217         return _limit_seq(expr.xreplace({n: n_}), n_, trials)

/usr/lib/python3.7/site-packages/sympy/series/limitseq.py in _limit_seq(expr, n, trials)
    134         num, den = expr.as_numer_denom()
    135 
--> 136         num = dominant(num, n)
    137         if num is None:
    138             return None

/usr/lib/python3.7/site-packages/sympy/series/limitseq.py in dominant(expr, n)
     88     for t in terms[:-1]:
     89         e = (term0 / t).gammasimp()
---> 90         l = limit_seq(e, n)
     91         if l is S.Zero:
     92             term0 = t

/usr/lib/python3.7/site-packages/sympy/series/limitseq.py in limit_seq(expr, n, trials)
    215                 return L1
    216     else:
--> 217         return _limit_seq(expr.xreplace({n: n_}), n_, trials)

/usr/lib/python3.7/site-packages/sympy/series/limitseq.py in _limit_seq(expr, n, trials)
    134         num, den = expr.as_numer_denom()
    135 
--> 136         num = dominant(num, n)
    137         if num is None:
    138             return None

/usr/lib/python3.7/site-packages/sympy/series/limitseq.py in dominant(expr, n)
     88     for t in terms[:-1]:
     89         e = (term0 / t).gammasimp()
---> 90         l = limit_seq(e, n)
     91         if l is S.Zero:
     92             term0 = t

/usr/lib/python3.7/site-packages/sympy/series/limitseq.py in limit_seq(expr, n, trials)
    215                 return L1
    216     else:
--> 217         return _limit_seq(expr.xreplace({n: n_}), n_, trials)

/usr/lib/python3.7/site-packages/sympy/series/limitseq.py in _limit_seq(expr, n, trials)
    134         num, den = expr.as_numer_denom()
    135 
--> 136         num = dominant(num, n)
    137         if num is None:
    138             return None

/usr/lib/python3.7/site-packages/sympy/series/limitseq.py in dominant(expr, n)
     88     for t in terms[:-1]:
     89         e = (term0 / t).gammasimp()
---> 90         l = limit_seq(e, n)
     91         if l is S.Zero:
     92             term0 = t

/usr/lib/python3.7/site-packages/sympy/series/limitseq.py in limit_seq(expr, n, trials)
    215                 return L1
    216     else:
--> 217         return _limit_seq(expr.xreplace({n: n_}), n_, trials)

/usr/lib/python3.7/site-packages/sympy/series/limitseq.py in _limit_seq(expr, n, trials)
    134         num, den = expr.as_numer_denom()
    135 
--> 136         num = dominant(num, n)
    137         if num is None:
    138             return None

/usr/lib/python3.7/site-packages/sympy/series/limitseq.py in dominant(expr, n)
     88     for t in terms[:-1]:
     89         e = (term0 / t).gammasimp()
---> 90         l = limit_seq(e, n)
     91         if l is S.Zero:
     92             term0 = t

/usr/lib/python3.7/site-packages/sympy/series/limitseq.py in limit_seq(expr, n, trials)
    215                 return L1
    216     else:
--> 217         return _limit_seq(expr.xreplace({n: n_}), n_, trials)

/usr/lib/python3.7/site-packages/sympy/series/limitseq.py in _limit_seq(expr, n, trials)
    134         num, den = expr.as_numer_denom()
    135 
--> 136         num = dominant(num, n)
    137         if num is None:
    138             return None

/usr/lib/python3.7/site-packages/sympy/series/limitseq.py in dominant(expr, n)
     88     for t in terms[:-1]:
     89         e = (term0 / t).gammasimp()
---> 90         l = limit_seq(e, n)
     91         if l is S.Zero:
     92             term0 = t

/usr/lib/python3.7/site-packages/sympy/series/limitseq.py in limit_seq(expr, n, trials)
    215                 return L1
    216     else:
--> 217         return _limit_seq(expr.xreplace({n: n_}), n_, trials)

/usr/lib/python3.7/site-packages/sympy/series/limitseq.py in _limit_seq(expr, n, trials)
    134         num, den = expr.as_numer_denom()
    135 
--> 136         num = dominant(num, n)
    137         if num is None:
    138             return None

/usr/lib/python3.7/site-packages/sympy/series/limitseq.py in dominant(expr, n)
     88     for t in terms[:-1]:
     89         e = (term0 / t).gammasimp()
---> 90         l = limit_seq(e, n)
     91         if l is S.Zero:
     92             term0 = t

/usr/lib/python3.7/site-packages/sympy/series/limitseq.py in limit_seq(expr, n, trials)
    215                 return L1
    216     else:
--> 217         return _limit_seq(expr.xreplace({n: n_}), n_, trials)

/usr/lib/python3.7/site-packages/sympy/series/limitseq.py in _limit_seq(expr, n, trials)
    134         num, den = expr.as_numer_denom()
    135 
--> 136         num = dominant(num, n)
    137         if num is None:
    138             return None

/usr/lib/python3.7/site-packages/sympy/series/limitseq.py in dominant(expr, n)
     88     for t in terms[:-1]:
     89         e = (term0 / t).gammasimp()
---> 90         l = limit_seq(e, n)
     91         if l is S.Zero:
     92             term0 = t

/usr/lib/python3.7/site-packages/sympy/series/limitseq.py in limit_seq(expr, n, trials)
    215                 return L1
    216     else:
--> 217         return _limit_seq(expr.xreplace({n: n_}), n_, trials)

/usr/lib/python3.7/site-packages/sympy/series/limitseq.py in _limit_seq(expr, n, trials)
    134         num, den = expr.as_numer_denom()
    135 
--> 136         num = dominant(num, n)
    137         if num is None:
    138             return None

/usr/lib/python3.7/site-packages/sympy/series/limitseq.py in dominant(expr, n)
     88     for t in terms[:-1]:
     89         e = (term0 / t).gammasimp()
---> 90         l = limit_seq(e, n)
     91         if l is S.Zero:
     92             term0 = t

/usr/lib/python3.7/site-packages/sympy/series/limitseq.py in limit_seq(expr, n, trials)
    215                 return L1
    216     else:
--> 217         return _limit_seq(expr.xreplace({n: n_}), n_, trials)

/usr/lib/python3.7/site-packages/sympy/series/limitseq.py in _limit_seq(expr, n, trials)
    134         num, den = expr.as_numer_denom()
    135 
--> 136         num = dominant(num, n)
    137         if num is None:
    138             return None

/usr/lib/python3.7/site-packages/sympy/series/limitseq.py in dominant(expr, n)
     88     for t in terms[:-1]:
     89         e = (term0 / t).gammasimp()
---> 90         l = limit_seq(e, n)
     91         if l is S.Zero:
     92             term0 = t

... last 42 frames repeated, from the frame below ...

/usr/lib/python3.7/site-packages/sympy/series/limitseq.py in limit_seq(expr, n, trials)
    215                 return L1
    216     else:
--> 217         return _limit_seq(expr.xreplace({n: n_}), n_, trials)

RecursionError: maximum recursion depth exceeded while calling a Python object
```
</Pp>
</details>

It no longer fails but could be expressed more simply instead of in terms of `args` as suggested below.
