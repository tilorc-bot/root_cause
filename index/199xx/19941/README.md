# 19941: TypeError on density for product of uniform random variables

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19941](https://github.com/sympy/sympy/issues/19941) |
| **State** | open |
| **Labels** | `stats` |
| **Opened** | 2020-08-10 |
| **Updated** | 2025-02-14 |

## Body

When creating the density of the product of two uniform random variables, I get `TypeError: 'NegativeInfinity' object cannot be interpreted as an integer`.

From earlier searching, it seems like this is related to https://github.com/sympy/sympy/issues/17321, but I wanted to raise this as a separate issue for clarity.

This issue is based on [this StackOverflow question](https://stackoverflow.com/questions/58766086/typeerror-when-determining-density-of-z-uniform0-1-uniform1-2-in-sympy), where the same code led to different error messages for the `TypeError` (with sympy version 1.5.x I think)

Example to reproduce problem:
```python
from sympy import symbols
from sympy.stats import Uniform, density

u1 = Uniform("u1", 0, 1)
u2 = Uniform("u2", 1, 2)
u3 = u1 * u2
x = symbols('x')

d1 = density(u1)(x)
d2 = density(u2)(x)
d3 = density(u3)(x)  # TypeError
d3 = density(u3, evaluate=False)(x)  # Same TypeError
```

Version info:
- Python '3.6.3 (v3.6.3:2c5fed8, Oct  3 2017, 18:11:49) [MSC v.1900 64 bit (AMD64)]'
- Sympy 1.6.2

<details>
<summary>Traceback:</summary>

```
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
<ipython-input-5-e2daf62c2e8e> in <module>
----> 1 density(u3)(x)

d:\python36\lib\site-packages\sympy\stats\rv.py in density(expr, condition, evaluate, numsamples, **kwargs)
    898                 **kwargs)
    899
--> 900     return Density(expr, condition).doit(evaluate=evaluate, **kwargs)
    901
    902

d:\python36\lib\site-packages\sympy\stats\rv.py in doit(self, evaluate, **kwargs)
    848             isinstance(pspace(expr), (SinglePSpace))):
    849             return expr.pspace.distribution
--> 850         result = pspace(expr).compute_density(expr, **kwargs)
    851
    852         if evaluate and hasattr(result, 'doit'):

d:\python36\lib\site-packages\sympy\stats\rv.py in compute_density(self, expr, **kwargs)
    426             z = Dummy('z', real=True)
    427             expr = self.compute_expectation(DiracDelta(expr - z),
--> 428              **kwargs)
    429         else:
    430             z = Dummy('z', integer=True)

d:\python36\lib\site-packages\sympy\stats\rv.py in compute_expectation(self, expr, rvs, evaluate, **kwargs)
    374         rvs = frozenset(rvs)
    375         for space in self.spaces:
--> 376             expr = space.compute_expectation(expr, rvs & space.values, evaluate=False, **kwargs)
    377         if evaluate and hasattr(expr, 'doit'):
    378             return expr.doit(**kwargs)

d:\python36\lib\site-packages\sympy\stats\crv.py in compute_expectation(self, expr, rvs, evaluate, **kwargs)
    514         x = self.value.symbol
    515         try:
--> 516             return self.distribution.expectation(expr, x, evaluate=evaluate, **kwargs)
    517         except PoleError:
    518             return Integral(expr * self.pdf, (x, self.set), **kwargs)

d:\python36\lib\site-packages\sympy\stats\crv_types.py in expectation(self, expr, var, **kwargs)
   3848         from sympy import Max, Min
   3849         kwargs['evaluate'] = True
-> 3850         result = SingleContinuousDistribution.expectation(self, expr, var, **kwargs)
   3851         result = result.subs({Max(self.left, self.right): self.right,
   3852                               Min(self.left, self.right): self.left})

d:\python36\lib\site-packages\sympy\stats\crv.py in expectation(self, expr, var, evaluate, **kwargs)
    282                     return integrate(expr * self.pdf(var), (var, self.set), **kwargs)
    283                 deg = p.degree()
--> 284                 taylor = poly(series(mgf, t, 0, deg + 1).removeO(), t)
    285                 result = 0
    286                 for k in range(deg+1):

d:\python36\lib\site-packages\sympy\series\series.py in series(expr, x, x0, n, dir)
     63     """
     64     expr = sympify(expr)
---> 65     return expr.series(x, x0, n, dir)

d:\python36\lib\site-packages\sympy\core\expr.py in series(self, x, x0, n, dir, logx)
   2869             # replace x with an x that has a positive assumption
   2870             xpos = Dummy('x', positive=True, finite=True)
-> 2871             rv = self.subs(x, xpos).series(xpos, x0, n, dir, logx=logx)
   2872             if n is None:
   2873                 return (s.subs(xpos, x) for s in rv)

d:\python36\lib\site-packages\sympy\core\expr.py in series(self, x, x0, n, dir, logx)
   2876
   2877         if n is not None:  # nseries handling
-> 2878             s1 = self._eval_nseries(x, n=n, logx=logx)
   2879             o = s1.getO() or S.Zero
   2880             if o:

d:\python36\lib\site-packages\sympy\core\mul.py in _eval_nseries(self, x, n, logx)
   1755     def _eval_nseries(self, x, n, logx):
   1756         from sympy import Order, powsimp
-> 1757         terms = [t.nseries(x, n=n, logx=logx) for t in self.args]
   1758         res = powsimp(self.func(*terms).expand(), combine='exp', deep=True)
   1759         if res.has(Order):

d:\python36\lib\site-packages\sympy\core\mul.py in <listcomp>(.0)
   1755     def _eval_nseries(self, x, n, logx):
   1756         from sympy import Order, powsimp
-> 1757         terms = [t.nseries(x, n=n, logx=logx) for t in self.args]
   1758         res = powsimp(self.func(*terms).expand(), combine='exp', deep=True)
   1759         if res.has(Order):

d:\python36\lib\site-packages\sympy\core\expr.py in nseries(self, x, x0, n, dir, logx)
   3222             return self.series(x, x0, n, dir)
   3223         else:
-> 3224             return self._eval_nseries(x, n=n, logx=logx)
   3225
   3226     def _eval_nseries(self, x, n, logx):

d:\python36\lib\site-packages\sympy\core\add.py in _eval_nseries(self, x, n, logx)
    403
    404     def _eval_nseries(self, x, n, logx):
--> 405         terms = [t.nseries(x, n=n, logx=logx) for t in self.args]
    406         return self.func(*terms)
    407

d:\python36\lib\site-packages\sympy\core\add.py in <listcomp>(.0)
    403
    404     def _eval_nseries(self, x, n, logx):
--> 405         terms = [t.nseries(x, n=n, logx=logx) for t in self.args]
    406         return self.func(*terms)
    407

d:\python36\lib\site-packages\sympy\core\expr.py in nseries(self, x, x0, n, dir, logx)
   3222             return self.series(x, x0, n, dir)
   3223         else:
-> 3224             return self._eval_nseries(x, n=n, logx=logx)
   3225
   3226     def _eval_nseries(self, x, n, logx):

d:\python36\lib\site-packages\sympy\core\mul.py in _eval_nseries(self, x, n, logx)
   1755     def _eval_nseries(self, x, n, logx):
   1756         from sympy import Order, powsimp
-> 1757         terms = [t.nseries(x, n=n, logx=logx) for t in self.args]
   1758         res = powsimp(self.func(*terms).expand(), combine='exp', deep=True)
   1759         if res.has(Order):

d:\python36\lib\site-packages\sympy\core\mul.py in <listcomp>(.0)
   1755     def _eval_nseries(self, x, n, logx):
   1756         from sympy import Order, powsimp
-> 1757         terms = [t.nseries(x, n=n, logx=logx) for t in self.args]
   1758         res = powsimp(self.func(*terms).expand(), combine='exp', deep=True)
   1759         if res.has(Order):

d:\python36\lib\site-packages\sympy\core\expr.py in nseries(self, x, x0, n, dir, logx)
   3222             return self.series(x, x0, n, dir)
   3223         else:
-> 3224             return self._eval_nseries(x, n=n, logx=logx)
   3225
   3226     def _eval_nseries(self, x, n, logx):

d:\python36\lib\site-packages\sympy\functions\elementary\exponential.py in _eval_nseries(self, x, n, logx)
    448         if cf and cf > 0:
    449             nterms = ceiling(n/cf)
--> 450         exp_series = exp(t)._taylor(t, nterms)
    451         r = exp(arg0)*exp_series.subs(t, arg_series - arg0)
    452         if cf and cf > 1:

d:\python36\lib\site-packages\sympy\functions\elementary\exponential.py in _taylor(self, x, n)
    465         l = []
    466         g = None
--> 467         for i in range(n):
    468             g = self.taylor_term(i, self.args[0], g)
    469             g = g.nseries(x, n=n)

TypeError: 'NegativeInfinity' object cannot be interpreted as an integer
```

</details>
