# 28601: Feature request: return the unimodular transform as part of the hermite normal form

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28601](https://github.com/sympy/sympy/issues/28601) |
| **State** | open |
| **Labels** | `domainmatrix`, `matrices` |
| **Opened** | 2025-11-15 |
| **Updated** | 2025-12-16 |

## Body

The `hermite_normal_form` function does not return the associated unimodular transform at present. The `smith_normal_form` function is similar. However, there was a recent addition of the `smith_normal_decomp` function that does return the the unimodular transforms. Let's do something similar for hermite_normal_form. (Or add a parameter to make it return the U.)
