# 9725: lambdify'd results of jacobian() and hessian() do not broadcast correctly

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9725](https://github.com/sympy/sympy/issues/9725) |
| **State** | open |
| **Labels** | `utilities.lambdify` |
| **Opened** | 2015-07-24 |
| **Updated** | 2019-03-21 |

## Body

This example only works in master because you need `NumPyPrinter`.

``` python
import sympy
from sympy.printing.lambdarepr import NumPyPrinter
import numpy as np

func = sympy.Symbol('y') * sympy.Symbol('x')**2

xy = np.random.rand(10, 12, 2)

gradient = sympy.Matrix([func]).jacobian([sympy.Symbol('x'), sympy.Symbol('y')])
grad_func = sympy.lambdify(tuple([sympy.Symbol('x'), sympy.Symbol('y')]), gradient, 
    printer=NumPyPrinter)
grad_result = grad_func(*xy.T)
assert grad_result.dtype == 'float' # ok because no gradient element is zero
hess = sympy.hessian(func, [sympy.Symbol('x'), sympy.Symbol('y')])
hess_func = sympy.lambdify(tuple([sympy.Symbol('x'), sympy.Symbol('y')]), hess, 
    printer=NumPyPrinter)
hess_result = hess_func(*xy.T)
print(hess_result)
assert hess_result.dtype == 'float' # AssertionError because dtype is object
```

This happens because the second derivative of `func` with respect to `y` twice is analytically zero, so the returned array includes an element which is just a scalar `0` rather than an `array` broadcast to the shape of the input.

Workarounds I've been using include manually fixing the elements and recasting to the correct dtype, as well as adding a numerically negligible factor to `func` which guarantees that no second derivative is ever zero.

@asmeurer @jcrist 

