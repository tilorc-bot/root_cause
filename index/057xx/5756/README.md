# 5756: pretty printer doesn't handle multiline strings correctly

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5756](https://github.com/sympy/sympy/issues/5756) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `printing` |
| **Opened** | 2011-08-28 |
| **Updated** | 2021-11-19 |

## Body

```
In [10]: a = '''
   ....:   _
   ....:  /
   ....: /
   ....: '''

In [11]: print a

  _
 /
/


In [12]: pprint(a)

  _
  /
 /
```

Original issue for #5756: http://code.google.com/p/sympy/issues/detail?id=2657
Original author: https://code.google.com/u/asmeurer@gmail.com/
Original owner: https://code.google.com/u/asmeurer@gmail.com/

