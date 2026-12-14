# 6470: More thought needed on Order() and complex variables

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6470](https://github.com/sympy/sympy/issues/6470) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `polys` |
| **Opened** | 2012-08-23 |
| **Updated** | 2015-04-17 |

## Body

```
...and possibly other methods:

In [1]: conjugate(1+x+Order(x**2))

results in NotImplementedError: 
The _eval_nseries method should be added to <class
'sympy.core.function.Subs'> to give terms up to O(x**n) at x=0 from
the positive direction so it is available when nseries calls it.
```

Original issue for #6470: http://code.google.com/p/sympy/issues/detail?id=3371
Original author: https://code.google.com/u/102137482174297837682/
Original owner: https://code.google.com/u/102137482174297837682/

