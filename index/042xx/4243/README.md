# 4243: sympy.test() allow to easily return a list of test functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4243](https://github.com/sympy/sympy/issues/4243) |
| **State** | open |
| **Labels** | `Bug`, `Testing`, `imported` |
| **Opened** | 2008-10-09 |
| **Updated** | 2021-11-19 |

## Body

bc.. Across all sympy tests. Then if some test passes individually, but fails in
the all tests run, a simple bisecting algorithm could be automatically
employed to determine which exact combination of tests breaks. Usually it
is just one or two added before the breaking one.

The issue 4242 should be fixed first.

p. Original issue for "#4243":https://github.com/sympy/sympy/issues/4243: "http://code.google.com/p/sympy/issues/detail?id=1144":http://code.google.com/p/sympy/issues/detail?id=1144

p. Original author: "https://code.google.com/u/104039945248245758823/":https://code.google.com/u/104039945248245758823/

