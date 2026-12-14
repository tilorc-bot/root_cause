# 20043: Solving an integral without manual substitution

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20043](https://github.com/sympy/sympy/issues/20043) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2020-09-03 |
| **Updated** | 2020-09-06 |

## Body

I have still not managed to figure this out after some months. I have an integral that cannot be solved with the default arguments. I need to specifically perform a substitution to find the result.

But all this is user-inputted and I will have no knowledge of the integrand. So I need to treat this integral the same way, in code, as any other. Is there any way I can achieve this? That is, I want one function to treat regular integrals and these ones. Checking the structure of the integral with if statements is a last resort.

```python
from sympy import *

a, b, x, t = symbols('a b x t', positive=True)
integrand = (x/b)**a * (ln(x/b))**2 * a*x**(a-1)/b**a * exp(-(x/b)**a)

result = Integral(integrand, (x, 0, oo))
result = result.transform((x/b)**a, t)  # let t = (x/b)**a
# correct result
print(result.doit())

# but this just hangs
print(integrate(integrand, (x, 0, oo)))
```

Any help much appreciated.
