# 7184: Python 3.3 bin/test --no-subprocess says hash randomization is off

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7184](https://github.com/sympy/sympy/issues/7184) |
| **State** | open |
| **Labels** | `Python3`, `Testing`, `imported` |
| **Opened** | 2013-10-30 |
| **Updated** | 2019-04-15 |

## Body

If you run ./bin/test --no-subprocess in Python 3.3, it says hash randomization is off. But that's not true, we just don't know what the seed is.
