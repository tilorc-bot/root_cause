# 7702: Random test failures

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7702](https://github.com/sympy/sympy/issues/7702) |
| **State** | open |
| **Labels** | `Testing`, `stats` |
| **Opened** | 2014-07-06 |
| **Updated** | 2019-04-07 |

## Body

For the last week or so there have been random build failures on travis around two tests.  For example, in #7688 without changing any code in either the master or PR the following two tests went from failing to passing by simply rerunning

``` python
________________________ sympy.stats.crv_types.Uniform _________________________
File "/home/travis/virtualenv/python3.4.0/lib/python3.4/site-packages/sympy/stats/crv_types.py", line 2217, in sympy.stats.crv_types.Uniform
Failed example:
    cdf(X)(z)
Expected:
    -a/(-a + b) + z/(-a + b)
Got:
    z/(-a + b) - Min(a, z)/(-a + b)
===== tests finished: 2790 passed, 1 failed, 14 skipped, in 300.54 seconds =====
```

``` python
__________________ sympy/logic/tests/test_boolalg.py:test_Xor __________________
  File "/home/travis/virtualenv/python3.4.0/lib/python3.4/site-packages/sympy/logic/tests/test_boolalg.py", line 71, in test_Xor
    assert Xor(True, False, False, A, B) == ~Xor(A, B)
AssertionError
 tests finished: 2961 passed, 1 failed, 90 skipped, 272 expected to fail, 
1 expected to fail but passed, in 1883.65 seconds 
```

These somewhat random failures are could be due to some kind of caching bug.

