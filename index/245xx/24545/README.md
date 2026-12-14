# 24545: Sympy fails to simplify laplace transform of the integral of a function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24545](https://github.com/sympy/sympy/issues/24545) |
| **State** | open |
| **Labels** | `integrals.transforms` |
| **Opened** | 2023-01-18 |
| **Updated** | 2024-02-19 |

## Body

The Laplace transform the integral of a function is equal to the derivative of the laplace transform divided by $s$

$$\mathcal L_t \left[\int f(t) dt\right] = \mathcal L_t \left[\int \mathcal L_t^{-1} [F(s)] dt\right]= \mathcal L_t[ \mathcal L_t^{-1} [F(s)] / s ] = F(s) / s$$

If I try this in sympy:

```
from sympy import *

t, s = symbols("t, s")
f = Function("f")(t)

laplace_transform(Integral(f, t), t, s).simplify()
```

I get the unsimplified result as follows:

$$ \mathcal{L}_{t}\left[\int f{\left(t \right)}\, dt\right]\left(s\right)$$

Why does sympy fail to simplify this expression? How can I force it to simplify by this rule?
