# 14128: A value is returned for integrate(log(x), (x, -4, 2))

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14128](https://github.com/sympy/sympy/issues/14128) |
| **State** | open |
| **Labels** | `functions`, `integrals` |
| **Opened** | 2018-02-09 |
| **Updated** | 2019-02-26 |

## Body

```
>>> integrate(log(x), (x, -4, 2))
-6 + 2*log(2) + 4*log(4) + 4*I*pi
>>> integrate(log(x), (x, -4, oo))
oo + 4*I*pi
>>> integrate(log(x), (x, -oo, oo))
oo
```

