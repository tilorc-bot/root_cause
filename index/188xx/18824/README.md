# 18824: incorrect lambdify of constant times dot product

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18824](https://github.com/sympy/sympy/issues/18824) |
| **State** | open |
| **Labels** | `utilities.lambdify` |
| **Opened** | 2020-03-10 |
| **Updated** | 2020-07-13 |

## Body

The following code:

```
import numpy as np
import sympy

x = sympy.MatrixSymbol('x', 3, 1)
H = 0.5 * x.T * x
fn = sympy.lambdify(x, H, 'numpy')
print(fn(np.ones(3)))
````

throws this error:

```
AttributeError: 'numpy.float64' object has no attribute 'dot'
```

The problem is that the lambdified `x.T * x` gives a scalar, which doesn't have a `dot` method. Likewise, you can trigger the same problem with this code:

```
n = 1
x = MatrixSymbol('x', n, n)
y = MatrixSymbol('y', n, n)
z = MatrixSymbol('z', n, n)
f = lambdify((x, y, z), x*y*z)
a = np.ones(1)
f(a, a, a)
```

This is a different problem from #15827 but the two are similar. As discussed with @asmeurer this could be fixed by using `np.dot` instead of the arrays `.dot` method.
