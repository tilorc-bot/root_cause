# 23120: interactions between finite and infinite quantities

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23120](https://github.com/sympy/sympy/issues/23120) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2022-02-19 |
| **Updated** | 2022-02-21 |

## Body

```python
>>> 1/(var('f', finite=True) + oo)
1/(f + oo)
>>> 1/oo
0
```
If symbolic expressions are finite, it seems like they should disappear when added to `oo`.
