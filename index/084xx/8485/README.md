# 8485: limit(floor(x), x, oo) is floor(zoo)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8485](https://github.com/sympy/sympy/issues/8485) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2014-11-21 |
| **Updated** | 2022-03-03 |

## Body

I've noticed a couple of weird things: the function `floor(oo)` simplifies automatically to `oo`, but `floor(zoo)` does not; in addition,

``` python
>>> x = Symbol('x', real=True)
>>> limit(floor(x), x, oo)
floor(zoo)
```

That limit should evaluate to the same evaluation of `limit(k, k, oo)`, where `k` is an integer; and that limit is evaluated to `oo`.

Same problem occurs with `ceiling`.

