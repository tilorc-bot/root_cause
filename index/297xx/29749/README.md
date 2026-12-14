# 29749: Typing: seeingly inconsistent Number types

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29749](https://github.com/sympy/sympy/issues/29749) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2026-05-06 |
| **Updated** | 2026-05-06 |

## Body

AlgebraicNumber has the property is_number=True but isn't a subclass of Number.
Should AlgebraicNumber subclass Number rather than Expr?


Also, I notice, perhaps ironically, that `class NaN` also gets `is_number=True` and also subclasses Number.
Should NaN subclass Expr rather than Number and also be is_number=False?

I realize me calling out NaN (not a number) might just be a case of me being overly pedantic and I admittedly don't know what the practical implications are of either of these potential changes are.
