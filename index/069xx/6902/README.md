# 6902: the tensor canonicalization module does not respect conventions for expression trees

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6902](https://github.com/sympy/sympy/issues/6902) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `tensor` |
| **Opened** | 2013-05-03 |
| **Updated** | 2021-11-19 |

## Body


`args` can not be used with the classes from `tensor`. It even reimplements parts of `subs` in `substitute_indices`.


Original issue for #6902: http://code.google.com/p/sympy/issues/detail?id=3803
Original author: https://code.google.com/u/100157245271348669141/

