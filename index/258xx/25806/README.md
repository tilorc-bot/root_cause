# 25806: Integrate a simple function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25806](https://github.com/sympy/sympy/issues/25806) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2023-10-19 |
| **Updated** | 2023-12-04 |

## Body

I want to integrate a simple function `5/(x*(x - 5))` from `y` to `oo`: `(5/(x*(x - 5))).integrate((x, s, S.Infinity))`.

It gives me `Piecewise((5*meijerg(((0, 0), ()), ((0, 0), ()), s/polar_lift(y - 5))/(y - 5), |arg(y - 5)| < pi), (int_y^oo 5/(x*(x - 5)) dx, True))`.

What is the best way to get the "natural" answer  `ln(|s|)-ln(|s-5|)`?
