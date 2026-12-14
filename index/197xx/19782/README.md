# 19782: ask(Q.positive(acos(x)), Q.zero(x))

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19782](https://github.com/sympy/sympy/issues/19782) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2020-07-16 |
| **Updated** | 2025-02-27 |

## Body

The following fails,
```python
assert ask(Q.positive(acos(x)), Q.zero(x)) is True
```

_Originally posted by @czgdp1807 in https://github.com/sympy/sympy/pull/9677#issuecomment-659165144_
