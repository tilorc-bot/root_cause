# 6756: Summation over non-integers

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6756](https://github.com/sympy/sympy/issues/6756) |
| **State** | open |
| **Labels** | `Bug`, `concrete`, `imported` |
| **Opened** | 2013-02-20 |
| **Updated** | 2021-11-19 |

## Body

Summation should support summing over discrete sets other than the integers.  E.g. sum the function f from 0 to 10 going by steps of 2 or 1/2. 

This could probably be done by transforming f and calling the normal summation function again.

Also, should there be a summation label?

Original issue for #6756: http://code.google.com/p/sympy/issues/detail?id=3657
Original author: https://code.google.com/u/109882876523836932473/

