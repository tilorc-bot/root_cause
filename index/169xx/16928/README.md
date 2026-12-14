# 16928: Which is the easiest way to replicate the previous behaviour of the Symbol?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16928](https://github.com/sympy/sympy/issues/16928) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2019-05-30 |
| **Updated** | 2019-05-31 |

## Body

Since Sympy 1.3:

https://github.com/sympy/sympy/wiki/Release-Notes-for-1.3

> Symbols no longer automatically convert to functions when called, e.g., if f = Symbol('f'), f(t) is now a TypeError. To create a function, use f = Function('f') or f = symbols('f', cls=Function).

Which would be the easiest way to replicate the same behavior?, or something similar. I want to operate the functions as symbols, for example define a matrix of functions and be able to multiple them.
