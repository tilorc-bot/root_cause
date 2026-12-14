# 27580: sp.diff() gives incorrect result when expression contains non-commuting operators

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27580](https://github.com/sympy/sympy/issues/27580) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-02-10 |
| **Updated** | 2025-02-11 |

## Body

```
from __future__ import annotations

import sympy as sp
from sympy.physics.secondquant import CreateBoson, Dagger

t = sp.Symbol("t")
alpha = sp.Symbol("alpha")
a = CreateBoson(0)
A = alpha * a + Dagger(alpha * a)

expA = sp.exp(A)  # Exponential of non-commutative operator A
derivative = sp.diff(expA, alpha)  # Compute derivative

# e^{\alpha {b^\dagger_{0}} - \overline{\alpha} b_{0}} \left(- \frac{d}{d \alpha} \overline{\alpha} b_{0} + {b^\dagger_{0}}\right)
sp.print_latex(derivative)
```

This result is wrong - since a and a^Dagger are non-commuting operators. If diff() does not support operators, then it should fail rather than produce the incorrect result
