# 4869: runtests could be more conservative in printing

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4869](https://github.com/sympy/sympy/issues/4869) |
| **State** | open |
| **Labels** | `Bug`, `Testing`, `imported` |
| **Opened** | 2009-12-19 |
| **Updated** | 2021-11-19 |

## Body

```
When the txt doctests are run, the entire path to the file is printed
(unlike the the shortened form that is printed in the *py tests). Also,
when there are no tests in a file it would be nice if that file would be
omitted from the listing...right now if you use a keyword to test a single
function within a test file *every* file is listed and the one of interest
is buried in the listing.

Changes for that are included as a commit in smichrs branch 1766 at github.
```

Original issue for #4869: http://code.google.com/p/sympy/issues/detail?id=1770
Original author: https://code.google.com/u/117933771799683895267/
Original owner: https://code.google.com/u/117933771799683895267/

