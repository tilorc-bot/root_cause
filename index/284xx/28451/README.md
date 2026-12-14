# 28451: Consider caching `get_math_macros` in the C printer

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28451](https://github.com/sympy/sympy/issues/28451) |
| **State** | open |
| **Labels** | `printing` |
| **Opened** | 2025-10-03 |
| **Updated** | 2025-10-07 |

## Body

The function `get_math_macros`:

https://github.com/sympy/sympy/blob/64f6a7cafb952016bb4f6ffeb1dff0b453a7a164/sympy/printing/c.py#L91-L125

has no side-effects (as far as I can tell at least) and takes no inputs, so it looks like a prime candidate for caching.

In our use-case, we call this function several tens of thousands of times (not directly but through sympy's C code printer), and since each call takes roughly 10 ms, it adds up several seconds to the total runtime.
