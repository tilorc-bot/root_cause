# 6465: DummyFunction class is needed

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6465](https://github.com/sympy/sympy/issues/6465) |
| **State** | open |
| **Labels** | `Enhancement`, `core`, `imported` |
| **Opened** | 2012-08-19 |
| **Updated** | 2021-11-19 |

## Body

We have Dummy to represent dummy symbols, but we don't have any way to represent a dummy function.  So clearly we need a DummyFunction class, which will be to Function as Dummy is to Symbol.

Original issue for #6465: http://code.google.com/p/sympy/issues/detail?id=3366
Original author: https://code.google.com/u/asmeurer@gmail.com/

