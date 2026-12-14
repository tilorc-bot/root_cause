# 2802: Tensor - get_matrix( ) on higher rank tensors.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#2802](https://github.com/sympy/sympy/issues/2802) |
| **State** | open |
| **Labels** | `Enhancement`, `tensor` |
| **Opened** | 2014-01-19 |
| **Updated** | 2015-04-17 |

## Body

A tensor (m, n) with data can be projected to a `(sum(dim_m), sum(dim_n))` matrix.

http://en.wikipedia.org/wiki/Multilinear_map#Relation_to_tensor_products

It would be great to also have a parsing algorithm which recollects data from such matrices.

