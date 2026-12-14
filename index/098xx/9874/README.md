# 9874: "S(1) in IndexedBase('X')" hangs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9874](https://github.com/sympy/sympy/issues/9874) |
| **State** | open |
| **Labels** | `tensor` |
| **Opened** | 2015-08-29 |
| **Updated** | 2019-03-20 |

## Body

```
>>> 1 in IndexedBase('X')
# hangs with not traceback
```

I think we should have a `Contains` object returned here.

