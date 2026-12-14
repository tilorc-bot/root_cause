# 7038: expand_complex(I**I**I) doesn't do it

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7038](https://github.com/sympy/sympy/issues/7038) |
| **State** | open |
| **Labels** | `Bug`, `core`, `imported` |
| **Opened** | 2013-07-10 |
| **Updated** | 2021-11-19 |

## Body

```
See http://math.stackexchange.com/a/439826/781 . Right now, we get

In [7]: expand_complex(I**I**I)
Out[7]:
  ⎛ ⎛ ⅈ⎞⎞       ⎛ ⎛ ⅈ⎞⎞
  ⎜ ⎝ⅈ ⎠⎟       ⎜ ⎝ⅈ ⎠⎟
re⎝ⅈ    ⎠ + ⅈ⋅im⎝ⅈ    ⎠


but it should be cos(pi*exp(-pi/4)) + I*sin(pi*exp(-pi/4)).
```

Original issue for #7038: http://code.google.com/p/sympy/issues/detail?id=3939
Original author: https://code.google.com/u/asmeurer@gmail.com/

