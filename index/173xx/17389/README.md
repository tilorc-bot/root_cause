# 17389: Casting an array to a matrix with the constructor has a problem

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17389](https://github.com/sympy/sympy/issues/17389) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2019-08-12 |
| **Updated** | 2019-08-12 |

## Body

In order to cast a two dimension `Array` to a `Matrix`, there is an implemented funciton `tomatrix()` in `Array` module. However, if we pass directly the sympy's `Array` to the constructor of `Matrix`, there will be a little problem:
```python
>>> from sympy import Array, MutableDenseMatrix
>>> a = Array(range(24)).reshape(2, 3, 4)
>>> b = MutableDenseMatrix(a)
>>> b
IndexError: list index out of range
```
I think that the object `b` should not be successfully initialized in the first place because the rank of `a`  is 3. Maybe adding a case in the constructor of `Matrix` about `Array` objects and calling the `tomatrix()` function will help.
