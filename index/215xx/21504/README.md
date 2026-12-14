# 21504: Laplace transform of a Matrix with condition tuples in the matrix is deprecated

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21504](https://github.com/sympy/sympy/issues/21504) |
| **State** | open |
| **Labels** | `Deprecation Removal`, `integrals`, `matrices` |
| **Opened** | 2021-05-22 |
| **Updated** | 2022-02-02 |

## Body

This deprecation issue arises from #21496

The Laplace transform function ben return conditions or not depending in the `noconds` argument:
```python
In [5]: laplace_transform(1, t, z)
Out[5]: 
⎛1         ⎞
⎜─, 0, True⎟
⎝z         ⎠

In [6]: laplace_transform(1, t, z, noconds=True)
Out[6]: 
1
─
z
```
In SymPy 1.8 the Laplace transform of a Matrix has the conditions as part of tuples in the Matrix:
```python
In [7]: laplace_transform(eye(2), t, z)
Out[7]: 
⎡⎛1         ⎞                ⎤
⎢⎜─, 0, True⎟   (0, -∞, True)⎥
⎢⎝z         ⎠                ⎥
⎢                            ⎥
⎢               ⎛1         ⎞ ⎥
⎢(0, -∞, True)  ⎜─, 0, True⎟ ⎥
⎣               ⎝z         ⎠ ⎦
```
This is nonsensical as a matrix of tuples doesn't have any mathematical meaning. This behavior is deprecated in SymPy 1.9:
```python
In [1]: laplace_transform(eye(2), t, z)
/Users/enojb/current/sympy/sympy/sympy/integrals/transforms.py:1201: SymPyDeprecationWarning: 

laplace_transform of a Matrix with noconds=False (default) has been
deprecated since SymPy 1.9. Use the option legacy_matrix=False to get
the new behaviour instead. See
https://github.com/sympy/sympy/issues/21504 for more info.

  SymPyDeprecationWarning(
/Users/enojb/current/sympy/sympy/sympy/matrices/dense.py:320: SymPyDeprecationWarning: 

non-Expr objects in a Matrix has been deprecated since SymPy 1.9. Use
list of lists, TableForm or some other data structure instead. See
https://github.com/sympy/sympy/issues/21497 for more info.

  SymPyDeprecationWarning(
Out[1]: 
⎡⎛1         ⎞                ⎤
⎢⎜─, 0, True⎟   (0, -∞, True)⎥
⎢⎝z         ⎠                ⎥
⎢                            ⎥
⎢               ⎛1         ⎞ ⎥
⎢(0, -∞, True)  ⎜─, 0, True⎟ ⎥
⎣               ⎝z         ⎠ ⎦
```
Instead the `legacy_matrix=False` argument can be used to override this behavior:
```python
In [2]: laplace_transform(eye(2), t, z, legacy_matrix=False)
Out[2]: 
⎛⎡1   ⎤         ⎞
⎜⎢─  0⎥         ⎟
⎜⎢z   ⎥         ⎟
⎜⎢    ⎥, 0, True⎟
⎜⎢   1⎥         ⎟
⎜⎢0  ─⎥         ⎟
⎝⎣   z⎦         ⎠
```
This returns a matrix along with convergence conditions for the matrix as a whole.

The behaviour of `legacy_matrix=False` will be made the default in a future version of SymPy. It can be enabled now using `legacy_matrix=False` which will continue to work in future SymPy versions. This change does not effect cases where `noconds=True` is used.
