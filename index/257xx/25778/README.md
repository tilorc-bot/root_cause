# 25778: lambdify passes the wrong arguments to numpy.log

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25778](https://github.com/sympy/sympy/issues/25778) |
| **State** | open |
| **Labels** | `utilities.lambdify` |
| **Opened** | 2023-10-09 |
| **Updated** | 2023-10-19 |

## Body

```py
import numpy as np
import sympy as sp
from sympy.parsing.latex import parse_latex

expr = parse_latex(r"\ln(x)")
func = sp.lambdify('x', expr, 'numpy')
x_vals = np.linspace(0.1, 10, 400)
y_vals = func(x_vals)
```

```
TypeError: return arrays must be of ArrayType
```

I think it should be doing `np.math.log` where it is currently doing `np.log`.
