# 4511: integrate(cos(x)**2 / (1-sin(x))) gives too complicated answer

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4511](https://github.com/sympy/sympy/issues/4511) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `integrals` |
| **Opened** | 2009-05-09 |
| **Updated** | 2020-01-30 |

## Body

```
In [1]: integrate(cos(x)**2 / (1-sin(x)))
Out [2]: fail :)

But should get x - cos(x) instead :)
```

Original issue for #4511: http://code.google.com/p/sympy/issues/detail?id=1412
Original author: https://code.google.com/u/111211129517653688844/
Original owner: https://code.google.com/u/111211129517653688844/

