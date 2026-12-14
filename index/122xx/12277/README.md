# 12277: Use mpmath to compute numerical SVD (for Matrix of Floats)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12277](https://github.com/sympy/sympy/issues/12277) |
| **State** | open |
| **Labels** | `Enhancement`, `floats`, `matrices` |
| **Opened** | 2017-03-09 |
| **Updated** | 2019-07-18 |

## Body

If a Matrix has only Floats in it, and user wants the SVD, we could call `mpmath.svd` instead.

I assume (but haven't checked) that mpmath uses a numerically stable algorithm (being primarily a numerical package).  It also does the singular vectors and supports both "full and economy size" SVD.

This should also be done if the matrix had a mix of Floats and Integers.  Perhaps using this logic:
````
is_Float_matrix = (any([x.is_Float for x in A]) and all([x.is_Float or x.is_Integer for x in A]))
````

@siefkenj have you thought about doing this?  We could do this for LU and QR as well.  Should be easier than implementing numerically stable algorithms in SymPy...  
