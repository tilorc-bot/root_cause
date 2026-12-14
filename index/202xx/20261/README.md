# 20261: Easy creation of parameterized/special/named matrices

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20261](https://github.com/sympy/sympy/issues/20261) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2020-10-14 |
| **Updated** | 2020-10-17 |

## Body

It would be rather convenient if there existed methods to easily create matrices with special structure, e.g., Toeplitz, Vandermonde, and Moore matrices. Not sure where these should go though. `matrices.expressions`?

For example:

``` 
>>> vandermonde([x, y, z], 4)

[ 1  x  x**2 x**3]
[ 1  y  y**2 y**3]
[ 1  z  z**2 z**3]

>>> moore([x, y, z], q, 3)

[ x  x**q x**q**2]
[ y  y**q y**q**2]
[ z  z**q z**q**2]

>>> toeplitz([x, y, z], symmetric=True)

[ x  y  z ]
[ y  x  y ]
[ z  y  x ]
```
Where the first argument ideally is any iterable.

Possibly one should use the capitalized/class version of them and only return the above explicit matrices when calling `as_explicit`. That would require finding a good representation of them though.

