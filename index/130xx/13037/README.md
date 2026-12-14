# 13037: Travis should first do tests on files that were changed

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13037](https://github.com/sympy/sympy/issues/13037) |
| **State** | open |
| **Labels** | `Testing`, `Travis` |
| **Opened** | 2017-07-25 |
| **Updated** | 2019-01-31 |

## Body

And if the tests for those files fail, it shouldn't bother with the others. It could save a lot of time, since a lot of pull requests will ultimately fail the tests.

Another way to save time could be to quit once one of the python versions fails, rather than going on to test every single one.
