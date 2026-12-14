# 28541: FR: Recognize that acos(x) is imaginary for x>1

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28541](https://github.com/sympy/sympy/issues/28541) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-11-04 |
| **Updated** | 2025-11-04 |

## Body

In SymPy 1.14 `acos(2).is_imaginary` returns None
