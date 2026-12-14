# 30171: Documentation mismatch: sympy.plotting.plot submodule does not exist in v1.14.0

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30171](https://github.com/sympy/sympy/issues/30171) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2026-07-30 |
| **Updated** | 2026-07-30 |

## Body

Hello,
The [official documentation for `sympy.plotting`](https://docs.sympy.org/latest/modules/plotting.html) states that plotting functions (e.g., `plot3d`) are located in the `sympy.plotting.plot` submodule. However, **it does not exist** in SymPy v1.14.0. The functions are directly available in `sympy.plotting` (e.g., `sympy.plotting.plot3d`).

