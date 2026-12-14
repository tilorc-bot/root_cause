# 6607: Tests started with arch are not run in the correct architecture

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6607](https://github.com/sympy/sympy/issues/6607) |
| **State** | open |
| **Labels** | `Bug`, `Testing`, `imported` |
| **Opened** | 2012-11-17 |
| **Updated** | 2021-11-19 |

## Body

The hash randomization subprocess call changes the Python architecture back to the default one.  We need to add a all to `arch` in the code, to see if it works, and if it does, to use it to start the interpreter with the right architecture.


Original issue for #6607: http://code.google.com/p/sympy/issues/detail?id=3508
Original author: https://code.google.com/u/asmeurer@gmail.com/

