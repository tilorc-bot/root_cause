# 7999: integrate((2*x + 1)*(-x**2 + 1)**(-0.5), x)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7999](https://github.com/sympy/sympy/issues/7999) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2014-09-08 |
| **Updated** | 2019-03-24 |

## Body

<pre>
In [1]: e = integrate((2*x + 1)*(-x**2 + 1)**(-0.5), x)
Traceback (most recent call last): File "<string>", line 1, in <module> File "/base/data/home/apps/s~sympy-live-hrd/43.373169527249054993/sympy/sympy/utilities/decorator.py", line 35, in threaded_func return func(expr, *args, **kwargs) File "/base/data/home/apps/s~sympy-live-hrd/43.373169527249054993/sympy/sympy/integrals/integrals.py", line 1283, in integrate risch=risch, manual=manual) File "/base/data/home/apps/s~sympy-live-hrd/43.373169527249054993/sympy/sympy/integrals/integrals.py", line 555, in doit conds=conds) File "/base/data/home/apps/s~sympy-live-hrd/43.373169527249054993/sympy/sympy/integrals/integrals.py", line 933, in _eval_integral h = meijerint_indefinite(g, x) File "/base/data/home/apps/s~sympy-live-hrd/43.373169527249054993/sympy/sympy/integrals/meijerint.py", line 1597, in meijerint_indefinite res = _meijerint_indefinite_1(f.subs(x, x + a), x) File "/base/data/home/apps/s~sympy-live-hrd/43.373169527249054993/sympy/sympy/integrals/meijerint.py", line 1612, in _meijerint_indefinite_1 gs = _rewrite1(f, x) File "/base/data/home/apps/s~sympy-live-hrd/43.373169527249054993/sympy/sympy/integrals/meijerint.py", line 1549, in _rewrite1 g = _rewrite_single(g, x, recursive) File "/base/data/home/apps/s~sympy-live-hrd/43.373169527249054993/sympy/sympy/core/cache.py", line 93, in wrapper r = func(*args, **kw_args) File "/base/data/home/apps/s~sympy-live-hrd/43.373169527249054993/sympy/sympy/integrals/meijerint.py", line 1504, in _rewrite_single simplify=False, needeval=True) File "/base/data/home/apps/s~sympy-live-hrd/43.373169527249054993/sympy/sympy/integrals/transforms.py", line 354, in mellin_transform return MellinTransform(f, x, s).doit(**hints) File "/base/data/home/apps/s~sympy-live-hrd/43.373169527249054993/sympy/sympy/integrals/transforms.py", line 119, in doit self.function_variable, self.transform_variable, **hints) File "/base/data/home/apps/s~sympy-live-hrd/43.373169527249054993/sympy/sympy/integrals/transforms.py", line 296, in _compute_transform return _mellin_transform(f, x, s, **hints) File "/base/data/home/apps/s~sympy-live-hrd/43.373169527249054993/sympy/sympy/integrals/transforms.py", line 197, in wrapper res = func(*args, **kwargs) File "/base/data/home/apps/s~sympy-live-hrd/43.373169527249054993/sympy/sympy/integrals/transforms.py", line 221, in _mellin_transform F = integrator(x**(s - 1) * f, x) File "/base/data/home/apps/s~sympy-live-hrd/43.373169527249054993/sympy/sympy/integrals/meijerint.py", line 1495, in my_integrator r = _meijerint_definite_4(f, x, only_double=True) File "/base/data/home/apps/s~sympy-live-hrd/43.373169527249054993/sympy/sympy/integrals/meijerint.py", line 1921, in _meijerint_definite_4 gs = _rewrite2(f, x) File "/base/data/home/apps/s~sympy-live-hrd/43.373169527249054993/sympy/sympy/integrals/meijerint.py", line 1563, in _rewrite2 if any(_rewrite_single(expr, x, False) is None for expr in _mul_args(g)): File "/base/data/home/apps/s~sympy-live-hrd/43.373169527249054993/sympy/sympy/integrals/meijerint.py", line 1563, in <genexpr> if any(_rewrite_single(expr, x, False) is None for expr in _mul_args(g)): File "/base/data/home/apps/s~sympy-live-hrd/43.373169527249054993/sympy/sympy/core/cache.py", line 93, in wrapper r = func(*args, **kw_args) File "/base/data/home/apps/s~sympy-live-hrd/43.373169527249054993/sympy/sympy/integrals/meijerint.py", line 1455, in _rewrite_single exponents_only=True), x)
File "/base/data/home/apps/s~sympy-live-hrd/43.373169527249054993/sympy/sympy/integrals/meijerint.py",
line 319, in _get_coeff_exp
raise _CoeffExpValueError('expr not of form a*x**b: %s' % expr)
_CoeffExpValueError: expr not of form a*x**b: 0.564189583547756
In [2]: e = integrate((2*x + 1)*(-x**2 + 1)**(-1/2), x)
In [3]: str(e)
-2*sqrt(-x**2 + 1) + asin(x)
</pre>

