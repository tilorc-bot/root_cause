# 19062: symbolic constant

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19062](https://github.com/sympy/sympy/issues/19062) |
| **State** | open |
| **Labels** | `Enhancement` |
| **Opened** | 2020-04-03 |
| **Updated** | 2026-11-02 |

## Body

Sympy at the moment lacks a canonical way of defining a symbol with a constant value.

One that would propagate symbolically in the expressions, but that can be automatically replaced by its fixed value e.g. when invoking `evalf()`

See [this discussion](https://groups.google.com/forum/#!topic/sympy/itR3E26HZ5M) on the mailing list.
