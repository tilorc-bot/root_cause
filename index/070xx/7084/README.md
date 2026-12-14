# 7084: dnot integrate result

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7084](https://github.com/sympy/sympy/issues/7084) |
| **State** | open |
| **Labels** | `imported`, `integrals` |
| **Opened** | 2013-08-23 |
| **Updated** | 2022-09-21 |

## Body

```
integrate(cos(x)/(1-cos(4*x)), x)
```
no calc result.

On Wolfram: http://www.wolframalpha.com/input/?i=integrate%28cos%28x%29%2F%281-cos%284*x%29%29%2C+x%29 - result OK.

Original issue for #7084: http://code.google.com/p/sympy/issues/detail?id=3985
Original author: https://code.google.com/u/112786146078013975159/

