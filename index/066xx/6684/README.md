# 6684: Replace new assumptions handlers

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6684](https://github.com/sympy/sympy/issues/6684) |
| **State** | open |
| **Labels** | `Bug`, `assumptions`, `imported` |
| **Opened** | 2013-01-07 |
| **Updated** | 2021-11-19 |

## Body

```
Currently the new assumptions system has handlers for each of the predicates (positive, real, etc....) Each of these handlers have separate static functions for all of the possible classes (Add, Mul, etc....) New classes need to register themselves in the various handlers in sympy/assumptions/handlers.  This design is monolithic and, as new assumptions grows, may become more cluttered.

Why was this design originally chosen?  I'm not sufficiently familiar with the computational core of assumptions to make any firm suggestions here.

What are some alternative organizations of the handler information?  

1. Why not break down the handlers and move the methods into the Basic classes.  E.g. why not move the AskPositiveHandler.Mul function to a Mul.ask_positive(assumptions) method?
```

Original issue for #6684: http://code.google.com/p/sympy/issues/detail?id=3585
Original author: https://code.google.com/u/109882876523836932473/

