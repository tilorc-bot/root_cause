# 12818: Figure out why some slow tests failed on Travis

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12818](https://github.com/sympy/sympy/issues/12818) |
| **State** | open |
| **Labels** | `Travis` |
| **Opened** | 2017-06-27 |
| **Updated** | 2017-06-27 |

## Body

See https://github.com/sympy/sympy/pull/12795 and https://github.com/sympy/sympy/pull/12813. The slow tests `test_pmint_logexp` and `test_prudnikov_3` are now skipped on Travis, but before they were, they would cause a lot of test timeouts. This is despite the fact that when run locally, they appear to finish within a minute, and be much faster than several other slow tests. So it would be good to figure out why they would sometimes take more than 10 minutes to finish on Travis. 

Perhaps a good place to start would be to go through the old logs and find where this issue started happening. 
