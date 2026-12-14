# 7085: Parser should not try to parse longs in Python 3

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7085](https://github.com/sympy/sympy/issues/7085) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `parsing` |
| **Opened** | 2013-08-23 |
| **Updated** | 2021-11-19 |

## Body

```
This is in Python 3

In [57]: parse_expr("2log(x)", transformations=(standard_transformations+ (implicit_multiplication,)))
  File "<string>", line 1
    Integer (2l )*Symbol ('og' )*(Symbol ('x' ))
              ^
SyntaxError: invalid syntax

The parser should not put the 2l as a number in Python 3, because that is not valid there. I would expect it to give 2*log(x) instead.
```

Original issue for #7085: http://code.google.com/p/sympy/issues/detail?id=3986
Original author: https://code.google.com/u/asmeurer@gmail.com/

