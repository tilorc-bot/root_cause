# 5861: Investigate ways to improve substitution, pattern matching, etc.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5861](https://github.com/sympy/sympy/issues/5861) |
| **State** | open |
| **Labels** | `Bug`, `Matching`, `core`, `imported` |
| **Opened** | 2011-10-24 |
| **Updated** | 2021-11-19 |

## Body

This is related to issue 5125 and this thread on the mailing list ( http://groups.google.com/group/sympy/browse_thread/thread/4a19d0f39f51fda6 ).  The subs mechanism should be refactored so that it is more flexible.  Also, I believe it should be using the same thing internally as the pattern matching.  

The (Code-In) task here is to study this problem and discuss optimal ways to solve it.  You may also try implementing this (if we agree upon a good solution), perhaps as a separate task.

Original issue for #5861: http://code.google.com/p/sympy/issues/detail?id=2762
Original author: https://code.google.com/u/asmeurer@gmail.com/
Referenced issues: #5125

