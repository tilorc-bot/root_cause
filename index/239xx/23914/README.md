# 23914: simplification of (Abs(x) < 1) & (1/Abs(x) < 1) to False

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23914](https://github.com/sympy/sympy/issues/23914) |
| **State** | open |
| **Labels** | `core.relational`, `simplify` |
| **Opened** | 2022-08-11 |
| **Updated** | 2022-08-12 |

## Body

The following does not simplify to false but `as_set` knows it is empty set (from #15852)
```python
>>> (Abs(x) < 1) & (1/Abs(x) < 1)
(Abs(x) < 1) & (1/Abs(x) < 1)
>>> assert not _.as_set()
```
