# 22888: DPNP support

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22888](https://github.com/sympy/sympy/issues/22888) |
| **State** | open |
| **Labels** | `printing` |
| **Opened** | 2022-01-19 |
| **Updated** | 2022-01-27 |

## Body

A fun and potentially useful feature would be DPNP support. This is a numpy-like array interface similar to cupy, but for Intel XPUs.

See https://intelpython.github.io/dpnp/reference/comparison.html#summary for which methods are available.

Since the current NumPy-printer in https://github.com/sympy/sympy/blob/master/sympy/printing/numpy.py supports both numpy and cupy, it should be a quite simple task to support DPNP as well.

(It may also be worthwhile checking which cupy functions are actually supported...)
