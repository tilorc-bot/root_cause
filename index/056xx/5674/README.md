# 5674: sqf_part should work without generators in the constant case

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5674](https://github.com/sympy/sympy/issues/5674) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `polys` |
| **Opened** | 2011-07-20 |
| **Updated** | 2021-11-19 |

## Body

```
In [2]: sqf_part(4)
---------------------------------------------------------------------------
ComputationFailed                         Traceback (most recent call last)

/Users/aaronmeurer/Documents/python/sympy/sympy-scratch/<ipython console> in <module>()

/Users/aaronmeurer/Documents/python/sympy/sympy-scratch/sympy/polys/polytools.pyc in sqf_part(f, *gens, **args)
   4788         F, opt = poly_from_expr(f, *gens, **args)
   4789     except PolificationFailed, exc:
-> 4790         raise ComputationFailed('sqf_part', 1, exc)
   4791 
   4792     result = F.sqf_part()

ComputationFailed: sqf_part(4) failed without generators

But sqf_list works:

In [3]: sqf_list(4)
Out[3]: (4, [])
```

Original issue for #5674: http://code.google.com/p/sympy/issues/detail?id=2575
Original author: https://code.google.com/u/asmeurer@gmail.com/
Original owner: https://code.google.com/u/asmeurer@gmail.com/

