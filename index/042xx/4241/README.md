# 4241: sympy.test() improve error reporting

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4241](https://github.com/sympy/sympy/issues/4241) |
| **State** | open |
| **Labels** | `Bug`, `Testing`, `imported` |
| **Opened** | 2008-10-09 |
| **Updated** | 2021-11-19 |

## Body

bc.. When reporting exceptions, first remember the stack trace and print it,
just like now. And then, at the reporting time, try to reexecute the
particular test and print the variables, just like ipython or py.test. The
second step is fragile, so it may fail, or produce different results -- it
should cope with that.

p. Original issue for "#4241":https://github.com/sympy/sympy/issues/4241: "http://code.google.com/p/sympy/issues/detail?id=1142":http://code.google.com/p/sympy/issues/detail?id=1142

p. Original author: "https://code.google.com/u/104039945248245758823/":https://code.google.com/u/104039945248245758823/

