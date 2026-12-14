# 12910: Run the tests with the cache off

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12910](https://github.com/sympy/sympy/issues/12910) |
| **State** | open |
| **Labels** | `Easy to Fix`, `core.cache` |
| **Opened** | 2017-07-08 |
| **Updated** | 2026-11-26 |

## Body

And also fix the current set of failures, of which there are quite a few. https://github.com/sympy/sympy/pull/12908 fixes some. It looks like there are more similar recursion issues in assumptions. 

If you don't know, you can run the tests with the cache off using `./bin/test -C`. Or `SYMPY_USE_CACHE="no" ./bin/test`. And be warned that things are *way* slower without the cache.

There is a really old issue about cache test failures https://github.com/sympy/sympy/issues/5594, but I'm guessing anything in that issue is irrelevant by now, so I'm closing it. 

The hard question is, how can we run the test suite automatically with the cache off. It takes a really long time to finish, so adding it to Travis, or even a separate service like Circle CI would really slow things down. But on the other hand it's annoying that these failures pile up because no one tries turning the cache off.
