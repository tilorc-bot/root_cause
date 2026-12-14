# 27298: Wrong result when integrating Legendre Polynomial (missing case distinction)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27298](https://github.com/sympy/sympy/issues/27298) |
| **State** | open |
| **Labels** | `functions` |
| **Opened** | 2024-11-21 |
| **Updated** | 2024-11-22 |

## Body

I ask SymPy to evaluate the following integral:

$$
\int_{-1}^{1} P_l(x) dx,
$$

where $P_l$ is the Legendre polynomial of order $l$. The integral should yield 2 for $l=0$ and 0 for $l>0$. However, SymPy gives only back the result of 0 when I integrate with $l$ being an undetermined integer:

```
import sympy as sp
# SymPy version is 1.13.2

x = sp.symbols('x', real=True)
l = sp.symbols('l', integer=True)

# The following just yields a result of zero (no cases)
sp.Integral(sp.legendre(l, x), (x, -1, 1)).doit().simplify()

# The result for the polynomial of degree 0 is correct 
# when I explicitely ask for it:
sp.Integral(sp.legendre(0, x), (x, -1, 1)).doit().
```
