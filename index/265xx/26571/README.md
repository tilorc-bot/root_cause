# 26571: integrate((x**8+1)**(-1/2),x) raises _CoeffExpValueError 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26571](https://github.com/sympy/sympy/issues/26571) |
| **State** | open |
| **Labels** | `core`, `integrals.meijerg` |
| **Opened** | 2024-05-07 |
| **Updated** | 2024-07-12 |

## Body

With sympy version 1.12, this code:
```
from sympy import symbols, integrate
x = symbols('x')
integrate((x**8+1)**(-1/2), x)
```
raises a _CoeffExpValueError.  The full trace is shown below.  Maple gives `x*hypergeom([1/8, 1/2], [9/8], -x^8)` as the value of this integral.

```
---------------------------------------------------------------------------
_CoeffExpValueError                       Traceback (most recent call last)
Cell In[1], [line 3](vscode-notebook-cell:?execution_count=1&line=3)
      [1](vscode-notebook-cell:?execution_count=1&line=1) from sympy import symbols, integrate
      [2](vscode-notebook-cell:?execution_count=1&line=2) x = symbols('x')
----> [3](vscode-notebook-cell:?execution_count=1&line=3) integrate((x**8+1)**(-1/2), x)

File c:\Program Files\Python311\Lib\site-packages\sympy\integrals\integrals.py:1567, in integrate(meijerg, conds, risch, heurisch, manual, *args, **kwargs)
   [1564](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/integrals/integrals.py:1564) integral = Integral(*args, **kwargs)
   [1566](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/integrals/integrals.py:1566) if isinstance(integral, Integral):
-> [1567](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/integrals/integrals.py:1567)     return integral.doit(**doit_flags)
   [1568](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/integrals/integrals.py:1568) else:
   [1569](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/integrals/integrals.py:1569)     new_args = [a.doit(**doit_flags) if isinstance(a, Integral) else a
   [1570](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/integrals/integrals.py:1570)         for a in integral.args]

File c:\Program Files\Python311\Lib\site-packages\sympy\integrals\integrals.py:612, in Integral.doit(self, **hints)
    [610](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/integrals/integrals.py:610)     antideriv = None
    [611](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/integrals/integrals.py:611) else:
--> [612](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/integrals/integrals.py:612)     antideriv = self._eval_integral(
    [613](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/integrals/integrals.py:613)         function, xab[0], **eval_kwargs)
    [614](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/integrals/integrals.py:614)     if antideriv is None and meijerg is True:
    [615](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/integrals/integrals.py:615)         ret = try_meijerg(function, xab)

File c:\Program Files\Python311\Lib\site-packages\sympy\integrals\integrals.py:1098, in Integral._eval_integral(self, f, x, meijerg, risch, manual, heurisch, conds, final)
   [1095](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/integrals/integrals.py:1095) if meijerg is not False and h is None:
   [1096](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/integrals/integrals.py:1096)     # rewrite using G functions
   [1097](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/integrals/integrals.py:1097)     try:
-> [1098](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/integrals/integrals.py:1098)         h = meijerint_indefinite(g, x)
   [1099](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/integrals/integrals.py:1099)     except NotImplementedError:
   [1100](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/integrals/integrals.py:1100)         _debug('NotImplementedError from meijerint_definite')

File c:\Program Files\Python311\Lib\site-packages\sympy\integrals\meijerint.py:1668, in meijerint_indefinite(f, x)
   [1666](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/integrals/meijerint.py:1666) results = []
   [1667](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/integrals/meijerint.py:1667) for a in sorted(_find_splitting_points(f, x) | {S.Zero}, key=default_sort_key):
-> [1668](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/integrals/meijerint.py:1668)     res = _meijerint_indefinite_1(f.subs(x, x + a), x)
   [1669](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/integrals/meijerint.py:1669)     if not res:
   [1670](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/integrals/meijerint.py:1670)         continue

File c:\Program Files\Python311\Lib\site-packages\sympy\integrals\meijerint.py:1694, in _meijerint_indefinite_1(f, x)
   [1691](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/integrals/meijerint.py:1691) _debug('Trying to compute the indefinite integral of', f, 'wrt', x)
   [1692](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/integrals/meijerint.py:1692) from sympy.simplify import hyperexpand, powdenest
-> [1694](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/integrals/meijerint.py:1694) gs = _rewrite1(f, x)
   [1695](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/integrals/meijerint.py:1695) if gs is None:
   [1696](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/integrals/meijerint.py:1696)     # Note: the code that calls us will do expand() and try again
   [1697](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/integrals/meijerint.py:1697)     return None

File c:\Program Files\Python311\Lib\site-packages\sympy\integrals\meijerint.py:1618, in _rewrite1(f, x, recursive)
   [1610](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/integrals/meijerint.py:1610) """
   [1611](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/integrals/meijerint.py:1611) Try to rewrite ``f`` using a (sum of) single G functions with argument a*x**b.
   [1612](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/integrals/meijerint.py:1612) Return fac, po, g such that f = fac*po*g, fac is independent of ``x``.
   (...)
   [1615](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/integrals/meijerint.py:1615) Return None on failure.
   [1616](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/integrals/meijerint.py:1616) """
   [1617](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/integrals/meijerint.py:1617) fac, po, g = _split_mul(f, x)
-> [1618](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/integrals/meijerint.py:1618) g = _rewrite_single(g, x, recursive)
   [1619](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/integrals/meijerint.py:1619) if g:
   [1620](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/integrals/meijerint.py:1620)     return fac, po, g[0], g[1]

File c:\Program Files\Python311\Lib\site-packages\sympy\core\cache.py:72, in __cacheit.<locals>.func_wrapper.<locals>.wrapper(*args, **kwargs)
     [69](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/core/cache.py:69) @wraps(func)
     [70](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/core/cache.py:70) def wrapper(*args, **kwargs):
     [71](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/core/cache.py:71)     try:
---> [72](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/core/cache.py:72)         retval = cfunc(*args, **kwargs)
     [73](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/core/cache.py:73)     except TypeError as e:
     [74](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/core/cache.py:74)         if not e.args or not e.args[0].startswith('unhashable type:'):

File c:\Program Files\Python311\Lib\site-packages\sympy\integrals\meijerint.py:1523, in _rewrite_single(f, x, recursive)
   [1521](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/integrals/meijerint.py:1521) res = []
   [1522](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/integrals/meijerint.py:1522) for fac, g in terms:
-> [1523](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/integrals/meijerint.py:1523)     r1 = _get_coeff_exp(unpolarify(fac.subs(subs).subs(z, x),
   [1524](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/integrals/meijerint.py:1524)                                    exponents_only=True), x)
   [1525](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/integrals/meijerint.py:1525)     try:
   [1526](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/integrals/meijerint.py:1526)         g = g.subs(subs).subs(z, x)

File c:\Program Files\Python311\Lib\site-packages\sympy\integrals\meijerint.py:350, in _get_coeff_exp(expr, x)
    [348](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/integrals/meijerint.py:348)     return c, S.One
    [349](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/integrals/meijerint.py:349) else:
--> [350](file:///C:/Program%20Files/Python311/Lib/site-packages/sympy/integrals/meijerint.py:350)     raise _CoeffExpValueError('expr not of form a*x**b: %s' % expr)

_CoeffExpValueError: expr not of form a*x**b: 0.564189583547756
```
