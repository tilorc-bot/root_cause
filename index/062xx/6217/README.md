# 6217: Subclass of Number for Rational, Integer, and Float

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6217](https://github.com/sympy/sympy/issues/6217) |
| **State** | open |
| **Labels** | `Bug`, `core`, `imported` |
| **Opened** | 2012-02-29 |
| **Updated** | 2021-11-19 |

## Body

This came up in issue 6158 .  It may be useful to differentiate via a new subclass Integer, Rational, and Float from the rest of Number, i.e., these are the objects such that, when added or multiplied by a second, return a third such object.  In other words, if a and b are Integer, Rational, or Float, then a + b and a*b are as well.  This concept is useful because in Mul.flatten, these terms are kept separately as the coeff term, and similarly in Add.flatten.  This would also make things clearer about as_coeff_mul/as_coeff_Mul (see issue 5406 ).    

Any idea for a name for this.  Given the historical use, something like CoeffNumber might be a reasonable name, though it actually doesn't sound that great.

Original issue for #6217: http://code.google.com/p/sympy/issues/detail?id=3118
Original author: https://code.google.com/u/asmeurer@gmail.com/
Referenced issues: #6158, #5406

