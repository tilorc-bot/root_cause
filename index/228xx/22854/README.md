# 22854: Abs(x).kind is UndefinedKind

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22854](https://github.com/sympy/sympy/issues/22854) |
| **State** | open |
| **Labels** | `functions` |
| **Opened** | 2022-01-13 |
| **Updated** | 2022-01-14 |

## Body

Currently, `Abs(x).kind` is `UndefinedKind`. Is this correct or should it be `NumberKind` instead.
```
>>> Abs(x).kind
UndefinedKind
```
