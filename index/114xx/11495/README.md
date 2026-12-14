# 11495: lisp printer

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11495](https://github.com/sympy/sympy/issues/11495) |
| **State** | open |
| **Labels** | `Enhancement`, `codegen`, `printing` |
| **Opened** | 2016-08-08 |
| **Updated** | 2017-07-03 |

## Body

It would be useful to have a lisp printer to generate lisp code, for example, `(x - 2*x + 1)**2` would become `(* (+ x (* -2 x) 1) (+ x (* -2 x) 1))` (if lisp has a power operator it could optionally use that as well). 

