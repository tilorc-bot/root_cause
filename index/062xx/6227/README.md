# 6227: Sum and Product manipulations

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6227](https://github.com/sympy/sympy/issues/6227) |
| **State** | open |
| **Labels** | `Enhancement`, `concrete`, `imported` |
| **Opened** | 2012-03-05 |
| **Updated** | 2021-12-01 |

## Body

```
In a similar vein to issue 5396 , we should have functions to make it easy to combine and generally manipulate summations and products.   Examples would be 

- Addition of two sums with the same limits
- Addition of two sums with different limits (like Sum(i, (i, 0, k)) + Sum(i, (i, k, m)))
- Change of index
- Product of Sums
- Reorder multiple sums or products
- Reverse order of limits
- The inverse of any of the above rules
```

Original issue for #6227: http://code.google.com/p/sympy/issues/detail?id=3128
Original author: https://code.google.com/u/asmeurer@gmail.com/
Referenced issues: #5396

