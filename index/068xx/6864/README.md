# 6864: Test that setup.py installs everything with Travis

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6864](https://github.com/sympy/sympy/issues/6864) |
| **State** | open |
| **Labels** | `Bug`, `Testing`, `imported` |
| **Opened** | 2013-04-18 |
| **Updated** | 2021-11-19 |

## Body

```
If someone adds an independent submodule, Travis will still pass, even if they forgot to add it to setup.py, because it will be just like they did nothing. Travis should compare setup.py against sympy/ (basically, the little command in setup.py that generates the list of modules).
```

Original issue for #6864: http://code.google.com/p/sympy/issues/detail?id=3765
Original author: https://code.google.com/u/asmeurer@gmail.com/

