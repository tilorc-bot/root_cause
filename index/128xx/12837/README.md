# 12837: Get runtime error KeyError when trying to integrate trig expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12837](https://github.com/sympy/sympy/issues/12837) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2017-06-29 |
| **Updated** | 2019-03-06 |

## Body

from sympy import *
x,y,z = symbols('x y z')
a,ax, b,c,r,alpha = symbols('a a_x b c r alpha', real=True, positive=True)
beta = symbols('beta', real=True)
integrate(a\*cos(alpha)/(1-cos(alpha)),(alpha,0, 2*pi))

results in...

---------------------------------------------------------------------------
KeyError                                  Traceback (most recent call last)
<ipython-input-57-c5a50feb035a> in <module>()
----> 1 integrate(a*cos(alpha)/(1-cos(alpha)),(alpha,0, 2*pi))

~/venvs/jupyter/lib/python3.5/site-packages/sympy/integrals/integrals.py in integrate(*args, **kwargs)
   1278     if isinstance(integral, Integral):
   1279         return integral.doit(deep=False, meijerg=meijerg, conds=conds,
-> 1280                              risch=risch, manual=manual)
   1281     else:
   1282         return integral

~/venvs/jupyter/lib/python3.5/site-packages/sympy/integrals/integrals.py in doit(self, **hints)
    551                                        for f in integrals])
    552                         try:
--> 553                             evalued = Add(*others)._eval_interval(x, a, b)
    554                             function = uneval + evalued
    555                         except NotImplementedError:

~/venvs/jupyter/lib/python3.5/site-packages/sympy/core/expr.py in _eval_interval(self, x, a, b)
    768             A = self.subs(x, a)
    769             if A.has(S.NaN, S.Infinity, S.NegativeInfinity, S.ComplexInfinity):
--> 770                 A = limit(self, x, a)
    771                 if A is S.NaN:
    772                     return A

