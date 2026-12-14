# 22457: Argument invariance of vector

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22457](https://github.com/sympy/sympy/issues/22457) |
| **State** | open |
| **Labels** | `vector` |
| **Opened** | 2021-11-10 |
| **Updated** | 2021-11-14 |

## Body

Several classes in the vector package do not have the correct argument invariance (BaseVector, BaseDyadic and BaseScalar). It seems to me that this is more due to them being an unfortunate mix and use of parent classes, rather than some inherent problem with their parent classes or the classes themselves.
