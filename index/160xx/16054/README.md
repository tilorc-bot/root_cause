# 16054: (x - 1).has(1) fails

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16054](https://github.com/sympy/sympy/issues/16054) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2019-02-23 |
| **Updated** | 2019-03-07 |

## Body

```
>>> (x-1).has(x)
True

```
```
>>> (-x-1).has(x)
True
```
```
>>> (x-1).has(-1)
True
```
```
>>> (x-1).has(1)
False
```


