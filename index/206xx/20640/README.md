# 20640: Multivariate polynomial division

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20640](https://github.com/sympy/sympy/issues/20640) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2020-12-21 |
| **Updated** | 2024-05-29 |

## Body

```
x, y = symbols('x y')
p = Poly(x**2+y, x, y, domain=QQ)
p0 = Poly(y, x, y, domain=QQ)
div(p, p0)  # or p.div(p0)
```

gives me 0 and `x**2 + y` as quotient and remainder respectively, whereas I was expecting 1 and `x**2`. I can get the correct result using e.g. `reduced`, but was wondering why it doesn't work using `div` on polynomials.

I have sympy 1.7.1.
