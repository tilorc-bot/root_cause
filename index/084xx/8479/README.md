# 8479: Trying to plot factorial raises "gamma function pole"

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8479](https://github.com/sympy/sympy/issues/8479) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2014-11-20 |
| **Updated** | 2020-04-16 |

## Body

This:

``` python
>>> k = Symbol('k', integer=True, nonnegative=True)
>>> plot(factorial(k), xlim=(2,5))
```

leads to this:

``` pytb
Traceback (most recent call last):
  File "<ipython-input-4-d46817be56a2>", line 1, in <module>
    plot(factorial(k), xlim=(2,5))
  File "sympy/plotting/plot.py", line 1280, in plot
    plots.show()
  File "sympy/plotting/plot.py", line 185, in show
    self._backend.show()
  File "sympy/plotting/plot.py", line 1018, in show
    self.process_series()
  File "sympy/plotting/plot.py", line 897, in process_series
    collection = self.LineCollection(s.get_segments())
  File "sympy/plotting/plot.py", line 503, in get_segments
    f_start = f(self.start)
  File "sympy/plotting/experimental_lambdify.py", line 228, in __call__
    result = self.lambda_func(args)
  File "<string>", line 1, in <lambda>
  File "sympy/core/cache.py", line 91, in wrapper
    retval = cfunc(*args, **kwargs)
  File "sympy/core/compatibility.py", line 872, in wrapper
    result = user_function(*args, **kwds)
  File "sympy/core/function.py", line 382, in __new__
    return result.evalf(mlib.libmpf.prec_to_dps(pr))
  File "sympy/core/evalf.py", line 1317, in evalf
    result = evalf(self, prec + 4, options)
  File "sympy/core/evalf.py", line 1217, in evalf
    re, im = x._eval_evalf(prec).as_real_imag()
  File "sympy/core/function.py", line 486, in _eval_evalf
    v = func(*args)
  File "sympy/mpmath/ctx_mp_python.py", line 993, in f
    return ctx.make_mpf(mpf_f(x._mpf_, prec, rounding))
  File "sympy/mpmath/libmp/gammazeta.py", line 2350, in mpf_factorial
    return mpf_gamma(x, prec, rnd, 1)
  File "sympy/mpmath/libmp/gammazeta.py", line 1947, in mpf_gamma
    raise ValueError("gamma function pole")
ValueError: gamma function pole
```

Trying the same with `gamma(k)` causes the same error.

