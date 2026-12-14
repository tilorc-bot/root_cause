# 15589: nsimplify with tolerance doesn’t work with functions with numerical arguments

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15589](https://github.com/sympy/sympy/issues/15589) |
| **State** | open |
| **Labels** | `floats`, `simplify` |
| **Opened** | 2018-12-05 |
| **Updated** | 2019-02-10 |

## Body

Consider the following example:

``` Python

import sympy
f = sympy.Function("f")
x = sympy.Symbol("x")
assert sympy.nsimplify(1e-16*x   ,tolerance=1e-10) == 0
assert sympy.nsimplify(1e-16*f(x),tolerance=1e-10) == 0
assert sympy.nsimplify(1e-16*f(0),tolerance=1e-10) == 0
```

Only the last assertion fails – which it shouldn’t unless I am completely mistaken.
