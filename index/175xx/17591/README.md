# 17591: LM (leading monomial) of constant value fails?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17591](https://github.com/sympy/sympy/issues/17591) |
| **State** | open |
| **Labels** | `Could Close`, `polys` |
| **Opened** | 2019-09-08 |
| **Updated** | 2025-03-03 |

## Body

```
In [6]: import sympy                                                                                                                                                                    
In [7]: sympy.__version__                                                                                                                                                               
Out[7]: '1.4'
In [15]: sympy.LM(2)                                                                                                                                                                    
---------------------------------------------------------------------------
PolificationFailed                        Traceback (most recent call last)
~/.local/lib/python3.5/site-packages/sympy/polys/polytools.py in LM(f, *gens, **args)
   4597     try:
-> 4598         F, opt = poly_from_expr(f, *gens, **args)
   4599     except PolificationFailed as exc:

~/.local/lib/python3.5/site-packages/sympy/polys/polytools.py in poly_from_expr(expr, *gens, **args)
   4261     opt = options.build_options(gens, args)
-> 4262     return _poly_from_expr(expr, opt)
   4263 

~/.local/lib/python3.5/site-packages/sympy/polys/polytools.py in _poly_from_expr(expr, opt)
   4285     if not opt.gens:
-> 4286         raise PolificationFailed(opt, orig, expr)
   4287 

PolificationFailed: can't construct a polynomial from 2

During handling of the above exception, another exception occurred:

ComputationFailed                         Traceback (most recent call last)
<ipython-input-15-a6532e297587> in <module>
----> 1 sympy.LM(2)

~/.local/lib/python3.5/site-packages/sympy/polys/polytools.py in LM(f, *gens, **args)
   4598         F, opt = poly_from_expr(f, *gens, **args)
   4599     except PolificationFailed as exc:
-> 4600         raise ComputationFailed('LM', 1, exc)
   4601 
   4602     monom = F.LM(order=opt.order)

ComputationFailed: LM(2) failed without generators
```

I would have expected this to return back `x^0 = 1`, since the "constant" `2` is really a polynomial `2 x^0`.
