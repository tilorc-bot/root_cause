# 26280: Add option to print physics Dyadic without the \otimes symbol

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26280](https://github.com/sympy/sympy/issues/26280) |
| **State** | open |
| **Labels** | `physics.vector` |
| **Opened** | 2024-02-27 |
| **Updated** | 2024-02-27 |

## Body

The `\otimes` symbol makes the Dyadics longer than they need be. We print a dyad like this:

$$
a \hat{\mathbf{n}}_x \otimes \hat{\mathbf{b}}_y
$$

This is shorter and perfectly fine:

$$
a \hat{\mathbf{n}}_x  \hat{\mathbf{b}}_y
$$

It would be nice if there was an optional flag to disable the `\otimes`
