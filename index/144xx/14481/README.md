# 14481: Random test failure in hyperexpand

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14481](https://github.com/sympy/sympy/issues/14481) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2018-03-12 |
| **Updated** | 2019-02-26 |

## Body

A recent test failed in master branch, with PYTHONHASHSEED=245293771. The error was in [test_hyperexpand](https://github.com/sympy/sympy/blob/master/sympy/simplify/tests/test_hyperexpand.py#L612) which uses random parameters. 

The last part of stack trace is

> sympy.polys.polyerrors.PolynomialDivisionFailed: couldn't reduce degree in a polynomial division algorithm when dividing [EX(2500), EX(0)] by [EX(-(-279 + 440*I)*(279 + 440*I)/271441)]. This can happen when it's not possible to detect zero in the coefficient domain. The domain of computation is EX. You may want to use a different simplification algorithm. Note that in general it's not possible to guarantee to detect zero in this domain.

Full stack trace:

```
  File "/home/travis/virtualenv/python3.6.3/lib/python3.6/site-packages/sympy-1.1.2.dev0-py3.6.egg/sympy/utilities/runtests.py", line 1270, in _timeout
    function()
  File "/home/travis/virtualenv/python3.6.3/lib/python3.6/site-packages/sympy-1.1.2.dev0-py3.6.egg/sympy/simplify/tests/test_hyperexpand.py", line 637, in test_partial_simp
    hyperexpand(hyper([3], [1, d, e], z)), hyper([3], [1, d, e], z), z)
  File "/home/travis/virtualenv/python3.6.3/lib/python3.6/site-packages/sympy-1.1.2.dev0-py3.6.egg/sympy/simplify/hyperexpand.py", line 2473, in hyperexpand
    return f.replace(hyper, do_replace).replace(meijerg, do_meijer)
  File "/home/travis/virtualenv/python3.6.3/lib/python3.6/site-packages/sympy-1.1.2.dev0-py3.6.egg/sympy/core/basic.py", line 1411, in replace
    rv = bottom_up(self, rec_replace, atoms=True)
  File "/home/travis/virtualenv/python3.6.3/lib/python3.6/site-packages/sympy-1.1.2.dev0-py3.6.egg/sympy/simplify/simplify.py", line 1087, in bottom_up
    rv = F(rv)
  File "/home/travis/virtualenv/python3.6.3/lib/python3.6/site-packages/sympy-1.1.2.dev0-py3.6.egg/sympy/core/basic.py", line 1396, in rec_replace
    new = _value(expr, result)
  File "/home/travis/virtualenv/python3.6.3/lib/python3.6/site-packages/sympy-1.1.2.dev0-py3.6.egg/sympy/core/basic.py", line 1339, in <lambda>
    _value = lambda expr, result: value(*expr.args)
  File "/home/travis/virtualenv/python3.6.3/lib/python3.6/site-packages/sympy-1.1.2.dev0-py3.6.egg/sympy/simplify/hyperexpand.py", line 2462, in do_replace
    r = _hyperexpand(Hyper_Function(ap, bq), z, rewrite=rewrite)
  File "/home/travis/virtualenv/python3.6.3/lib/python3.6/site-packages/sympy-1.1.2.dev0-py3.6.egg/sympy/simplify/hyperexpand.py", line 2041, in _hyperexpand
    r = carryout_plan(formula, ops) + p
  File "/home/travis/virtualenv/python3.6.3/lib/python3.6/site-packages/sympy-1.1.2.dev0-py3.6.egg/sympy/simplify/hyperexpand.py", line 1962, in carryout_plan
    make_derivative_operator(f.M.subs(f.z, z0), z0))
  File "/home/travis/virtualenv/python3.6.3/lib/python3.6/site-packages/sympy-1.1.2.dev0-py3.6.egg/sympy/simplify/hyperexpand.py", line 1495, in apply_operators
    res = o.apply(res, op)
  File "/home/travis/virtualenv/python3.6.3/lib/python3.6/site-packages/sympy-1.1.2.dev0-py3.6.egg/sympy/simplify/hyperexpand.py", line 974, in apply
    diffs.append(op(diffs[-1]))
  File "/home/travis/virtualenv/python3.6.3/lib/python3.6/site-packages/sympy-1.1.2.dev0-py3.6.egg/sympy/simplify/hyperexpand.py", line 1483, in doit
    r = r.applyfunc(make_simp(z))
  File "/home/travis/virtualenv/python3.6.3/lib/python3.6/site-packages/sympy-1.1.2.dev0-py3.6.egg/sympy/matrices/common.py", line 1547, in applyfunc
    return self._eval_applyfunc(f)
  File "/home/travis/virtualenv/python3.6.3/lib/python3.6/site-packages/sympy-1.1.2.dev0-py3.6.egg/sympy/matrices/common.py", line 1487, in _eval_applyfunc
    out = self._new(self.rows, self.cols, [f(x) for x in self])
  File "/home/travis/virtualenv/python3.6.3/lib/python3.6/site-packages/sympy-1.1.2.dev0-py3.6.egg/sympy/matrices/common.py", line 1487, in <listcomp>
    out = self._new(self.rows, self.cols, [f(x) for x in self])
  File "/home/travis/virtualenv/python3.6.3/lib/python3.6/site-packages/sympy-1.1.2.dev0-py3.6.egg/sympy/simplify/hyperexpand.py", line 467, in simp
    c, numer, denom = poly(numer, z).cancel(poly(denom, z))
  File "/home/travis/virtualenv/python3.6.3/lib/python3.6/site-packages/sympy-1.1.2.dev0-py3.6.egg/sympy/polys/polytools.py", line 3691, in cancel
    result = F.cancel(G, include=include)
  File "/home/travis/virtualenv/python3.6.3/lib/python3.6/site-packages/sympy-1.1.2.dev0-py3.6.egg/sympy/polys/polyclasses.py", line 681, in cancel
    cF, cG, F, G = dmp_cancel(F, G, lev, dom, include=False)
  File "/home/travis/virtualenv/python3.6.3/lib/python3.6/site-packages/sympy-1.1.2.dev0-py3.6.egg/sympy/polys/euclidtools.py", line 1874, in dmp_cancel
    _, p, q = dmp_inner_gcd(f, g, u, K)
  File "/home/travis/virtualenv/python3.6.3/lib/python3.6/site-packages/sympy-1.1.2.dev0-py3.6.egg/sympy/polys/euclidtools.py", line 1588, in dmp_inner_gcd
    return dup_inner_gcd(f, g, K)
  File "/home/travis/virtualenv/python3.6.3/lib/python3.6/site-packages/sympy-1.1.2.dev0-py3.6.egg/sympy/polys/euclidtools.py", line 1520, in dup_inner_gcd
    return dup_ff_prs_gcd(f, g, K)
  File "/home/travis/virtualenv/python3.6.3/lib/python3.6/site-packages/sympy-1.1.2.dev0-py3.6.egg/sympy/polys/euclidtools.py", line 1038, in dup_ff_prs_gcd
    cff = dup_quo(f, h, K)
  File "/home/travis/virtualenv/python3.6.3/lib/python3.6/site-packages/sympy-1.1.2.dev0-py3.6.egg/sympy/polys/densearith.py", line 1575, in dup_quo
    return dup_div(f, g, K)[0]
  File "/home/travis/virtualenv/python3.6.3/lib/python3.6/site-packages/sympy-1.1.2.dev0-py3.6.egg/sympy/polys/densearith.py", line 1531, in dup_div
    return dup_ff_div(f, g, K)
  File "/home/travis/virtualenv/python3.6.3/lib/python3.6/site-packages/sympy-1.1.2.dev0-py3.6.egg/sympy/polys/densearith.py", line 1454, in dup_ff_div
    raise PolynomialDivisionFailed(f, g, K)
sympy.polys.polyerrors.PolynomialDivisionFailed: couldn't reduce degree in a polynomial division algorithm when dividing [EX(2500), EX(0)] by [EX(-(-279 + 440*I)*(279 + 440*I)/271441)]. This can happen when it's not possible to detect zero in the coefficient domain. The domain of computation is EX. You may want to use a different simplification algorithm. Note that in general it's not possible to guarantee to detect zero in this domain.
```
