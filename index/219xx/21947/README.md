# 21947: Convert mypy type annotations, using from __future__ import annotations

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21947](https://github.com/sympy/sympy/issues/21947) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2021-08-25 |
| **Updated** | 2021-08-25 |

## Body

Dropping support for Python 3.6 enables use of `from __future__ import annotations`, which makes updates to python 3 type annotation semantics available. This may be a way to convert the existing mypy annotations in a future-proof way (cf. https://github.com/sympy/sympy/pull/21288#issuecomment-817190931; related discussion in Sage at https://trac.sagemath.org/ticket/32058)
