# 6786: Redundant assumptions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6786](https://github.com/sympy/sympy/issues/6786) |
| **State** | open |
| **Labels** | `Enhancement`, `assumptions`, `imported` |
| **Opened** | 2013-03-08 |
| **Updated** | 2021-11-19 |

## Body

The assumptions system should be able to work with redundant assumptions easily.  That way, we can add useful "shortcut" assumptions that may technically be expressible in terms of already existing assumptions, but it makes the formalism easier.  For example, nonnegative instead of real & (positive | zero).

Original issue for #6786: http://code.google.com/p/sympy/issues/detail?id=3687
Original author: https://code.google.com/u/asmeurer@gmail.com/

