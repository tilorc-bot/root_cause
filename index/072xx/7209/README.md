# 7209: timeit test failure

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7209](https://github.com/sympy/sympy/issues/7209) |
| **State** | open |
| **Labels** | `Testing`, `imported` |
| **Opened** | 2013-11-25 |
| **Updated** | 2019-04-15 |

## Body

When I run tests on my system, a timing test fails because it takes just over a microsecond instead of nanoseconds to complete. We probably shouldn't have a timing test that test for an absolute time like this. Is there are better way to run the test?
```
  File "...\sympy\utilities\tests\test_timeutils.py", line 10,
 in test_timed
    assert result[0] == 100000 and result[3] == "ns"
AssertionError
```
