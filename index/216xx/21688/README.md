# 21688: dsolve 'nth_linear_constant_coeff_variation_of_parameters_Integral' hint does not return an integral

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21688](https://github.com/sympy/sympy/issues/21688) |
| **State** | open |
| **Labels** | `simplify`, `solvers.dsolve` |
| **Opened** | 2021-06-29 |
| **Updated** | 2021-06-29 |

## Body

```py
>>> dsolve(f(x).diff(x, x) - f(x) - exp(x), f(x), hint='nth_linear_constant_coeff_variation_of_parameters_Integral')
Eq(f(x), C2*exp(-x) + (C1 + x/2)*exp(x))
```

This used to work, giving

```py
>>> dsolve(f(x).diff(x, x) - f(x) - exp(x), f(x), hint='nth_linear_constant_coeff_variation_of_parameters_Integral')
Eq(f(x), (C1 - Integral(exp(2*x), x)/2)*exp(-x) + (C2 + Integral(1, x)/2)*exp(x))
```

I bisected it to 0fdc617181f30f202a2a6898060964f98e53a319.

CC @Mohitbalwani26 
