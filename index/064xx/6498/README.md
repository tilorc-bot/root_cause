# 6498: Be smarter about pretty printing Dummy's

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6498](https://github.com/sympy/sympy/issues/6498) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `printing` |
| **Opened** | 2012-09-14 |
| **Updated** | 2021-11-19 |

## Body

When pretty printing something like Dummy('x'), it just shows up as 'x', contrasting from the string printer, where it shows up as '_x'.  This is useful, as the _ can become intrusive.  But it also makes something like

x + Dummy('x')

look strange.  Some functions return expressions with dummy symbols in them, whose names you can't choose, so this issue can arise even if you are careful in your symbol naming.

So should something like x + Dummy('x') pretty print as x + _x (similar to the string printer)?


Original issue for #6498: http://code.google.com/p/sympy/issues/detail?id=3399
Original author: https://code.google.com/u/asmeurer@gmail.com/

