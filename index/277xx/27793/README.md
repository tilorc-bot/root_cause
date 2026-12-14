# 27793: Inverse Laplace transform PolynomialError: only univariate polynomials are allowed

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27793](https://github.com/sympy/sympy/issues/27793) |
| **State** | open |
| **Labels** | `integrals.transforms`, `polys` |
| **Opened** | 2025-03-19 |
| **Updated** | 2025-03-25 |

## Body

I'm trying to take the inverse Laplace of this:

```
import sympy as sp

s, t = sp.symbols('s t', real=True, positive=True)
F_s = (80*s**5 + 200*s**4 + 160000*s**3 + 300000*s**2 + 80000000*s + 100000000)/(8*s**6 + 22*s**5 + 16025*s**4 + 33050*s**3 + 8015000*s**2 + 11000000*s)
f_t = sp.inverse_laplace_transform(F_s, s, t)
f_t
```

but it results in `PolynomialError: only univariate polynomials are allowed`. I've tried everything I can think of to get this to work. Are there any gotchas that can get this solved?

Also, If I run 

```
F_apart = sp.apart(F_s, s, full=True)
F_apart.doit()
```

This will not produce a human readable format with complex denominators. It being in this form would still help me tremendously to do it by hand.
