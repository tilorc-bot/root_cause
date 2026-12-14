# 8451: Infinity equals infinity, or not?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8451](https://github.com/sympy/sympy/issues/8451) |
| **State** | open |
| **Labels** | `Needs Decision`, `core`, `floats` |
| **Opened** | 2014-11-14 |
| **Updated** | 2021-11-19 |

## Body

I'd expect `.equals(...)` to be symmetric. Look at that:

``` python
In [2]: Float(float('inf')).equals(oo)
Out[2]: True

In [3]: oo.equals(Float(float('inf')))
Out[3]: False
```

So... do we expect `oo` to be equal to `+inf`, or not?

