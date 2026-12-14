# 11610: DeprecationWarnings should cause doctests to fail

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11610](https://github.com/sympy/sympy/issues/11610) |
| **State** | open |
| **Labels** | `Testing` |
| **Opened** | 2016-09-13 |
| **Updated** | 2016-09-13 |

## Body

Right now, if there is a deprecation warning printed in a doctest, it is displayed to the terminal, but the doctest doesn't fail. It should fail, just as with the tests. 

