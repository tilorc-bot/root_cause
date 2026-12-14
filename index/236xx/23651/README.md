# 23651:  sympy.vector missing gradient of vector and divergence of dyadic

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23651](https://github.com/sympy/sympy/issues/23651) |
| **State** | open |
| **Labels** | `vector` |
| **Opened** | 2022-06-19 |
| **Updated** | 2022-06-21 |

## Body

the function gradient  `from sympy.vector import gradient` only works on scalar fields, it is missing the gradient of vector. Besides that, the divergence `from sympy.vector import divergence` only works on vectors, it is missing the divergence of dyadics.
