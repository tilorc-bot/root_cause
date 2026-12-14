# 11199: kane.old_linearizer

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11199](https://github.com/sympy/sympy/issues/11199) |
| **State** | open |
| **Labels** | `physics.mechanics` |
| **Opened** | 2016-06-06 |
| **Updated** | 2019-03-16 |

## Body

I found this while looking through some tests for `KanesMethod`:

```
    # Ensure that the old linearizer still works and that the new linearizer
    # gives the same results. The old linearizer is deprecated and should be
    # removed in >= 1.0.
```

The `_old_linearizer` method is still present in kane.py and the `linearizer` method still pops up a deprecation warning if "new method" is not explicitly passed. Is this some code that should be cleaned up? It's my understanding from Issue #9641 that the new linearizer might not be currently working. In that case should the deprecation mentioned in the test be changed?

@sympy/mechanics 

