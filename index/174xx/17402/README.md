# 17402: Doctest added to property not tested

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17402](https://github.com/sympy/sympy/issues/17402) |
| **State** | open |
| **Labels** | `Testing`, `matrices` |
| **Opened** | 2019-08-13 |
| **Updated** | 2019-08-13 |

## Body

This doctest should fail:
https://github.com/sympy/sympy/blob/0fbe6d0bff94247c2d12259319387cf5634ea18a/sympy/matrices/matrices.py#L1611-L1617

It does fail under pytest but may be it is ignored by the internal doctest runner.

I think it's because of this:
https://github.com/sympy/sympy/blob/0fbe6d0bff94247c2d12259319387cf5634ea18a/sympy/matrices/matrices.py#L1655-L1656

I am not really sure what idea is with this docstring. How would a user access it anyway?
