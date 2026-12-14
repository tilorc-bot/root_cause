# 5407: Should we rename primitive()? (and Expr.primitive() should call primitive())

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5407](https://github.com/sympy/sympy/issues/5407) |
| **State** | open |
| **Labels** | `Bug`, `Needs Decision`, `core`, `imported` |
| **Opened** | 2011-04-25 |
| **Updated** | 2019-04-23 |

## Body

What Add.primitive() does is
"Divide ``self`` by the GCD of coefficients of ``self``"

Its name is rather cryptic and it's odd that it only exists for Add but not for all Expr instances.

Original issue for #5407: http://code.google.com/p/sympy/issues/detail?id=2308
Original author: https://code.google.com/u/101272611947379421629/
Original owner: https://code.google.com/u/101272611947379421629/

