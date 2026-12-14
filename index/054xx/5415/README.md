# 5415: limit involving multi-arg function (polygamma) fails

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5415](https://github.com/sympy/sympy/issues/5415) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `series` |
| **Opened** | 2011-04-27 |
| **Updated** | 2021-11-19 |

## Body

```
h[2] >>> polygamma(2,3)
    polygamma(2, 3)
    h[3] >>> _.n()
    -0.154113806319189
    h[4] >>> limit(polygamma(2+1/x,3+exp(-x)),x,oo)
    Traceback (most recent call last):
      File "<stdin>", line 1, in <module>
      File "sympy\series\limits.py", line 186, in limit
        r = gruntz(e, z, z0, dir)
      File "sympy\series\gruntz.py", line 473, in gruntz
        return limitinf(e, z)
      File "sympy\series\gruntz.py", line 340, in limitinf
        return limitinf(c0, x) #e0=0: lim f = lim c0
      File "sympy\series\gruntz.py", line 328, in limitinf
        c0, e0 = mrv_leadterm(e, x)
      File "sympy\series\gruntz.py", line 390, in mrv_leadterm
        mrv_leadterm_up = mrv_leadterm(e_up, x, Omega_up)
      File "sympy\series\gruntz.py", line 402, in mrv_leadterm
        series = calculate_series(f, w)
      File "sympy\series\gruntz.py", line 364, in calculate_series
        series = f.nseries(x, n=n).removeO()
      File "sympy\core\expr.py", line 1394, in nseries
        return self._eval_nseries(x, n=n)
      File "sympy\core\function.py", line 315, in _eval_nseries
        e = e.diff(x)
      File "sympy\core\expr.py", line 1499, in diff
        return Derivative(self, *new_symbols, **assumptions)
      File "sympy\core\function.py", line 601, in __new__
        obj = expr._eval_derivative(s)
      File "sympy\core\function.py", line 266, in _eval_derivative
        df = self.fdiff(i)
      File "sympy\functions\special\gamma_functions.py", line 156, in fdiff
        raise ArgumentIndexError(self, argindex)
    NameError: global name 'ArgumentIndexError' is not defined
```

Original issue for #5415: http://code.google.com/p/sympy/issues/detail?id=2316
Original author: https://code.google.com/u/117933771799683895267/
Original owner: https://code.google.com/u/117933771799683895267/

