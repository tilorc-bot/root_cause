# 12870: Random test failure in hyperexpand

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12870](https://github.com/sympy/sympy/issues/12870) |
| **State** | open |
| **Labels** | `Testing`, `polys` |
| **Opened** | 2017-07-02 |
| **Updated** | 2019-03-06 |

## Body

```
________________________________________________________________________________
__________ sympy/simplify/tests/test_hyperexpand.py:test_partial_simp __________
  File "/home/travis/virtualenv/python3.3.5/lib/python3.3/site-packages/sympy/simplify/tests/test_hyperexpand.py", line 636, in test_partial_simp
    hyperexpand(hyper([3], [1, d, e], z)), hyper([3], [1, d, e], z), z)
  File "/home/travis/virtualenv/python3.3.5/lib/python3.3/site-packages/sympy/simplify/hyperexpand.py", line 2473, in hyperexpand
    return f.replace(hyper, do_replace).replace(meijerg, do_meijer)
  File "/home/travis/virtualenv/python3.3.5/lib/python3.3/site-packages/sympy/core/basic.py", line 1407, in replace
    rv = bottom_up(self, rec_replace, atoms=True)
  File "/home/travis/virtualenv/python3.3.5/lib/python3.3/site-packages/sympy/simplify/simplify.py", line 999, in bottom_up
    rv = F(rv)
  File "/home/travis/virtualenv/python3.3.5/lib/python3.3/site-packages/sympy/core/basic.py", line 1392, in rec_replace
    new = _value(expr, result)
  File "/home/travis/virtualenv/python3.3.5/lib/python3.3/site-packages/sympy/core/basic.py", line 1335, in <lambda>
    _value = lambda expr, result: value(*expr.args)
  File "/home/travis/virtualenv/python3.3.5/lib/python3.3/site-packages/sympy/simplify/hyperexpand.py", line 2462, in do_replace
    r = _hyperexpand(Hyper_Function(ap, bq), z, rewrite=rewrite)
  File "/home/travis/virtualenv/python3.3.5/lib/python3.3/site-packages/sympy/simplify/hyperexpand.py", line 2041, in _hyperexpand
    r = carryout_plan(formula, ops) + p
  File "/home/travis/virtualenv/python3.3.5/lib/python3.3/site-packages/sympy/simplify/hyperexpand.py", line 1962, in carryout_plan
    make_derivative_operator(f.M.subs(f.z, z0), z0))
  File "/home/travis/virtualenv/python3.3.5/lib/python3.3/site-packages/sympy/simplify/hyperexpand.py", line 1495, in apply_operators
    res = o.apply(res, op)
  File "/home/travis/virtualenv/python3.3.5/lib/python3.3/site-packages/sympy/simplify/hyperexpand.py", line 974, in apply
    diffs.append(op(diffs[-1]))
  File "/home/travis/virtualenv/python3.3.5/lib/python3.3/site-packages/sympy/simplify/hyperexpand.py", line 1483, in doit
    r = r.applyfunc(make_simp(z))
  File "/home/travis/virtualenv/python3.3.5/lib/python3.3/site-packages/sympy/matrices/common.py", line 1548, in applyfunc
    return self._eval_applyfunc(f)
  File "/home/travis/virtualenv/python3.3.5/lib/python3.3/site-packages/sympy/matrices/common.py", line 1488, in _eval_applyfunc
    out = self._new(self.rows, self.cols, [f(x) for x in self])
  File "/home/travis/virtualenv/python3.3.5/lib/python3.3/site-packages/sympy/matrices/common.py", line 1488, in <listcomp>
    out = self._new(self.rows, self.cols, [f(x) for x in self])
  File "/home/travis/virtualenv/python3.3.5/lib/python3.3/site-packages/sympy/simplify/hyperexpand.py", line 467, in simp
    c, numer, denom = poly(numer, z).cancel(poly(denom, z))
  File "/home/travis/virtualenv/python3.3.5/lib/python3.3/site-packages/sympy/polys/polytools.py", line 3646, in cancel
    result = F.cancel(G, include=include)
  File "/home/travis/virtualenv/python3.3.5/lib/python3.3/site-packages/sympy/polys/polyclasses.py", line 680, in cancel
    cF, cG, F, G = dmp_cancel(F, G, lev, dom, include=False)
  File "/home/travis/virtualenv/python3.3.5/lib/python3.3/site-packages/sympy/polys/euclidtools.py", line 1874, in dmp_cancel
    _, p, q = dmp_inner_gcd(f, g, u, K)
  File "/home/travis/virtualenv/python3.3.5/lib/python3.3/site-packages/sympy/polys/euclidtools.py", line 1588, in dmp_inner_gcd
    return dup_inner_gcd(f, g, K)
  File "/home/travis/virtualenv/python3.3.5/lib/python3.3/site-packages/sympy/polys/euclidtools.py", line 1520, in dup_inner_gcd
    return dup_ff_prs_gcd(f, g, K)
  File "/home/travis/virtualenv/python3.3.5/lib/python3.3/site-packages/sympy/polys/euclidtools.py", line 1038, in dup_ff_prs_gcd
    cff = dup_quo(f, h, K)
  File "/home/travis/virtualenv/python3.3.5/lib/python3.3/site-packages/sympy/polys/densearith.py", line 1575, in dup_quo
    return dup_div(f, g, K)[0]
  File "/home/travis/virtualenv/python3.3.5/lib/python3.3/site-packages/sympy/polys/densearith.py", line 1531, in dup_div
    return dup_ff_div(f, g, K)
  File "/home/travis/virtualenv/python3.3.5/lib/python3.3/site-packages/sympy/polys/densearith.py", line 1454, in dup_ff_div
    raise PolynomialDivisionFailed(f, g, K)
sympy.polys.polyerrors.PolynomialDivisionFailed: couldn't reduce degree in a polynomial division algorithm when dividing [EX(625), EX(0)] by [EX(-(-105 + 208*I)*(105 + 208*I)/54289)]. This can happen when it's not possible to detect zero in the coefficient domain. The domain of computation is EX. You may want to use a different simplification algorithm. Note that in general it's not possible to guarantee to detect zero in this domain.
```

See https://travis-ci.org/sympy/sympy/jobs/249287570. Here's the test header

```
============================= test process starts ==============================
executable:         /home/travis/virtualenv/python3.3.5/bin/python  (3.3.5-final-0) [CPython]
architecture:       64-bit
cache:              yes
ground types:       python 
random seed:        33216068
hash randomization: on (PYTHONHASHSEED=2719050683)
split:              4/4
```
