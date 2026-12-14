# 27271: Library lacks direct square free querying functionality

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27271](https://github.com/sympy/sympy/issues/27271) |
| **State** | open |
| **Labels** | `ntheory` |
| **Opened** | 2024-11-18 |
| **Updated** | 2024-12-20 |

## Body

I would propose as it would enhance the library to add to `sympy.ntheory` possibly under `factor` an `is_square_free(t=2)` function that more efficiently computes the t-th square-freeness of a number.

Currently the following idioms can do this but in a non-efficient manner as this can be short-circuited:
1. `all(x<t for _, x in sympy.ntheory.factorint(n).items())`
2. `sympy.ntheory.factor_.core(n, t)==n`

Additionally a `square_free_range` similar to `primerange` could be quite useful.
