# 5406: as_coeff_mul()[0] != as_coeff_Mul()[0] when the coeff is Number (not Rational)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5406](https://github.com/sympy/sympy/issues/5406) |
| **State** | open |
| **Labels** | `Bug`, `core`, `imported` |
| **Opened** | 2011-04-25 |
| **Updated** | 2021-11-19 |

## Body

Expr.as_coeff_mul and Expr.as_coeff_Mul do similar things and have confusingly similar names. They should be merged.

Original issue for #5406: http://code.google.com/p/sympy/issues/detail?id=2307
Original author: https://code.google.com/u/101272611947379421629/
Original owner: https://code.google.com/u/101272611947379421629/

