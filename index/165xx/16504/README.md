# 16504: Allow matrix with shape (1, 1) to multiply any matrix shape?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16504](https://github.com/sympy/sympy/issues/16504) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2019-03-30 |
| **Updated** | 2022-01-22 |

## Body

Matrices with shape `(1, 1)` may be seen as scalars. They might be allowed to multiply any other matrix without raising `ShapeError`.

Similarly matrices of shape `(k, 1)` may also be allowed to multiply any other matrix?
