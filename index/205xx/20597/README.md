# 20597: RecursionError in gcd for unevaluated Mul func with integer args

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20597](https://github.com/sympy/sympy/issues/20597) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2020-12-13 |
| **Updated** | 2021-01-08 |

## Body

Spotted this earlier. I have workaround by just pre-evaluating before running gcd.

```python
>>> import sympy as sp
>>> sp.gcd(sp.Mul(2, 3, evaluate=False), 2)
---------------------------------------------------------------------------
PolificationFailed                        Traceback (most recent call last)
.../.venv/lib/python3.7/site-packages/sympy/polys/polytools.py in gcd(f, g, *gens, **args)
   5277     try:
-> 5278         (F, G), opt = parallel_poly_from_expr((f, g), *gens, **args)
   5279 

.../.venv/lib/python3.7/site-packages/sympy/polys/polytools.py in parallel_poly_from_expr(exprs, *gens, **args)
   4311     opt = options.build_options(gens, args)
-> 4312     return _parallel_poly_from_expr(exprs, opt)
   4313 

.../.venv/lib/python3.7/site-packages/sympy/polys/polytools.py in _parallel_poly_from_expr(exprs, opt)
   4366     if not opt.gens:
-> 4367         raise PolificationFailed(opt, origs, exprs, True)
   4368 

PolificationFailed: can't construct polynomials from 2*3, 2

During handling of the above exception, another exception occurred:

<stack repeats then eventually...>

RecursionError: maximum recursion depth exceeded
```

Using another operator works fine:

```python
>>> sp.gcd(sp.Pow(2, 3, evaluate=False), 2)
2
```
