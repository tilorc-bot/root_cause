# 18801: Sympy overloads maximum numpy function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18801](https://github.com/sympy/sympy/issues/18801) |
| **State** | open |
| **Labels** | `utilities.lambdify` |
| **Opened** | 2020-03-08 |
| **Updated** | 2020-03-17 |

## Body

Hi,

I have encountered the following bug recently.

The implementation described in [#16473](https://github.com/sympy/sympy/pull/16473) overloads the maximum/minimum functions from numpy. I would like to get the componentwise maximum from two numpy arrays.

```
import sympy
from sympy import sympify, lambdify, Symbol
import numpy as np

sym_formula = sympify("maximum(a,b)")
fct = lambdify([Symbol("a"), Symbol("b")], sym_formula)

na1 = np.array([1.0, -2.0])
na2 = np.array([-1.0, 2.0])
fct(na1, na2)
```

With sympy version 1.4 this code block returned np.array([1.0, 2.0]). Since upgrading to sympy version 1.5 sympify interprets the maximum(a,b) function as a.

Is there a workaround for this behaviour?

