# 26688: Access `objects.inv` of old sympy versions for intersphinx

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26688](https://github.com/sympy/sympy/issues/26688) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-06-09 |
| **Updated** | 2025-02-17 |

## Body

The `/latest` docs have already been updated to `1.13.0rc1`, but the latest installable sympy version is still `1.12.1`. This breaks intersphinx if using classes that have been moved in `1.13`.

For example, our CI uses the latest version of sympy: `1.12.1`. It loads `objects.inv` from  https://docs.sympy.org/latest/objects.inv, which is version  `1.13.0rc1`. This breaks our docs build, as `sympy.MatrixBase` has moved in `1.13`:

```
WARNING: py:class reference target not found: sympy.matrices.matrices.MatrixBase
```

Two questions:
1. Shouldn't the `/latest` docs always point to the latest installable version?
2. Should there be a standardized way to access old `objects.inv` of all sympy versions?

Thanks!



