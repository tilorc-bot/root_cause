# 25578: hypothesis required locally

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25578](https://github.com/sympy/sympy/issues/25578) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-08-23 |
| **Updated** | 2023-08-28 |

## Body

While running local tests I now get this error:
```
ImportError while loading conftest '...\sympy\sympy\conftest.py'.
sympy\conftest.py:18: in <module>
    raise ImportError(
E   ImportError: hypothesis is a required dependency to run the SymPy test suite
. Install it with 'pip install hypothesis' or 'conda install -c conda-forge hypo
thesis'
```
I don't really want to run this locally. Is there a way to avoid this?
