# 19736: AttributeError: 'BooleanFalse' object has no attribute 'name'

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19736](https://github.com/sympy/sympy/issues/19736) |
| **State** | open |
| **Labels** | `logic` |
| **Opened** | 2020-07-10 |
| **Updated** | 2020-07-13 |

## Body

It seems that since version 1.6 the `BooleanFalse` is missing the attribute `name`, the same code was working and passing all the unittests in our codebase until version 1.5.1 (the last we used).

Such breaking change does not seem to be mentioned in the release notes for 1.6: was the remove intentional?
