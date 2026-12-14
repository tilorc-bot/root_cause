# 21613: Lambdify calling np.array on ragged arrays results in deprecationwarning

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21613](https://github.com/sympy/sympy/issues/21613) |
| **State** | open |
| **Labels** | `utilities.lambdify` |
| **Opened** | 2021-06-14 |
| **Updated** | 2021-12-21 |

## Body

Sympy seems to call `np.array()` on the output of sp.lambdify in the case of the longer code below, resulting in a deprecationwarning. The jacobian (`J`) is an array of `[df/da, df/db]`, which in this case includes a dimension size of 1 -> `[df/da, df/db] = [x, 1]`. 

```python
import numpy as np
import sympy as sp
from sympy.abc import a,b,x

symbols = (a, b)
f = a*x + b
m = sp.Matrix([f])

J = m.jacobian(symbols)
lamb = sp.lambdify((x, *symbols), J)

xi = np.arange(10)
y = lamb(xi, 1,2)
----------------------------
<lambdifygenerated-2>:2: VisibleDeprecationWarning: Creating an ndarray from ragged nested sequences (which is a list-or-tuple of lists-or-tuples-or ndarrays with different lengths or shapes) is deprecated. If you meant to do this, you must specify 'dtype=object' when creating the ndarray.
  return (array([[x, 1]]))

array([[array([0, 1, 2, 3, 4, 5, 6, 7, 8, 9]), 1]], dtype=object)
```

The lambdify expression below becomes:
```python
def J(x):
    'where x is a numpy array'
    return np.array([x, 1])
```
where the `1` isn't broadcast to the same shape that x is.

The simplest solution would be to prevent lamdify from calling `np.array()` on the final expression, which it currently seems to be doing.

It would be nice if we could do something similar to turning the above into `np.array([x, 1 * np.ones_like(x)])`, but I don't think that would be simple. One unattractive solution is to specify the `object` dtype explicitly in the lambdify code: `np.array(np.random.random((2,2)), dtype=object)`
