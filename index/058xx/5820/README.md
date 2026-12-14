# 5820: Relational assumptions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5820](https://github.com/sympy/sympy/issues/5820) |
| **State** | open |
| **Labels** | `Enhancement`, `assumptions`, `imported` |
| **Opened** | 2011-10-09 |
| **Updated** | 2021-11-19 |

## Body

```
There are a lot of issues about assumptions, but I didn't see any specifically about using relational assumptions.  The idea is to be able to use things like x > 0 everywhere in the assumptions system, either asking if it is true or assuming it to be true.  

Note, I am marking this as blocked on the release because there is a note in the docstring of ask:

**Remarks**
    Relations in assumptions are not implemented (yet), so the following
    will not give a meaningful result.

    >>> ask(Q.positive(x), Q.is_true(x > 0)) # doctest: +SKIP

    It is however a work in progress and should be available before
    the official release

So if we don't implement this by the next release (very unlikely), this should be removed.
```

Original issue for #5820: http://code.google.com/p/sympy/issues/detail?id=2721
Original author: https://code.google.com/u/asmeurer@gmail.com/
Referenced issues: #4986
Original owner: https://code.google.com/u/asmeurer@gmail.com/

