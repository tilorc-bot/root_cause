# 29296: diff(nan, x) returns 0 instead of nan

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29296](https://github.com/sympy/sympy/issues/29296) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-03-02 |
| **Updated** | 2026-03-14 |

## Body

`diff(nan, x)` incorrectly returns `0`. The derivative of `nan` with respect to any variable should be `nan` (NaN should propagate). This can be subtle data corruption issue on symbolic pipelines. r example,

``` python
   from sympy import Symbol, nan, diff, S

   x = Symbol('x')
   print(diff(nan, x))  # Returns: 0  (expected: nan)
```
  In `sympy/core/function.py`, `Derivative.__new__()` has a "quick exit" optimization (around line 1390–1413) that checks whether the differentiation variable appears in `expr.free_symbols`. This will return true for `nan`. 

  Suggested Fix: Add a NaN guard before the zero-check block



