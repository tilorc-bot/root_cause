# 14005: Handle LaTeX parsing \left and \right

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14005](https://github.com/sympy/sympy/issues/14005) |
| **State** | open |
| **Labels** | `parsing.latex` |
| **Opened** | 2018-01-25 |
| **Updated** | 2024-01-27 |

## Body

Many of the `sympy.printing.latex` implementations use the full `\left` and `\right` notation, which are not parseable as of #13706.

This has been solved on several of the [forks of `latex2sympy`](https://github.com/augustt198/latex2sympy/network):
- in the parent repo https://github.com/augustt198/latex2sympy/pull/35
- https://github.com/duxan/latex2sympy/commit/7a19ad99d99b5dd005a3afbdc9a5add0f62f4510
- https://github.com/TheVirtualMachine/latex2sympy/commit/636fce19a939429ba24a0f6b1d275173673b4aac
- etc.

We should pick one of the approaches!
