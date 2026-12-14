# 2918: Should `cacheit` inspect global state?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#2918](https://github.com/sympy/sympy/issues/2918) |
| **State** | open |
| **Labels** | `Needs Decision`, `assumptions`, `core.cache` |
| **Opened** | 2014-02-16 |
| **Updated** | 2015-04-21 |

## Body

Consider an ideal world in which a perfectly functioning new assumptions module is in place

``` Python
>>> with assuming(Q.zero(y)):
...     print x ** y
1
```

But wait, `Pow` is cached and so all future uses of `x ** y` will now return `1`!

``` Python
>>> with assuming(Q.infinite(y)):
...     print x ** y
1
```

Maybe our caching mechanism should also inspect the state of various global variables.

