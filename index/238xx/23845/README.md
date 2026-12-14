# 23845: Gruntz should have been free of _w, value error, recursion error

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23845](https://github.com/sympy/sympy/issues/23845) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2022-07-27 |
| **Updated** | 2022-07-30 |

## Body

I'm trying to apply gruntz to the following limit

```
G = "(-sqrt(5)*(3/2 - sqrt(5)/2)**k + 5*(3/2 - sqrt(5)/2)**k + (sqrt(5)/2 + 3/2)**k*(sqrt(5) + 5))/(-3*sqrt(5)*(3/2 - sqrt(5)/2)**k + 5*(3/2 - sqrt(5)/2)**k + (5 + 3*sqrt(5))*(sqrt(5)/2 + 3/2)**k)"
gruntz(sympify(G), sympify("k"), sympify("oo"))
```

All k-exponential terms have positive bases, so I think gruntz is applicable to this expression.

I get several errors though. To summarize:

1. The coefficient should have been free of _w   (https://pastebin.com/CMFB5C64)
2. ValueError: sign(log((4/((3 - sqrt(5))*(sqrt(5) + 3)))**(1/log(2/(sqrt(5) + 3))))) could not be evaluated   (https://pastebin.com/YwPUjAp1)
3. RecursionError: maximum recursion depth exceeded while calling a Python object   (https://pastebin.com/fDXzQJBH)

The expression in 2 simplifies to log(1) = 0

