# 28322: improve import speed

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28322](https://github.com/sympy/sympy/issues/28322) |
| **State** | open |
| **Labels** | `Performance` |
| **Opened** | 2025-08-14 |
| **Updated** | 2026-03-29 |

## Body

I have a project that imports sympy, so takes almost half a second to import because that's how long sympy takes.

I managed to optimize the import time for several other packages it uses by doing lazy imports (i.e., import only in functions that require the package, where the function execution generally will be much slower than the import), but sympy is so central that I use sympy types (Symbol, Expr) all over the place. I know I could lazily import sympy and use string-based type hints, but it would be great to just use the normal types, but for the slowness of importing sympy. 

So I'm wondering if there's any way to improve the speed of importing sympy to significantly less than the 370 ms it takes on my machine.
