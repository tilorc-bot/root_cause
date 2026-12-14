# 6677: Tests for SymPy Live/Gamma

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6677](https://github.com/sympy/sympy/issues/6677) |
| **State** | open |
| **Labels** | `Enhancement`, `SymPy Gamma`, `SymPy Live`, `Testing`, `imported` |
| **Opened** | 2012-12-29 |
| **Updated** | 2021-11-19 |

## Body

```
SymPy Live and SymPy Gamma are becoming pretty large applications, and manually testing everything with each pull request to make sure that it all works is becoming more and more difficult, and regressions are not uncommon.  We need to add tests for it, first for the Python code (that will be easy: we can just use the same pytest framework as SymPy).  We also should test the Javascript code.  What is a good framework for that?
```

Original issue for #6677: http://code.google.com/p/sympy/issues/detail?id=3578
Original author: https://code.google.com/u/asmeurer@gmail.com/

