# 6146: power should pretty print on the same line as the conjugate bar

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6146](https://github.com/sympy/sympy/issues/6146) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `printing` |
| **Opened** | 2012-02-07 |
| **Updated** | 2021-11-19 |

## Body

```
In [472]: z.conjugate()**2
 2
_ 
z 

In [473]: pprint(z.conjugate()**2, use_unicode=False)
 2
_ 
z 

The 2 should be on the same line as the _ (right next to it).
```

Original issue for #6146: http://code.google.com/p/sympy/issues/detail?id=3047
Original author: https://code.google.com/u/asmeurer@gmail.com/

