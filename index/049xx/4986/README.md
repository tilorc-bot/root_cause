# 4986: Separate boolean and symbolic relationals

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4986](https://github.com/sympy/sympy/issues/4986) |
| **State** | open |
| **Labels** | `Bug`, `core`, `imported`, `logic` |
| **Opened** | 2010-04-07 |
| **Updated** | 2021-11-19 |

## Body

Well, it seems obvious that a Relational is a Boolean. The problem is that
there are a few places where Expr methods are called on them.

Original issue for #4986: http://code.google.com/p/sympy/issues/detail?id=1887
Original author: https://code.google.com/u/101272611947379421629/
Original owner: https://code.google.com/u/101272611947379421629/

