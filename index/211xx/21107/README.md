# 21107: S.Infinity.is_nonzero returns False

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21107](https://github.com/sympy/sympy/issues/21107) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2021-03-17 |
| **Updated** | 2021-03-27 |

## Body

```
>>> sympy.__version__
'1.8.dev'
>>> S.Infinity.is_nonzero
False
```
