# 2523: PurePoly doesn't play well with simplify

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#2523](https://github.com/sympy/sympy/issues/2523) |
| **State** | open |
| **Labels** | `Could Close`, `polys`, `simplify` |
| **Opened** | 2013-10-08 |
| **Updated** | 2021-11-19 |

## Body

```
from sympy import simplify, Matrix, Symbol
a = Symbol('a')
m = Matrix([
           [a,    0],
           [0, -2 * a]])
x = Symbol('x')
char_poly = m.charpoly(x)
```

Now this is OK.

```
simplify(char_poly.subs(x, a))
```

But this is not.

```
simplify(char_poly.subs(x, -2 * a))
```

which gives the following error

```
Traceback (most recent call last):
  File "/Users/taylansengul/projects/python/d.py", line 8, in <module>
    simplify(char_poly.subs(x, -2 * a))
  File "/usr/local/lib/python2.7/site-packages/sympy/simplify/simplify.py", line 3676, in simplify
    _e = cancel(expr)
  File "/usr/local/lib/python2.7/site-packages/sympy/polys/polytools.py", line 5944, in cancel
    f = factor_terms(f, radical=True)
  File "/usr/local/lib/python2.7/site-packages/sympy/core/exprtools.py", line 979, in factor_terms
    return do(expr)
  File "/usr/local/lib/python2.7/site-packages/sympy/core/exprtools.py", line 975, in do
    *[do(a) for a in p.args])
  File "/usr/local/lib/python2.7/site-packages/sympy/polys/polytools.py", line 95, in __new__
    return cls._from_expr(rep, opt)
  File "/usr/local/lib/python2.7/site-packages/sympy/polys/polytools.py", line 205, in _from_expr
    rep, opt = _dict_from_expr(rep, opt)
  File "/usr/local/lib/python2.7/site-packages/sympy/polys/polyutils.py", line 329, in _dict_from_expr
    rep, gens = _dict_from_expr_no_gens(expr, opt)
  File "/usr/local/lib/python2.7/site-packages/sympy/polys/polyutils.py", line 274, in _dict_from_expr_no_gens
    (poly,), gens = _parallel_dict_from_expr_no_gens((expr,), opt)
  File "/usr/local/lib/python2.7/site-packages/sympy/polys/polyutils.py", line 235, in _parallel_dict_from_expr_no_gens
    raise GeneratorsNeeded("specify generators to give %s a meaning" % arg)
sympy.polys.polyerrors.GeneratorsNeeded: specify generators to give 0 a meaning
```

