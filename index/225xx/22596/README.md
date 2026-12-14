# 22596: is cos(x).kind == UndefinedKind correct?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22596](https://github.com/sympy/sympy/issues/22596) |
| **State** | open |
| **Labels** | `functions` |
| **Opened** | 2021-12-03 |
| **Updated** | 2021-12-03 |

## Body

```python
>>> x.kind
NumberKind

>>> cos(x).kind
UndefinedKind
>>> cos(1).kind
UndefinedKind
```
It seems like known functions should be NumberKind.
