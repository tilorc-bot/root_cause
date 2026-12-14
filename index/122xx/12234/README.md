# 12234: Floor and ceiling functions do not integrate

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12234](https://github.com/sympy/sympy/issues/12234) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2017-03-01 |
| **Updated** | 2025-08-05 |

## Body

When integrating floor and ceiling functions the integral doesn't compute and returns Integral(floor(x)), which isn't helpful. Does anyone have some unofficial code that fixes this, perhaps an own module that rewrites the floor function? 
