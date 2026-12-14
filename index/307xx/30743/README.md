# 30743: Implementing Euler's substitutions to manualintegrate for definite integrals

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30743](https://github.com/sympy/sympy/issues/30743) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-10-13 |
| **Updated** | 2026-10-19 |

## Body

As seen in #30447 and #30733, manual integration does not have provisions for the first and third Euler substitutions, which causes problems for cases when c0 < 0.

The manualintegrate here uses euler_substitution_rule, which only has the second substitution in it and applies even when c < 0 and brings in I.
This causes a branch cut and can be seen as follows too which causes a jump (discontinuity). The integral is correct locally on both sides but discontinous at x = 0.

```python
>>> from sympy import *
>>> from sympy.integrals.manualintegrate import manualintegrate
>>> x = symbols('x')
>>> f = sqrt(1 - x**2)/(1 + x**2)
>>> F = manualintegrate(f, x)
>>> F.subs(x, -0.01).evalf(), F.subs(x, 0.01).evalf()
(2.21144196905169 - 1.24645048028046*I, -2.21144196905169 - 1.24645048028046*I)
```

For the case of definite integrals, F(b)-F(a) as evaluated only if it is continuous, so it's a deeper issue. This can be seen too as the jump is included in the area.

```python
>>> integrate(f, (x, -S.Half, S.Half), manual=True).evalf()
-3.55340212274871 + 0.e-20*I
>>> Integral(f, (x, -S.Half, S.Half)).evalf()
0.889480815409652
```

It's not a specific case as shown below and in #30447 

```python
>>> g = 1/((1 + x**2)*sqrt(1 - x**2))
>>> integrate(g, (x, -S.Half, S.Half), manual=True).evalf()
-1.25310228577606 + 0.e-20*I
>>> Integral(g, (x, -S.Half, S.Half)).evalf()
0.968339183303125
```

Core issue is sympy does not check for discontinuity while evaluating definite integrals. (#30558  ), but a better choice of substitutions avoids this issue for the class of such radical integrals.

As for the implementation of the first and third form, both need to be implemented simultaneously.

cc @Woodman04  @smichr 
