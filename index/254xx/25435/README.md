# 25435: Undesired constant folding in Fortran printer can cause numerical issues

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25435](https://github.com/sympy/sympy/issues/25435) |
| **State** | open |
| **Labels** | `CZI: Codegen/Biomech`, `printing` |
| **Opened** | 2023-07-27 |
| **Updated** | 2023-07-29 |

## Body

Consider the following real example taken from biomechanics, where `fl_T` is the characteristic equation describing the force-length properties of tendon as a function of normalised tendon length `l_T_tilde`:

```python
from sympy import Add, Mul, Symbol, exp
l_T_tilde = Symbol('l_T_tilde')
fl_T1 = 0.2 * exp(33.93669377311689 * (l_T_tilde - 0.995)) - 0.25
# This evaluates to: fl_T1 = 4.32716793402738e-16*exp(33.9366937731169*l_T_tilde) - 0.25
fl_T2 = Add(Mul(0.2, exp(Mul(33.93669377311689, (l_T_tilde - 0.995), evaluate=False)), evaluate=False),
            -0.25, evaluate=False)
# This evaluates to: fl_T2 = 0.2 * exp(33.93669377311689 * (l_T_tilde - 0.995)) - 0.25
```

Normal operating range for `l_T_tilde` is 0.95 < `l_T_tilde` < 1.05. However, there are situations where where a user might need to evaluate the function in the range 0.0 < `l_T_tilde` < 4.0. Higher values would cause overflow for 32 bit single-precision floats. The formulation of `fl_T1` is less well conditioned numerically for values close to the normal operating range, so the formulation of `fl_T2` is preferable for codegen purposes.

Most code printers print `fl_T2` as is. For example, the `C89CodePrinter` will print the desired C code equivalent to `fl_T2`:

```c
0.20000000000000001*exp(33.936693773116893*(l_T_tilde - 0.995)) - 0.25
```

However, the `FCodePrinter` will evaluate the constants inside the `exp` and print undesirable Fortran code more similar to fl_T1: 

```fortran
      0.2d0*2.1635839670136868d-15*exp(33.936693773116893d0*l_T_tilde) -
     @ 0.25d0
```

This is happening with `FCodePrinter._print_Function`. Note that this method is not overloaded for most other printers which is causing the difference in behaviour. https://github.com/sympy/sympy/blob/db5ca227cb29ca6dcb8da8da6230915f21e927e5/sympy/printing/fortran.py#L303-L311

One option would be amend the implementation of `FCodePrinter._print_Function` to do something sensible when the evaluation of constants results in very large or very small values. Alternative we could leave as is.
