# 4461: Expand support for printing derivatives

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4461](https://github.com/sympy/sympy/issues/4461) |
| **State** | open |
| **Labels** | `Enhancement`, `Needs Better Patch`, `imported`, `printing` |
| **Opened** | 2009-03-31 |
| **Updated** | 2021-11-19 |

## Body

bc.. This is a holding ticket for my work on improving the derivative printing
support in SymPy; mainly focused around the LaTeX printer.

The first patch adds the notion of a concise derivative. This is one in
which the body of the operator (RHS) is omitted; so if we had y = 5_x__2
and we did diff(y, x, evaluate=False) with concise printing we would get
d/dx as opposed to d/dx (5_x**2).

This is useful when forming equations (e.g. d/dx =  10*x).

p. Original issue for "#4461":https://github.com/sympy/sympy/issues/4461: "http://code.google.com/p/sympy/issues/detail?id=1362":http://code.google.com/p/sympy/issues/detail?id=1362

p. Original author: "https://code.google.com/u/111560553046880738986/":https://code.google.com/u/111560553046880738986/

p. Original owner: "https://code.google.com/u/111560553046880738986/":https://code.google.com/u/111560553046880738986/

