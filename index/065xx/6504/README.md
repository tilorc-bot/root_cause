# 6504: Add simplify keyword to inv

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6504](https://github.com/sympy/sympy/issues/6504) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `matrices` |
| **Opened** | 2012-09-24 |
| **Updated** | 2021-11-19 |

## Body

```
The doc says : 
"
If (result length)/(input length) > ratio, then input is returned
        unmodified. If 'ratio=oo', then simplify() is applied anyway.
"

but nothing is returned at all. 

suggest to return self, so following is possible:
R = (B*A.inv().simplify()).simplify()
```

Original issue for #6504: http://code.google.com/p/sympy/issues/detail?id=3405
Original author: https://code.google.com/u/106465677728715806354/

