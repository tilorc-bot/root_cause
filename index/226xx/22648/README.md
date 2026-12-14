# 22648: Taylor expansion with multiple terms not yielding correct simplification

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22648](https://github.com/sympy/sympy/issues/22648) |
| **State** | open |
| **Labels** | `core`, `series` |
| **Opened** | 2021-12-11 |
| **Updated** | 2022-01-03 |

## Body

I have a Milne-based numerical scheme which is mathematically defined as:

    w(t_{i+1}) = -4w(t_i) + 5w(t_{i-1}) + 2h[2f(t_i, w(t_i) + f(t_{i-1}, w_{n-1})]

I know that the local error should be `1/6 h^4 \sup x^(4)(\xi)` by Taylor expansion, where `\xi` is some intermediate point.

I'm trying to write a SymPy program which can verify this. The error is defined as the amount by which the exact solution fails to satisfy the scheme, so

```python
from sympy import Function, init_printing, series, symbols

t, h = symbols("t, h")
x = Function("x")
exact = x(t + h)
scheme = -4*x(t) + 5*x(t - h) + 2*h*(2*x(t).diff(t) + x(t).diff(t).subs(t, t - h))
error = (exact - scheme).series(h)
print(error.doit())
```

When I run this I'm met with

    -2*h**2*Derivative(x(t), (t, 2)) + h**3*Derivative(x(t), (t, 3)) - h**4*Derivative(x(t), (t, 4))/6 + h**5*Derivative(x(t), (t, 5))/20 + O(h**6)

which is not obviously the solution I expected. I'm not exactly sure if this is a bug in sympy or in my userland code, but replacing the `scheme` with forward Euler (`scheme = x(t) + x(t).diff(t)*h`) seems to yield the correct results.
