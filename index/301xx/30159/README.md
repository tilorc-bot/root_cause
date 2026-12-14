# 30159: In a fractional function field over Q, negative powers seemingly bypass normalization

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30159](https://github.com/sympy/sympy/issues/30159) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-07-28 |
| **Updated** | 2026-07-28 |

## Body

```python
F, x = field("x", QQ)
assert (-x)**-1 == -1/x
```

This fails, but obviously should succeed. Not sure why, perhaps there's a bug in how negative powers are created that doesn't normalize them properly.


