# 5902: Investigate how to make the rewrite framework more flexible

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5902](https://github.com/sympy/sympy/issues/5902) |
| **State** | open |
| **Labels** | `Bug`, `core`, `imported` |
| **Opened** | 2011-10-28 |
| **Updated** | 2021-11-19 |

## Body

Currently, the rewrite framework only allows expr.rewrite(function) (e.g., cos(x).rewrite(exp)), and it implements only one rule per function pair.  This should be made more general.  Sometimes, you can't express a rewrite rule with just a function.  Other times, there is more than one way to rewrite one function in terms of another (for example cos(x) == sqrt(1 - sin(x)) == sin(pi/2 - x)).  

The issue is to consider ways to make the rewrite framework stronger, but still modular like it is now (so it's easily extensible).

Original issue for #5902: http://code.google.com/p/sympy/issues/detail?id=2803
Original author: https://code.google.com/u/asmeurer@gmail.com/

