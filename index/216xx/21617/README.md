# 21617: should SetExpr in Relational evaluate?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21617](https://github.com/sympy/sympy/issues/21617) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2021-06-14 |
| **Updated** | 2021-06-14 |

## Body

```python
>>> SetExpr(Interval(2, 4)) < 5
SetExpr(Interval(2, 4)) < 5
```

Should that evaluate or should it raise an error?
