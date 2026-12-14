# 25314: sympy integrate gives ValueError: Non-suitable parameters in V 12.1 from hyperexpand.py

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25314](https://github.com/sympy/sympy/issues/25314) |
| **State** | open |
| **Labels** | `integrals.manualintegrate`, `integrals.meijerg`, `simplify` |
| **Opened** | 2023-07-02 |
| **Updated** | 2023-07-02 |

## Body

This integral should give the value (per Maple)

```
integrand:=1/2/(1+x)^2/(-I+x^2)^(1/2)
int(integrand,x)

(-1/4-1/4*I)/(1+x)*((1+x)^2-1-I-2*x)^(1/2)-(1/4+1/4*I)/(1-I)^(1/2)*ln((-2*I-2*x+2*(1-I)^(1/2)*((1+x)^2-1-I-2*x)^(1/2))/(1+x))

```

In symy 12.1 it gives this exception

```
python
Python 3.10.9 (main, Dec 19 2022, 17:35:49) [GCC 12.2.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> from sympy import *
>>> x = symbols('x')
>>> integrate(1/2/(1+x)**2/(-I+x**2)**(1/2),x)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/home/me/.local/lib/python3.10/site-packages/sympy/integrals/integrals.py", line 1567, in integrate
    return integral.doit(**doit_flags)
  File "/home/me/.local/lib/python3.10/site-packages/sympy/integrals/integrals.py", line 612, in doit
    antideriv = self._eval_integral(
  File "/home/me/.local/lib/python3.10/site-packages/sympy/integrals/integrals.py", line 1098, in _eval_integral
    h = meijerint_indefinite(g, x)
  File "/home/me/.local/lib/python3.10/site-packages/sympy/integrals/meijerint.py", line 1668, in meijerint_indefinite
    res = _meijerint_indefinite_1(f.subs(x, x + a), x)
  File "/home/me/.local/lib/python3.10/site-packages/sympy/integrals/meijerint.py", line 1694, in _meijerint_indefinite_1
    gs = _rewrite1(f, x)
  File "/home/me/.local/lib/python3.10/site-packages/sympy/integrals/meijerint.py", line 1618, in _rewrite1
    g = _rewrite_single(g, x, recursive)
  File "/home/me/.local/lib/python3.10/site-packages/sympy/core/cache.py", line 72, in wrapper
    retval = cfunc(*args, **kwargs)
  File "/home/me/.local/lib/python3.10/site-packages/sympy/integrals/meijerint.py", line 1572, in _rewrite_single
    F, strip, _ = mellin_transform(f, x, s, integrator=my_integrator,
  File "/home/me/.local/lib/python3.10/site-packages/sympy/integrals/transforms.py", line 405, in mellin_transform
    return MellinTransform(f, x, s).doit(**hints)
  File "/home/me/.local/lib/python3.10/site-packages/sympy/integrals/transforms.py", line 161, in doit
    fn, T = self._try_directly(**hints)
  File "/home/me/.local/lib/python3.10/site-packages/sympy/integrals/transforms.py", line 125, in _try_directly
    T = self._compute_transform(self.function,
  File "/home/me/.local/lib/python3.10/site-packages/sympy/integrals/transforms.py", line 344, in _compute_transform
    return _mellin_transform(f, x, s, **hints)
  File "/home/me/.local/lib/python3.10/site-packages/sympy/integrals/transforms.py", line 245, in wrapper
    res = func(*args, **kwargs)
  File "/home/me/.local/lib/python3.10/site-packages/sympy/integrals/transforms.py", line 268, in _mellin_transform
    F = integrator(x**(s - 1) * f, x)
  File "/home/me/.local/lib/python3.10/site-packages/sympy/integrals/meijerint.py", line 1567, in my_integrator
    res = _my_unpolarify(hyperexpand(res, rewrite='nonrepsmall'))
  File "/home/me/.local/lib/python3.10/site-packages/sympy/simplify/hyperexpand.py", line 2494, in hyperexpand
    return f.replace(hyper, do_replace).replace(meijerg, do_meijer)
  File "/home/me/.local/lib/python3.10/site-packages/sympy/core/basic.py", line 1666, in replace
    rv = walk(self, rec_replace)
  File "/home/me/.local/lib/python3.10/site-packages/sympy/core/basic.py", line 1641, in walk
    newargs = tuple([walk(a, F) for a in args])
  File "/home/me/.local/lib/python3.10/site-packages/sympy/core/basic.py", line 1641, in <listcomp>
    newargs = tuple([walk(a, F) for a in args])
  File "/home/me/.local/lib/python3.10/site-packages/sympy/core/basic.py", line 1651, in walk
    rv = F(rv)
  File "/home/me/.local/lib/python3.10/site-packages/sympy/core/basic.py", line 1659, in rec_replace
    v = _value(expr, result)
  File "/home/me/.local/lib/python3.10/site-packages/sympy/core/basic.py", line 1588, in <lambda>
    _value = lambda expr, result: value(*expr.args)
  File "/home/me/.local/lib/python3.10/site-packages/sympy/simplify/hyperexpand.py", line 2490, in do_meijer
    r = _meijergexpand(G_Function(ap[0], ap[1], bq[0], bq[1]), z,
  File "/home/me/.local/lib/python3.10/site-packages/sympy/simplify/hyperexpand.py", line 2375, in _meijergexpand
    slater2, cond2 = do_slater(tr(func.bm), tr(func.an), tr(func.bq), tr(func.ap),
  File "/home/me/.local/lib/python3.10/site-packages/sympy/simplify/hyperexpand.py", line 2301, in do_slater
    hyp = _hyperexpand(Hyper_Function(nap, nbq), harg, ops,
  File "/home/me/.local/lib/python3.10/site-packages/sympy/simplify/hyperexpand.py", line 2053, in _hyperexpand
    ops += devise_plan(func, formula.func, z0)
  File "/home/me/.local/lib/python3.10/site-packages/sympy/simplify/hyperexpand.py", line 1634, in devise_plan
    raise ValueError('Non-suitable parameters.')
ValueError: Non-suitable parameters.
>>> 



```
