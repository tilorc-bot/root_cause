# 27050: Wrong result of definite integral

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27050](https://github.com/sympy/sympy/issues/27050) |
| **State** | open |
| **Labels** | `Performance`, `integrals`, `integrals.heurisch` |
| **Opened** | 2024-09-09 |
| **Updated** | 2024-09-09 |

## Body

Consider the following code:

```
import sympy as sp

x, u = sp.symbols('x, u')

e1 = sp.sqrt(1 - x**2)
e2 = 1 + x**2

expr = e1 / e2

I = sp.Integral(expr, (x, -1, 1))

expr_s = (expr.subs(x, sp.sin(u))* sp.diff(sp.sin(u), u)).simplify()

sp.integrate(expr_s, (u, -sp.pi/2, sp.pi/2)).simplify()
```

which returns zero as result. This result is wrong, as the correct one is:

$$\left( \sqrt{2} - 1\right) \pi.$$

I am not sure whether the issue emerges from `integrate` or `simplify`.
