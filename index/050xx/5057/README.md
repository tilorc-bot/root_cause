# 5057: Bugs with greek letter symbols

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5057](https://github.com/sympy/sympy/issues/5057) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `printing` |
| **Opened** | 2010-06-15 |
| **Updated** | 2021-11-19 |

## Body

```
In [13]: f = Function('phi')

In [14]: f
Out[14]: phi

In [15]: f = Symbol('phi_nu')

In [16]: f
Out[16]: φ_nu

In [17]: f(x)
Out[17]: φ_nu(x)

There are two problems here:

First, Function() does not convert phi into the pretty printed φ.  As you can see in the last line, this is quite possible (this is automatic conversion from a Symbol to a Function).

Second, phi_nu gives φ_nu instead of φ_ν (there is no small unicode ν, but it should at least give this).
```

Original issue for #5057: http://code.google.com/p/sympy/issues/detail?id=1958
Original author: https://code.google.com/u/asmeurer@gmail.com/
Original owner: https://code.google.com/u/asmeurer@gmail.com/

