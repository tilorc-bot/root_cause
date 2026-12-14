# 24759: GitHub does not correctly identify LICENSE as BSD

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24759](https://github.com/sympy/sympy/issues/24759) |
| **State** | open |
| **Labels** | `Uncategorised` |
| **Opened** | 2023-02-21 |
| **Updated** | 2026-08-28 |

## Body

Our LICENSE file has many licenses in it, which causes GitHub to not be able to detect that it is BSD (even though they are all BSD or BSD-like). To fix this, we need to split out the secondary licenses into a second file, so that the main `LICENSE` is exactly the BSD license, and merge them for the release. 

See how NumPy does it https://github.com/numpy/numpy/blob/29cb0ef6bb47a942d77bf7479a870a0c88af6fc7/setup.py#L149-L173.
