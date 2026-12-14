# 28720: Inverse Laplace Transform of Laplace Transform of a Partial Derivative Fails to Simplify

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28720](https://github.com/sympy/sympy/issues/28720) |
| **State** | open |
| **Labels** | `integrals.transforms` |
| **Opened** | 2025-12-08 |
| **Updated** | 2026-01-10 |

## Body

Good Afternoon!

I was trying to solve some PDE's using the Laplace Transform. I am very new to this, so I am unsure if I am doing something wrong, but no matter what I tried I couldn't get this code to simplify:

```python
import sympy
from sympy import *
sympy.SYMPY_DEBUG = True

var('x t sx')
f = symbols('f', cls=Function)

laplace = laplace_transform(f(x,t).diff(t, 2), x, sx, noconds=True)
print(laplace)
print(inverse_laplace_transform(laplace, sx, x, simplify=True))
```

When I run the code I get:
```
LaplaceTransform(Derivative(f(x, t), (t, 2)), x, s_x)
InverseLaplaceTransform(LaplaceTransform(Derivative(f(x, t), (t, 2)), x, s_x), s_x, x, _None)

[LT doit] (Derivative(f(x, t), (t, 2)), x, s_x)

------------------------------------------------------------------------------
-LT- _laplace_transform(Derivative(f(x, t), (t, 2)), x, s_x)
-LT-   _laplace_apply_simple_rules(Derivative(f(x, t), (t, 2)), x, s_x)
-LT-     _laplace_deep_collect(Derivative(f(_t, t), (t, 2)), _t)
-LT-       _laplace_deep_collect(f(_t, t), _t)
-LT-         _laplace_deep_collect(_t, _t)
-LT-         ---> _t
-LT-         _laplace_deep_collect(t, _t)
-LT-         ---> t
-LT-       ---> f(_t, t)
-LT-       _laplace_deep_collect((t, 2), _t)
-LT-       ---> (t, 2)
-LT-     ---> Derivative(f(_t, t), (t, 2))
-LT-   ---> None
-LT-   _laplace_apply_prog_rules(Derivative(f(x, t), (t, 2)), x, s_x)
-LT-     _laplace_rule_heaviside(Derivative(f(x, t), (t, 2)), x, s_x)
-LT-     ---> None
-LT-     _laplace_rule_delta(Derivative(f(x, t), (t, 2)), x, s_x)
-LT-     ---> None
-LT-     _laplace_rule_timescale(Derivative(f(x, t), (t, 2)), x, s_x)
-LT-     ---> None
-LT-     _laplace_rule_exp(Derivative(f(x, t), (t, 2)), x, s_x)
-LT-     ---> None
-LT-     _laplace_rule_trig(Derivative(f(x, t), (t, 2)), x, s_x)
-LT-     ---> None
-LT-     _laplace_rule_diff(Derivative(f(x, t), (t, 2)), x, s_x)
-LT-     ---> None
-LT-     _laplace_rule_sdiff(Derivative(f(x, t), (t, 2)), x, s_x)
-LT-     ---> None
-LT-   ---> None
-LT-   _laplace_expand(Derivative(f(x, t), (t, 2)), x, s_x)
-LT-   ---> None
-LT- ---> (LaplaceTransform(Derivative(f(x, t), (t, 2)), x, s_x), -oo, True)
------------------------------------------------------------------------------

[ILT doit] (LaplaceTransform(Derivative(f(x, t), (t, 2)), x, s_x), s_x, x)

------------------------------------------------------------------------------
-LT- _inverse_laplace_transform(LaplaceTransform(Derivative(f(x, t), (t, 2)), x, s_x), s_x, x, None)
-LT-   _inverse_laplace_apply_simple_rules(LaplaceTransform(Derivative(f(x, t), (t, 2)), x, s_x), s_x, x)
-LT-   ---> None
-LT-   _inverse_laplace_early_prog_rules(LaplaceTransform(Derivative(f(x, t), (t, 2)), x, s_x), s_x, x, None)
-LT-     _inverse_laplace_irrational(LaplaceTransform(Derivative(f(x, t), (t, 2)), x, s_x), s_x, x, None)
-LT-     ---> None
-LT-   ---> None
-LT-   _inverse_laplace_expand(LaplaceTransform(Derivative(f(x, t), (t, 2)), x, s_x), s_x, x, None)
-LT-   ---> None
-LT-   _inverse_laplace_apply_prog_rules(LaplaceTransform(Derivative(f(x, t), (t, 2)), x, s_x), s_x, x, None)
-LT-     _inverse_laplace_time_shift(LaplaceTransform(Derivative(f(x, t), (t, 2)), x, s_x), s_x, x, None)
-LT-     ---> None
-LT-     _inverse_laplace_freq_shift(LaplaceTransform(Derivative(f(x, t), (t, 2)), x, s_x), s_x, x, None)
-LT-     ---> None
-LT-     _inverse_laplace_time_diff(LaplaceTransform(Derivative(f(x, t), (t, 2)), x, s_x), s_x, x, None)
-LT-     ---> None
-LT-     _inverse_laplace_diff(LaplaceTransform(Derivative(f(x, t), (t, 2)), x, s_x), s_x, x, None)
-LT-     ---> None
-LT-     _inverse_laplace_irrational(LaplaceTransform(Derivative(f(x, t), (t, 2)), x, s_x), s_x, x, None)
-LT-     ---> None
-LT-   ---> None
-LT-   _inverse_laplace_transform_integration(LaplaceTransform(Derivative(f(x, t), (t, 2)), x, s_x), s_x, x, None)
****     Integrating ...
-LT-   ---> None
-LT- ---> (InverseLaplaceTransform(LaplaceTransform(Derivative(f(x, t), (t, 2)), x, s_x), s_x, x, _None), True)
------------------------------------------------------------------------------
```

I am using Python 3.12.12 and sympy version 1.14.0.

Thank you for any help in advance!

