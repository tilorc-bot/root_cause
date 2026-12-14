# 11325: HolonomicFunction converts floats to rationals

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11325](https://github.com/sympy/sympy/issues/11325) |
| **State** | open |
| **Labels** | `holonomic` |
| **Opened** | 2016-06-29 |
| **Updated** | 2016-11-11 |

## Body

It looks like the holonomic function to_sympy converts floats to rationals

```
In [53]: from_sympy(1.1329138213*x)
Out[53]: HolonomicFunction((-35385559888912/31234114390367) + (35385559888912*x/31234114390367)Dx, x), f(0) = 0
```

For it to be useful in broader applications, like `integrate`, it needs to be able to handle floats natively. If it uses the polys, it should use the polys float domains. 

