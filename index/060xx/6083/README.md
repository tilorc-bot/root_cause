# 6083: An exception in a doctest kills the test runner

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6083](https://github.com/sympy/sympy/issues/6083) |
| **State** | open |
| **Labels** | `Bug`, `Testing`, `imported` |
| **Opened** | 2012-01-13 |
| **Updated** | 2021-11-19 |

## Body

```
We recently fixed the test runner to prevent exceptions from killing it, but not the doctest runner. We need to add an except Exception line to the code similar to the regular test code, and add the E symbol to be printed when this happens.
```

Original issue for #6083: http://code.google.com/p/sympy/issues/detail?id=2984
Original author: https://code.google.com/u/asmeurer@gmail.com/

