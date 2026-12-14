# 6020: Doctest the cheatsheet

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6020](https://github.com/sympy/sympy/issues/6020) |
| **State** | open |
| **Labels** | `Documentation`, `Testing`, `cheatsheet`, `imported` |
| **Opened** | 2011-12-18 |
| **Updated** | 2022-09-21 |

## Body

```
Thanks to a GCI student, we now have a cheatsheet in doc/cheatsheet (run make cheatsheet to build it).  

We should restructure it so that it can be doctested. Perhaps we can make it import the examples from some other file, which is doctested.  Or, if that can't work, we can just copy all the examples into some dummy test file, and put a note in the file to update the cheatsheet if any tests from that file are changed.
```

Original issue for #6020: http://code.google.com/p/sympy/issues/detail?id=2921
Original author: https://code.google.com/u/asmeurer@gmail.com/

