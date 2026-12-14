# 17777: diag() creates a dense matrix but documentation says sparse

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17777](https://github.com/sympy/sympy/issues/17777) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2019-10-22 |
| **Updated** | 2019-10-23 |

## Body

The diag() function says it creates a sparse matrix in its documentation, and it is linked to in the "see also" of SparseMatrix, but it creates a MutableDenseMatrix object and is in dense.py. It should either be changed to return a sparse matrix, or the documentation should be modified. Probably the latter, unless there is a good reason to change it to return a sparse matrix. 
