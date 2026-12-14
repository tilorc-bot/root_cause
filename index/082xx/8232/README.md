# 8232: Sum((-1)**n*tan(pi/(n - 2)), (n, 1, oo)).n() TypeError

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8232](https://github.com/sympy/sympy/issues/8232) |
| **State** | open |
| **Labels** | `concrete`, `core.evalf` |
| **Opened** | 2014-10-12 |
| **Updated** | 2019-08-05 |

## Body

<pre>
In [14]: Sum((-1)**n*tan(pi/(n - 2)), (n, 1, oo)).n()
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
/Users/admin/workspace/kr/env/lib/python2.7/site-packages/django/core/management/commands/shell.pyc in <module>()
----> 1 Sum((-1)**n*tan(pi/(n - 2)), (n, 1, oo)).n()

/Users/admin/workspace/kr/env/src/sympy/sympy/core/evalf.pyc in evalf(self, n, subs, maxn, chop, strict, quad, verbose)
   1324             options['quad'] = quad
   1325         try:
-> 1326             result = evalf(self, prec + 4, options)
   1327         except NotImplementedError:
   1328             # Fall back to the ordinary evalf

/Users/admin/workspace/kr/env/src/sympy/sympy/core/evalf.pyc in evalf(x, prec, options)
   1218     try:
   1219         rf = evalf_table[x.func]
-> 1220         r = rf(x, prec, options)
   1221     except KeyError:
   1222         try:

/Users/admin/workspace/kr/env/src/sympy/sympy/core/evalf.pyc in evalf_sum(expr, prec, options)
   1130             m = n = 2**i * prec
   1131             s, err = expr.euler_maclaurin(m=m, n=n, eps=eps,
-> 1132                 eval_integral=False)
   1133             err = err.evalf()
   1134             if err <= eps:

/Users/admin/workspace/kr/env/src/sympy/sympy/concrete/summations.pyc in euler_maclaurin(self, m, n, eps, eval_integral)
    301                 for k in range(1, m):
    302                     term = f.subs(i, a + k)
--> 303                     if abs(term.evalf(3)) < eps:
    304                         return s, abs(term)
    305                     s += term

/Users/admin/workspace/kr/env/src/sympy/sympy/core/relational.pyc in __nonzero__(self)
    106
    107     def __nonzero__(self):
--> 108         raise TypeError("symbolic boolean expression has no truth value.")
    109
    110     __bool__ = __nonzero__

TypeError: symbolic boolean expression has no truth value.
</pre>

