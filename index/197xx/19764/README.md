# 19764: Cannot turn Sympy array to Numpy array using lambdify

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19764](https://github.com/sympy/sympy/issues/19764) |
| **State** | open |
| **Labels** | `utilities.lambdify` |
| **Opened** | 2020-07-14 |
| **Updated** | 2021-12-21 |

## Body

I try to lambdify a Sympy expression based on `Array`. In my use case, I would prefer to support arbitrary dimensions `n` of the array and ideally the input variable `x` could also be a numpy.array of dimension `m` (although this is not critical). In any case, I expect the result of calling the lambdified function to be a numpy array of dimension `n + m`, but instead a python list is returned. Here is a minimal example demonstrating the issue:

```python
from sympy import *
x = Symbol('x')
expr = Array([x, x**2])
f = lambdify('x', expressionless, modules={'Array': np.array, 'ImmutableDenseNDimArray': np.array})
f(1).__class__
```
I expect this to return `ndarray`, but the actual result is `list`. How can I achieve this without applying `np.array` after calling the function?
