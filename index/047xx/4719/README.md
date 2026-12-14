# 4719: Derivative operator

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4719](https://github.com/sympy/sympy/issues/4719) |
| **State** | open |
| **Labels** | `Bug`, `calculus`, `functions`, `imported` |
| **Opened** | 2009-08-29 |
| **Updated** | 2021-11-19 |

## Body

```
Most CAS's let you represent things like f(0), f'(0), f''(0), and so on, but SymPy only has support for 
the first.  We should enable an option in the derivative of a function evaluated at a point.  I don't 
know what the best syntax would be, probably some argument to diff, like point = 0, or point = (1, 
2, 3) for something like f'(1, 2, 3).  Not much would need to be implemented.  You just need a way 
to access the point in the Derivative class and Derivative needs to know to subs the point if it is 
evaluated.
```

Original issue for #4719: http://code.google.com/p/sympy/issues/detail?id=1620
Original author: https://code.google.com/u/asmeurer@gmail.com/
Referenced issues: #3696, #4720, #4759
Original owner: https://code.google.com/u/asmeurer@gmail.com/

