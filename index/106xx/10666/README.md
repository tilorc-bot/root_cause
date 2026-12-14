# 10666: resultant misses the sign

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10666](https://github.com/sympy/sympy/issues/10666) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2016-02-23 |
| **Updated** | 2026-08-24 |

## Body

Take for example the case f = x*_3 - 7_x + 7 and g = x.

In sympy 

resultant(f, g, x) = resultant(g, f, x) = -7, 

the _last_ element of the polynomial remainder sequence computed by the function subresultants(f, g, x),

instead of 

resultant(g, f, x) = (-1)*_(deg(f)_deg(g)) \* resultant(f, g, x)  = 7

I do not understand the core code to fix the bug.

