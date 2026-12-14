# 5963: Parsing issue with mathematica.py with regex expressions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5963](https://github.com/sympy/sympy/issues/5963) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `parsing`, `printing` |
| **Opened** | 2011-11-24 |
| **Updated** | 2021-11-19 |

## Body

```
There are some issues in regex expressions of mathematica.

See below cases
k="(h+g)(l+m)r"
print mathematica(k)
output -> (g + h)*(l + m)
k="r(h+g)(l+m)"
print mathematica(k)
output ->Exception
```

Original issue for #5963: http://code.google.com/p/sympy/issues/detail?id=2864
Original author: https://code.google.com/u/114613374226307560326/