~/venvs/jupyter/lib/python3.5/site-packages/sympy/series/limits.py in limit(e, z, z0, dir)
     43     """
     44 
---> 45     return Limit(e, z, z0, dir).doit(deep=False)
     46 
     47 

~/venvs/jupyter/lib/python3.5/site-packages/sympy/series/limits.py in doit(self, **hints)
    170 
    171         try:
--> 172             r = gruntz(e, z, z0, dir)
    173             if r is S.NaN:
    174                 raise PoleError()

~/venvs/jupyter/lib/python3.5/site-packages/sympy/series/gruntz.py in gruntz(e, z, z0, dir)
    649         else:
    650             raise NotImplementedError("dir must be '+' or '-'")
--> 651         r = limitinf(e0, z)
    652 
    653     # This is a bit of a heuristic for nice results... we always rewrite

~/venvs/jupyter/lib/python3.5/site-packages/sympy/core/cache.py in wrapper(*args, **kwargs)
     91             def wrapper(*args, **kwargs):
     92                 try:
---> 93                     retval = cfunc(*args, **kwargs)
     94                 except TypeError:
     95                     retval = func(*args, **kwargs)

~/venvs/jupyter/lib/python3.5/site-packages/sympy/series/gruntz.py in limitinf(e, x)
    422         e = e.subs(x, p)
    423         x = p
--> 424     c0, e0 = mrv_leadterm(e, x)
    425     sig = sign(e0, x)
    426     if sig == 1:

~/venvs/jupyter/lib/python3.5/site-packages/sympy/core/cache.py in wrapper(*args, **kwargs)
     91             def wrapper(*args, **kwargs):
     92                 try:
---> 93                     retval = cfunc(*args, **kwargs)
     94                 except TypeError:
     95                     retval = func(*args, **kwargs)

~/venvs/jupyter/lib/python3.5/site-packages/sympy/series/gruntz.py in mrv_leadterm(e, x)
    503     #
    504     w = Dummy("w", real=True, positive=True, finite=True)
--> 505     f, logw = rewrite(exps, Omega, x, w)
    506     series = calculate_series(f, w, logx=logw)
    507     return series.leadterm(w)

~/venvs/jupyter/lib/python3.5/site-packages/sympy/series/gruntz.py in rewrite(e, Omega, x, wsym)
    598     # so that the .subs() below succeeds:
    599     # TODO this should not be necessary
--> 600     f = powsimp(e, deep=True, combine='exp')
    601     for a, b in O2:
    602         f = f.subs(a, b)

~/venvs/jupyter/lib/python3.5/site-packages/sympy/simplify/powsimp.py in powsimp(expr, deep, combine, force, measure)
    203         _n = S.NegativeOne
    204         for i, (b, e) in enumerate(be):
--> 205             if ((-b).is_Symbol or b.is_Add) and -b in c_powers:
    206                 if (b.is_positive in (0, 1) or e.is_integer):
    207                     c_powers[-b] += c_powers.pop(b)

~/venvs/jupyter/lib/python3.5/site-packages/sympy/core/add.py in __neg__(self)
    822 
    823     def __neg__(self):
--> 824         return self.func(*[-t for t in self.args])
    825 
    826     def _sage_(self):

~/venvs/jupyter/lib/python3.5/site-packages/sympy/core/cache.py in wrapper(*args, **kwargs)
     91             def wrapper(*args, **kwargs):
     92                 try:
---> 93                     retval = cfunc(*args, **kwargs)
     94                 except TypeError:
     95                     retval = func(*args, **kwargs)

KeyError: (<class 'sympy.core.add.Add'>, a_x**6, a_x**4*r**2*sin(beta)**2, _x0**4*a_x**2*r**4*cos(beta)**4, a_x**2*r**4*cos(beta)**4*tan(beta)**4, _x0**4*r**6*sin(beta)**2*cos(beta)**4, r**6*sin(beta)**2*cos(beta)**4*tan(beta)**4, -4*_x0*a_x**5*r*cos(beta), -4*_x0**3*a_x**3*r**3*cos(beta)**3, 2*a_x**4*r**2*cos(beta)**2*tan(beta)**2, 6*_x0**2*a_x**4*r**2*cos(beta)**2, -4*_x0**3*a_x*r**5*sin(beta)**2*cos(beta)**3, -4*_x0*a_x**3*r**3*cos(beta)**3*tan(beta)**2, -4*_x0*a_x**3*r**3*sin(beta)**2*cos(beta), 2*_x0**2*a_x**2*r**4*cos(beta)**4*tan(beta)**2, 2*a_x**2*r**4*sin(beta)**2*cos(beta)**2*tan(beta)**2, 2*_x0**2*r**6*sin(beta)**2*cos(beta)**4*tan(beta)**2, 6*_x0**2*a_x**2*r**4*sin(beta)**2*cos(beta)**2, -4*_x0*a_x*r**5*sin(beta)**2*cos(beta)**3*tan(beta)**2, <class 'sympy.core.assumptions.ManagedProperties'>, <class 'sympy.core.power.Pow'>, <class 'sympy.core.mul.Mul'>, <class 'sympy.core.mul.Mul'>, <class 'sympy.core.mul.Mul'>, <class 'sympy.core.mul.Mul'>, <class 'sympy.core.mul.Mul'>, <class 'sympy.core.mul.Mul'>, <class 'sympy.core.mul.Mul'>, <class 'sympy.core.mul.Mul'>, <class 'sympy.core.mul.Mul'>, <class 'sympy.core.mul.Mul'>, <class 'sympy.core.mul.Mul'>, <class 'sympy.core.mul.Mul'>, <class 'sympy.core.mul.Mul'>, <class 'sympy.core.mul.Mul'>, <class 'sympy.core.mul.Mul'>, <class 'sympy.core.mul.Mul'>, <class 'sympy.core.mul.Mul'>)


