# 6426: test_args.py should also test rebuilability

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6426](https://github.com/sympy/sympy/issues/6426) |
| **State** | open |
| **Labels** | `Bug`, `Testing`, `imported` |
| **Opened** | 2012-07-18 |
| **Updated** | 2021-11-19 |

## Body

Not only is it important that all args be Basic, but non-Atom objects should be rebuildable from expr.func(*expr.args).  We should test this in test_args.py.  See issue 5169 .

Original issue for #6426: http://code.google.com/p/sympy/issues/detail?id=3327
Original author: https://code.google.com/u/asmeurer@gmail.com/
Referenced issues: #5169

