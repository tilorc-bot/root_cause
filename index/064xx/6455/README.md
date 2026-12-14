# 6455: setup.py test results should all be printed at the bottom

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6455](https://github.com/sympy/sympy/issues/6455) |
| **State** | open |
| **Labels** | `Enhancement`, `Testing`, `imported` |
| **Opened** | 2012-08-11 |
| **Updated** | 2021-11-19 |

## Body

It's hard to tell if there were test failures with setup.py test, because the bottom is the examples.  We should refactor the test code so that all failures are printed at the bottom (perhaps also where they currently are too, I'm not sure).

Original issue for #6455: http://code.google.com/p/sympy/issues/detail?id=3356
Original author: https://code.google.com/u/asmeurer@gmail.com/

