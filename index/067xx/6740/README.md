# 6740: deep processing should be generalized

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6740](https://github.com/sympy/sympy/issues/6740) |
| **State** | open |
| **Labels** | `Bug`, `core`, `imported` |
| **Opened** | 2013-02-15 |
| **Updated** | 2021-11-19 |

## Body

expand currently handles all deep processing automatically with the _expand_hint method on Expr.  This function can easily be modified to work with any function. The only requirement is that an object be rebuildable from args.  

So we should refactor all methods that use deep to use this, and make the API to only apply to the top-level function.  One method that I know of is doit.  There are probably others.  Let's move the function to utilities or Basic or something and give it a better name, and make it public API.

Original issue for #6740: http://code.google.com/p/sympy/issues/detail?id=3641
Original author: https://code.google.com/u/asmeurer@gmail.com/

