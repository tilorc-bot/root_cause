# 7061: SymPy Gamma should give numerical answer if the result of an operation is a number

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7061](https://github.com/sympy/sympy/issues/7061) |
| **State** | open |
| **Labels** | `Bug`, `SymPy Gamma`, `imported` |
| **Opened** | 2013-08-08 |
| **Updated** | 2021-11-19 |

## Body

```
For example, at http://gamma.sympy.org/input/?i=integrate%28sin%28x%29%2C+%28x%2C+0%2C+1%29%29 , it would be nice to get the floating point answer as well (preferrably computed from the answer from integrate, because Integral.evalf is slow).
```

Original issue for #7061: http://code.google.com/p/sympy/issues/detail?id=3962
Original author: https://code.google.com/u/asmeurer@gmail.com/
Original owner: https://code.google.com/u/112898427768461421869/

