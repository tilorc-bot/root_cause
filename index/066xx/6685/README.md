# 6685: Exponentiation Integration involving polynomial term with mult/added coefficients

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6685](https://github.com/sympy/sympy/issues/6685) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `integrals` |
| **Opened** | 2013-01-07 |
| **Updated** | 2021-11-19 |

## Body

```
The following commands did not complete the integration process:
     import sympy as sy
     alpha1, alpha2 = sy.symbols('alpha1 alpha2', positive=True)
     ExpV1a = sy.integrate(sy.exp(2*alpha1**2*x**2 + (4*alpha1*alpha2 - 2)*x + 2*alpha2**2), x)
     ExpV1b = sy.integrate(sy.exp(2*alpha1**2*x**2 + 4*alpha1*alpha2*x + 2*alpha2**2)*sy.exp(-2*x), x)
     ExpV1c = sy.integrate(sy.exp(2*alpha1**2*x**2 + 4*alpha1*alpha2*x + 2*alpha2**2)*sy.exp(-2*x), x)
     ExpV1d = sy.integrate(sy.exp(2*(alpha1*x + alpha2)**2)*sy.exp(-2*x), x)

The following command variation performed the equivalent operation correctly:
     alpha3 = sy.symbols('alpha3', positive=True)
     ExpV2a = sy.integrate(sy.exp(2*alpha1**2*x**2 + alpha3*x + 2*alpha2**2), x)
     ExpV2a = ExpV2a.subs(alpha3, (4*alpha1*alpha2 - 2))

asmeurer@gmail.com commented on an earlier communication regarding this issue that the "risch_integrate() won't have a hope of computing this until the day that erf() extensions are added to the code ...".
```

Original issue for #6685: http://code.google.com/p/sympy/issues/detail?id=3586
Original author: https://code.google.com/u/100657146190920512386/

