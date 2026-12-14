# 15340: Timeouts caused by slow test in test_high_order_multivariate

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15340](https://github.com/sympy/sympy/issues/15340) |
| **State** | open |
| **Labels** | `Travis`, `solvers.solve` |
| **Opened** | 2018-10-04 |
| **Updated** | 2019-01-31 |

## Body

I think this is making the travis occasionally fail
https://travis-ci.org/sympy/sympy/jobs/437204507#L2104-L2154
```
_______ sympy/solvers/tests/test_solvers.py:test_high_order_multivariate _______
Traceback (most recent call last):
  File "/home/travis/virtualenv/python2.7.14/lib/python2.7/site-packages/sympy-1.4.dev0-py2.7.egg/sympy/utilities/runtests.py", line 1291, in _timeout
    function()
  File "/home/travis/virtualenv/python2.7.14/lib/python2.7/site-packages/sympy-1.4.dev0-py2.7.egg/sympy/solvers/tests/test_solvers.py", line 1776, in test_high_order_multivariate
    assert solve(d*(1 + 1/d)) == [CRootOf(d + 1, i) for i in range(5)]
  File "/home/travis/virtualenv/python2.7.14/lib/python2.7/site-packages/sympy-1.4.dev0-py2.7.egg/sympy/solvers/solvers.py", line 1162, in solve
    solution = _solve(f[0], *symbols, **flags)
  File "/home/travis/virtualenv/python2.7.14/lib/python2.7/site-packages/sympy-1.4.dev0-py2.7.egg/sympy/solvers/solvers.py", line 1454, in _solve
    dens)]
  File "/home/travis/virtualenv/python2.7.14/lib/python2.7/site-packages/sympy-1.4.dev0-py2.7.egg/sympy/solvers/solvers.py", line 1453, in <genexpr>
    all(not checksol(den, {symbol: s}, **flags) for den in
  File "/home/travis/virtualenv/python2.7.14/lib/python2.7/site-packages/sympy-1.4.dev0-py2.7.egg/sympy/solvers/solvers.py", line 355, in checksol
    return bool(abs(val.n(18).n(12, chop=True)) < 1e-9)
  File "/home/travis/virtualenv/python2.7.14/lib/python2.7/site-packages/sympy-1.4.dev0-py2.7.egg/sympy/core/evalf.py", line 1437, in evalf
    result = evalf(self, prec + 4, options)
  File "/home/travis/virtualenv/python2.7.14/lib/python2.7/site-packages/sympy-1.4.dev0-py2.7.egg/sympy/core/evalf.py", line 1307, in evalf
    r = rf(x, prec, options)
  File "/home/travis/virtualenv/python2.7.14/lib/python2.7/site-packages/sympy-1.4.dev0-py2.7.egg/sympy/core/evalf.py", line 519, in evalf_add
    terms = [evalf(arg, prec + 10, options) for arg in v.args]
  File "/home/travis/virtualenv/python2.7.14/lib/python2.7/site-packages/sympy-1.4.dev0-py2.7.egg/sympy/core/evalf.py", line 1307, in evalf
    r = rf(x, prec, options)
  File "/home/travis/virtualenv/python2.7.14/lib/python2.7/site-packages/sympy-1.4.dev0-py2.7.egg/sympy/core/evalf.py", line 676, in evalf_pow
    re, im, re_acc, im_acc = evalf(base, prec + 5, options)
  File "/home/travis/virtualenv/python2.7.14/lib/python2.7/site-packages/sympy-1.4.dev0-py2.7.egg/sympy/core/evalf.py", line 1313, in evalf
    xe = x._eval_evalf(prec)
  File "/home/travis/virtualenv/python2.7.14/lib/python2.7/site-packages/sympy-1.4.dev0-py2.7.egg/sympy/polys/rootoftools.py", line 882, in _eval_evalf
    return self.eval_rational(n=prec_to_dps(prec))._evalf(prec)
  File "/home/travis/virtualenv/python2.7.14/lib/python2.7/site-packages/sympy-1.4.dev0-py2.7.egg/sympy/polys/rootoftools.py", line 953, in eval_rational
    interval = interval.refine_size(dx, dy)
  File "/home/travis/virtualenv/python2.7.14/lib/python2.7/site-packages/sympy-1.4.dev0-py2.7.egg/sympy/polys/rootisolation.py", line 2056, in refine_size
    expr = expr._inner_refine()
  File "/home/travis/virtualenv/python2.7.14/lib/python2.7/site-packages/sympy-1.4.dev0-py2.7.egg/sympy/polys/rootisolation.py", line 2026, in _inner_refine
    D_L, D_R = _vertical_bisection(1, (u, v), (s, t), I, Q, F1, F2, f1, f2, dom)
  File "/home/travis/virtualenv/python2.7.14/lib/python2.7/site-packages/sympy-1.4.dev0-py2.7.egg/sympy/polys/rootisolation.py", line 1287, in _vertical_bisection
    I_V = dup_isolate_real_roots_list([f1V, f2V], F, inf=v, sup=t, fast=True, strict=True, basis=True)
  File "/home/travis/virtualenv/python2.7.14/lib/python2.7/site-packages/sympy-1.4.dev0-py2.7.egg/sympy/polys/rootisolation.py", line 602, in dup_isolate_real_roots_list
    inf=inf, sup=sup, strict=strict, basis=basis, fast=fast)
  File "/home/travis/virtualenv/python2.7.14/lib/python2.7/site-packages/sympy-1.4.dev0-py2.7.egg/sympy/polys/rootisolation.py", line 643, in _real_isolate_and_disjoin
    for F, M in dup_inner_isolate_positive_roots(f, K, eps=eps, inf=inf, sup=sup, fast=fast, mobius=True):
  File "/home/travis/virtualenv/python2.7.14/lib/python2.7/site-packages/sympy-1.4.dev0-py2.7.egg/sympy/polys/rootisolation.py", line 435, in dup_inner_isolate_positive_roots
    result = _discard_if_outside_interval(f, M, inf, sup, K, False, fast, mobius)
  File "/home/travis/virtualenv/python2.7.14/lib/python2.7/site-packages/sympy-1.4.dev0-py2.7.egg/sympy/polys/rootisolation.py", line 422, in _discard_if_outside_interval
    f, M = dup_step_refine_real_root(f, M, K, fast=fast)
  File "/home/travis/virtualenv/python2.7.14/lib/python2.7/site-packages/sympy-1.4.dev0-py2.7.egg/sympy/polys/rootisolation.py", line 187, in dup_step_refine_real_root
    k = dup_sign_variations(f, K)
  File "/home/travis/virtualenv/python2.7.14/lib/python2.7/site-packages/sympy-1.4.dev0-py2.7.egg/sympy/polys/densetools.py", line 1160, in dup_sign_variations
    if K.is_negative(coeff*prev):
  File "/home/travis/virtualenv/python2.7.14/lib/python2.7/site-packages/sympy-1.4.dev0-py2.7.egg/sympy/utilities/runtests.py", line 1286, in callback
    raise TimeOutError("Timed out after %d seconds" % timeout)
TimeOutError: Timed out after 595 seconds
```

I have profiled and found that the 99% of the bottleneck is being caused by
```
solve(d*(1 + 1/d)) == [CRootOf(d + 1, i) for i in range(5)]
```

I'm wondering if `@slow` tag works for this.
