# 11814: Improve Differential

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11814](https://github.com/sympy/sympy/issues/11814) |
| **State** | open |
| **Labels** | `calculus` |
| **Opened** | 2016-11-06 |
| **Updated** | 2019-03-13 |

## Body

Hi all, well i propose this new feature, and i think this can help to have better behavior in derivatives (and with it all functions depends of it).

I propose use the top generalization and then go down with dependencies. I will use some nicknames with the functions to don't write it completely all the time.

In the differential concept you never should execute the limit without a relation, one exception is if we call a differential with ```N```, but again, never must be simplified along.

So the first concept should be the Directional Differential (dd):
```
f(x1, x2, x3 ...., xn)
dd(f, xi, k) = limit(f(x1, x2, x3, ...., xi + k*h, ..., xn) - f, h, 0)
```

The second concept Differential (d)
```
f(x1, x2, x3 ...., xn)
d(f, xi) = limit(f(x1, x2, x3, ...., xi + h, ..., xn) - f, h, 0) = dd(f, xi, 1)
```

I can remember this for now.

Thx. Cya.
