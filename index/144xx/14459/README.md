# 14459: The order of gruntz and heuristics in limit evaluation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14459](https://github.com/sympy/sympy/issues/14459) |
| **State** | open |
| **Labels** | `limits` |
| **Opened** | 2018-03-09 |
| **Updated** | 2022-03-24 |

## Body

The docstring of `limit` says
> First we try some heuristics for easy and frequent cases like "x", "1/x", "x**2" and similar, so that it's fast. For all other cases, we use the Gruntz algorithm (see the gruntz() function).

The docstring of `gruntz` agrees:
> Most frequently, gruntz() is only used if the faster limit() function (which uses heuristics) fails.

But I don't see this happening. The only call to `heuristics` is in Limit.doit, and it [comes after gruntz](https://github.com/sympy/sympy/blob/master/sympy/series/limits.py#L208): 
```
        try:
            r = gruntz(e, z, z0, dir)
            if r is S.NaN:
                raise PoleError()
        except (PoleError, ValueError):
            r = heuristics(e, z, z0, dir)
            if r is None:
                return self
```
To confirm, I traced `limit(x**2, x, 2)` with a debugger, and the answer "4" came from gruntz.  

Was the order changed intentionally? 

I was interested in [`heuristics`](https://github.com/sympy/sympy/blob/master/sympy/series/limits.py#L71) because its logic seemed omnidirectional, suitable for computing simple limits without restricting the direction of approach. But now I'm not sure how it's used or if it does anything at all.  Even if `heuristics` gets called, it will call `limit`, which itself will call `gruntz` and not `heuristics`. 
