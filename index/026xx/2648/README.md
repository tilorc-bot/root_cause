# 2648: Solving equation with Floats uses large amount of RAM

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#2648](https://github.com/sympy/sympy/issues/2648) |
| **State** | open |
| **Labels** | `floats`, `polys`, `solvers.solve` |
| **Opened** | 2013-12-03 |
| **Updated** | 2020-03-07 |

## Body

Hi sympy devs,

This commands fails:
solve(S('-10.+exp(-(0.13500825099_x + 105.0872731)_*2)'))
OverflowError: Python int too large to convert to C long

Truncate the numbers a bit, 8GB of RAM get filled up, system becomes inresponsive:
solve(S('-10.+exp(-(0.1350_x - 105.09)_*2)'))

Truncate more, it works:
solve(S('-10.+exp(-(0.1_x + 105)_*2)'))
[-1050.0 - 15.1742712938515⋅ⅈ, -1050.0 + 15.1742712938515⋅ⅈ]

I'm using SymPy 0.7.4-git (Python 2.7.5-64-bit) (ground types: python) on Linux.
Commit 88a7ea23749fbfa2e58d52b19fb911db07e02ec8

