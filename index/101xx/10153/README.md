# 10153: Powers of Integrals and sums should be automatically recognized

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10153](https://github.com/sympy/sympy/issues/10153) |
| **State** | open |
| **Labels** | `concrete`, `integrals`, `simplify` |
| **Opened** | 2015-11-18 |
| **Updated** | 2020-01-29 |

## Body

Sympy should recognize that `Integral(f(x)*f(y),(x,0,1),(y,0,1))` is really just a single integral being squared.  Currently,

```
In [1]: Integral(f(x)*f(y),(x,0,1),(y,0,1)).factor()
Out[1]:
⎛1        ⎞ 1
⎜⌠        ⎟ ⌠
⎜⎮ f(x) dx⎟⋅⎮ f(y) dy
⎜⌡        ⎟ ⌡
⎝0        ⎠ 0
```

The answer should really be

```
⎛1        ⎞   2
⎜⌠        ⎟
⎜⎮ f(x) dx⎟
⎜⌡        ⎟
⎝0        ⎠
```

But would everybody be okay with automatic changing of these dummy variables?

