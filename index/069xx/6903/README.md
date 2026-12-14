# 6903: live.sympy.org "Make a URL for session" is broken in Firefox

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6903](https://github.com/sympy/sympy/issues/6903) |
| **State** | open |
| **Labels** | `Bug`, `SymPy Live`, `imported` |
| **Opened** | 2013-05-05 |
| **Updated** | 2021-11-19 |

## Body

```
entering 

>>> 2+2 

gave me the editor of 

2+2
#--

but produced the broken link: http://live.sympy.org/undefined/?evaluate=2%2B2%0A%23--%0A (under Firefox 20.0)

The expected output is http://live.sympy.org/?evaluate=2%2B2%0A%23--%0A what could be introducing the undefined/ ?
```

Original issue for #6903: http://code.google.com/p/sympy/issues/detail?id=3804
Original author: https://code.google.com/u/100551026499692330524/

