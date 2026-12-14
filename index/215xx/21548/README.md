# 21548: Bug when `series` operates on a term which is a power of an derivative of an unknown function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21548](https://github.com/sympy/sympy/issues/21548) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2021-05-30 |
| **Updated** | 2021-06-13 |

## Body

Hi everyone, I found the `series` function fails to expand those expressions which are a power of a function derivative, _e.g._ _f'(t)^2_.

```python
from sympy import series, Function, symbols, Pow
t, t0 = symbols('t, t_0', real=True)
f, g = [fun(t) for fun in symbols('f, g', real=True, cls=Function)]
```

Expanding the series of _f'g'_ is easy like
```python
series(f.diff(t)*g.diff(t), t, t0, n=2) # works well
```
and outputs the following formula.

![1087835245](https://user-images.githubusercontent.com/33152225/120114239-c9dc6080-c1b0-11eb-86ab-2b401b1ffa31.jpg)


```python
series(f.diff(t)**2, t, t0, n=2) # this expansion would fail
```
would raise the following errors.
```python
---------------------------------------------------------------------------
ValueError                                Traceback (most recent call last)
~/pyvenv/vsym2/lib/python3.8/site-packages/sympy/core/power.py in _eval_nseries(self, x, n, logx, cdir)
   1607                 raise ValueError()
-> 1608             _, m = b.leadterm(x)
   1609         except (ValueError, NotImplementedError):

~/pyvenv/vsym2/lib/python3.8/site-packages/sympy/core/expr.py in leadterm(self, x, cdir)
   3459             from sympy.utilities.misc import filldedent
-> 3460             raise ValueError(filldedent("""
   3461                 cannot compute leadterm(%s, %s). The coefficient

ValueError: 
cannot compute leadterm(Subs(Derivative(f(_x), _x), _x, _x + t_0),
_x). The coefficient should have been free of _x but got
Subs(Derivative(f(_x), _x), _x, _x + t_0)

During handling of the above exception, another exception occurred:

ValueError                                Traceback (most recent call last)
<ipython-input-77-ab7c2de047c4> in <module>
      3 f, g = [fun(t) for fun in symbols('f, g', real=True, cls=Function)]
      4 series(f.diff(t)*g.diff(t), t, t0, n=2)
----> 5 series(f.diff(t)**2, t, t0, n=2)

~/pyvenv/vsym2/lib/python3.8/site-packages/sympy/series/series.py in series(expr, x, x0, n, dir)
     61     """
     62     expr = sympify(expr)
---> 63     return expr.series(x, x0, n, dir)

~/pyvenv/vsym2/lib/python3.8/site-packages/sympy/core/expr.py in series(self, x, x0, n, dir, logx, cdir)
   2971                 rep2 = x
   2972                 rep2b = -x0
-> 2973             s = self.subs(x, rep).series(x, x0=0, n=n, dir='+', logx=logx, cdir=cdir)
   2974             if n is None:  # lseries...
   2975                 return (si.subs(x, rep2 + rep2b) for si in s)

~/pyvenv/vsym2/lib/python3.8/site-packages/sympy/core/expr.py in series(self, x, x0, n, dir, logx, cdir)
   2981             # replace x with an x that has a positive assumption
   2982             xpos = Dummy('x', positive=True, finite=True)
-> 2983             rv = self.subs(x, xpos).series(xpos, x0, n, dir, logx=logx, cdir=cdir)
   2984             if n is None:
   2985                 return (s.subs(xpos, x) for s in rv)

~/pyvenv/vsym2/lib/python3.8/site-packages/sympy/core/expr.py in series(self, x, x0, n, dir, logx, cdir)
   2988 
   2989         if n is not None:  # nseries handling
-> 2990             s1 = self._eval_nseries(x, n=n, logx=logx, cdir=cdir)
   2991             o = s1.getO() or S.Zero
   2992             if o:

~/pyvenv/vsym2/lib/python3.8/site-packages/sympy/core/power.py in _eval_nseries(self, x, n, logx, cdir)
   1611             if b.has(nan, zoo):
   1612                 raise NotImplementedError()
-> 1613             _, m = b.leadterm(x)
   1614 
   1615         if e.has(log):

~/pyvenv/vsym2/lib/python3.8/site-packages/sympy/core/expr.py in leadterm(self, x, cdir)
   3458         if x in c.free_symbols:
   3459             from sympy.utilities.misc import filldedent
-> 3460             raise ValueError(filldedent("""
   3461                 cannot compute leadterm(%s, %s). The coefficient
   3462                 should have been free of %s but got %s""" % (self, x, x, c)))

ValueError: 
cannot compute leadterm(Subs(Derivative(_x*Subs(Derivative(f(xi), xi),
xi, 0), _x), _x, _x + t_0), _x). The coefficient should have been free
of _x but got Subs(Derivative(_x*Subs(Derivative(f(xi), xi), xi, 0),
_x), _x, _x + t_0)
```

