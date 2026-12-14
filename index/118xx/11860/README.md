# 11860: ZeroDivisionError with nsolve(solver='bisect')

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11860](https://github.com/sympy/sympy/issues/11860) |
| **State** | open |
| **Labels** | `solvers.nsolve` |
| **Opened** | 2016-11-16 |
| **Updated** | 2020-03-08 |

## Body

```
In [15]: print(D)
(1.00121059429188*t - 1.23516731409643)*(0.759845268026521*t**2 - 1.36178153553554*t + 0.605655452299308)/(0.500605297145941*t**2 - 1.23516731409643*t + 1)**2 - (1.51969053605304*t - 1.36178153553554)/(0.500605297145941*t**2 - 1.23516731409643*t + 1) + ((-2*t - 2)/(2*t - 2)**2 + 1/(2*t - 2))*exp((t + 1)/(2*t - 2))

In [16]: nsolve(D, (-1, 1), solver='bisect')
---------------------------------------------------------------------------
ZeroDivisionError                         Traceback (most recent call last)
<ipython-input-16-e41bd9fc9b56> in <module>()
----> 1 nsolve(D, (-1, 1), solver='bisect')

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/solvers/solvers.py in nsolve(*args, **kwargs)
   2750
   2751         f = lambdify(fargs, f, modules)
-> 2752         return findroot(f, x0, **kwargs)
   2753
   2754     if len(fargs) > f.cols:

/Users/aaronmeurer/anaconda3/lib/python3.5/site-packages/mpmath/calculus/optimization.py in findroot(ctx, f, x0, solver, tol, verbose, verify, **kwargs)
    958             maxsteps = iterations.maxsteps
    959         i = 0
--> 960         for x, error in iterations:
    961             if verbose:
    962                 print_('x:    ', x)

/Users/aaronmeurer/anaconda3/lib/python3.5/site-packages/mpmath/calculus/optimization.py in __iter__(self)
    317         b = self.b
    318         l = b - a
--> 319         fb = f(b)
    320         while True:
    321             m = self.ctx.ldexp(a + b, -1)

<string> in <lambda>(_Dummy_117)

/Users/aaronmeurer/anaconda3/lib/python3.5/site-packages/mpmath/ctx_mp_python.py in __div__(self, other)

/Users/aaronmeurer/anaconda3/lib/python3.5/site-packages/mpmath/libmp/libmpf.py in mpf_div(s, t, prec, rnd)
    932             return fzero
    933         if t == fzero:
--> 934             raise ZeroDivisionError
    935         s_special = (not sman) and sexp
    936         t_special = (not tman) and texp

ZeroDivisionError:
```

The expression does indeed have a singularity at 1:

```
In [17]: D.subs(t, 1)
Out[17]: nan
```

Nonetheless, this is annoying. I would expect the bisection solver (probably other solvers as well) to not care about singularities. Also worth noting: in this case, the singularity is removable 

```
In [30]: limit(D, t, 1, '-')
Out[30]: -0.607249511459549
```
