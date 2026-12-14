# 7194: Unicode pretty print of I

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7194](https://github.com/sympy/sympy/issues/7194) |
| **State** | open |
| **Labels** | `Needs Decision`, `imported`, `printing` |
| **Opened** | 2013-11-06 |
| **Updated** | 2019-04-15 |

## Body


Currently I (sqrt(-1)) pretty prints as `ⅈ`, which is DOUBLE-STRUCK ITALIC SMALL I.  A perhaps more mathematical symbol would be `𝒾` (MATHEMATICAL SCRIPT SMALL I) or `𝓲` (MATHEMATICAL BOLD SCRIPT SMALL I). 

What do you think? Here's a sampling:

```
 ⅈ⋅π
ℯ

 𝒾⋅π
ℯ

 𝓲‬⋅π
ℯ
```


Original issue for #7194: http://code.google.com/p/sympy/issues/detail?id=4095
Original author: https://code.google.com/u/asmeurer@gmail.com/

