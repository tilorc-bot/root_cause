# 26043: Replace Numpy functions to check numerically close floating expressions with SymPy

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26043](https://github.com/sympy/sympy/issues/26043) |
| **State** | open |
| **Labels** | `core`, `physics.control` |
| **Opened** | 2024-01-05 |
| **Updated** | 2024-01-09 |

## Body

https://github.com/sympy/sympy/blob/ffa18fad4a63d4a3a999b5bdb933bda2af1dce2f/sympy/physics/control/tests/test_control_plots.py#L105-L106

We should look to replace `numpy.allclose()` with newly added `SymPy` function `all_close() `.
