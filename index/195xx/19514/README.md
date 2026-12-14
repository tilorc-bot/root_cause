# 19514: add handler for ImageSet.is_subset(Complexes)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19514](https://github.com/sympy/sympy/issues/19514) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2020-06-08 |
| **Updated** | 2020-06-08 |

## Body

```python
In [6]: print(imageset(Lambda(n, I*n), Integers).is_subset(Complexes))
None
```

