# 5589: create mod for Mod

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5589](https://github.com/sympy/sympy/issues/5589) |
| **State** | open |
| **Labels** | `Enhancement`, `core`, `imported` |
| **Opened** | 2011-06-15 |
| **Updated** | 2021-11-19 |

## Body

Having a Mod object for symbolic moduli (i.e., `__mod__`, or `x % y`) would be useful.  For example, you could define piecewise functions on integers using it, like Piecewise((f(n), Eq(n%2, 0)), (g(n), Eq(n%2, 1))).

Original issue for #5589: http://code.google.com/p/sympy/issues/detail?id=2490
Original author: https://code.google.com/u/asmeurer@gmail.com/
Original owner: https://code.google.com/u/asmeurer@gmail.com/

