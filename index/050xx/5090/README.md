# 5090: Don't use assert in the library code when an exception would be better

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5090](https://github.com/sympy/sympy/issues/5090) |
| **State** | open |
| **Labels** | `Bug`, `Code quality`, `Easy to Fix`, `imported` |
| **Opened** | 2010-07-20 |
| **Updated** | 2025-04-23 |

## Body

Basically, you should rewrite it to use an if construct and a proper exception (ValueError, TypeError, NotImplementedError, or a special error for the module are the usual suspects).  
```
$ git grep assert | grep -v test
```
Will show most offending lines.  I have already fixed matrices.py in my integration3 branch.

Original issue for #5090: http://code.google.com/p/sympy/issues/detail?id=1991
Original author: https://code.google.com/u/asmeurer@gmail.com/
Original owner: https://code.google.com/u/asmeurer@gmail.com/

