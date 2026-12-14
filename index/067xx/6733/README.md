# 6733: `is_attribute` syntax in core

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6733](https://github.com/sympy/sympy/issues/6733) |
| **State** | open |
| **Labels** | `Bug`, `assumptions`, `imported` |
| **Opened** | 2013-02-13 |
| **Updated** | 2021-11-19 |

## Body

```
Old assumptions queries expressions with syntax like the following

    x.is_positive

New assumptions queries expressions with syntax like the following

    ask(Q.positive(x))

$ cd sympy/core/
$ ack-grep "\.is_[a-z]" | wc -l
1388

This syntax occurs in core 1388 times.  In all of sympy 3273 times.  

Do we replace these lines?  Do we replace the definition of the `is_attribute` syntax to use ask?
```

Original issue for #6733: http://code.google.com/p/sympy/issues/detail?id=3634
Original author: https://code.google.com/u/109882876523836932473/

