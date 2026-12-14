# 8500: Using and operator vs fuzzy_and while querying assumptions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8500](https://github.com/sympy/sympy/issues/8500) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2014-11-22 |
| **Updated** | 2020-04-02 |

## Body

The problem is that builtin and operator is not symmetric wrt non-boolean args, esp. None:

``` python
In [1]: from sympy.core.logic import fuzzy_and

In [2]: None and False

In [3]: False and None
Out[3]: False

In [4]: fuzzy_and([None, False])
Out[4]: False

In [5]: fuzzy_and([False, None])
Out[5]: False
```

That's important if we consider assumptions.  We have a lot of statements like `self.is_integer and other.is_integer` in the code (see, for example, [some cases](https://gist.githubusercontent.com/skirpichev/03fb41f52bcc6d3653df/raw/06c8df41ccc0200e2091c9cdfb7c48682416233a/a.log) in the core).  It seems, this is a wrong pattern and we should use `fuzzy_and` instead.

Thanks to @smichr who brings my attention to this in https://github.com/sympy/sympy/pull/8490.

