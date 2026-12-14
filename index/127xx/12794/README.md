# 12794: gcd does not identify full gcd in all cases

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12794](https://github.com/sympy/sympy/issues/12794) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2017-06-23 |
| **Updated** | 2017-06-24 |

## Body

Is there a better way to fully remove the gcd from a list of expressions? Or should `gcd` be fixed so it removes the full `gcd` at once?
```
>>> args
[sqrt(5)/5, sqrt(5)/10]
>>> for i in range(2):
...   g = reduce(gcd, args)
...   args = [i/g for i in args]
...   print (g, args)
...
(sqrt(5), [1/5, 1/10])
(1/10, [2, 1])
```

Why doesn't gcd just remove sqrt(5)/10 at the first attempt?
