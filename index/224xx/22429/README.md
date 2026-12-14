# 22429: improvements for coverage_doctest.py

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22429](https://github.com/sympy/sympy/issues/22429) |
| **State** | open |
| **Labels** | `Testing` |
| **Opened** | 2021-11-06 |
| **Updated** | 2022-05-28 |

## Body

Some deficiencies in the running of coverage_doctest.py have been noted by @asmeurer in #22426:

- the SPHINX score is not reporting correctly (or they are not being tested)
```
======================================================================
TOTAL DOCTEST SCORE for sympy: 83% (13821 of 16531)
TOTAL SPHINX SCORE for sympy: 0% (0 of 16531)
```

- the tests are not reported in alphabetical order (like other tests are).
