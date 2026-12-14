# 9999: Parsing equations with equal operator

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9999](https://github.com/sympy/sympy/issues/9999) |
| **State** | open |
| **Labels** | `parsing` |
| **Opened** | 2015-10-16 |
| **Updated** | 2019-07-13 |

## Body

This is a feature request. The equals operator in sympy does direct comparison, even when parsing from a string. I think in many cases it would be useful to transform an expression from a string like "a==b" into "Eq(a, b)". The sympify function and lower level parsing functions allow transformations (like replacing ^ with **) and I think replacing == with Eq would be a valid and useful transformation to add. 

