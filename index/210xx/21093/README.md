# 21093: Integer division operation yields float

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21093](https://github.com/sympy/sympy/issues/21093) |
| **State** | open |
| **Labels** | `utilities.lambdify` |
| **Opened** | 2021-03-15 |
| **Updated** | 2021-03-23 |

## Body

```python
import sympy
import numpy

i = sympy.var('i', integer=True)

# lambdify function with integer division (//)
f = i // 3
lf = sympy.lambdify(i, f, modules='numpy')

# map to array of integers
lf(numpy.arange(0, 10, dtype='int64'))
```
while the integer division is correctly done with `floor` and `/`, this gives an array of floats (`array([0., 0., 0., 1., 1., 1., 2., 2., 2., 3.])`), but I would expect an array of integers (`array([0, 0, 0, 1, 1, 1, 2, 2, 2, 3])`) as `i` is an integer, `//` gives an integer and the input datatype is also an integer. Is there anyway to force returned types?
