# 26620: sympy.Float(0.0).is_integer is True, but sympy.Float(1.0).is_integer is None

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26620](https://github.com/sympy/sympy/issues/26620) |
| **State** | open |
| **Labels** | `assumptions`, `core`, `core.numbers` |
| **Opened** | 2024-05-22 |
| **Updated** | 2025-03-05 |

## Body

```
>>> import sympy
>>> sympy.Float(0.0).is_integer
True
>>> sympy.Float(1.0).is_integer
>>> sympy.__version__
'1.13.dev
```

Seems inconsistent to me. Personally, for my use case I'd prefer it if none of these were treated as integers, but I understand this is counter to what most users of Sympy want. Related https://github.com/sympy/sympy/issues/16918
