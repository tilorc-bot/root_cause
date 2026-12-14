# 19924: Tensor module: allow tensors to be functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19924](https://github.com/sympy/sympy/issues/19924) |
| **State** | open |
| **Labels** | `tensor` |
| **Opened** | 2020-08-08 |
| **Updated** | 2020-08-10 |

## Body

In the current implementation, tensors behave like Symbols with indices. However, in field theory, tensors are really tensor fields, which depend on some coordinates (themselves a vector). To be able to write Lagrangians and manipulations thereof, it would be important to add a functional dependence.
