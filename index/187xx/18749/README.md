# 18749: polys: Berlekamp factorization failure

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18749](https://github.com/sympy/sympy/issues/18749) |
| **State** | open |
| **Labels** | `matrices`, `polys` |
| **Opened** | 2020-03-01 |
| **Updated** | 2020-03-04 |

## Body

From https://github.com/diofant/diofant/pull/964#issuecomment-592965479.

`gf_Qbasis` is expected to find the nullspace of the matrix Q - I but its implementation is incorrect. Ideally, `nullspace` from the matrix module should be used here. However, standard matrices do currently not work well with elements of a finite field.
