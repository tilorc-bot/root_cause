# 12697: test_heurisch.py fails on Travis

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12697](https://github.com/sympy/sympy/issues/12697) |
| **State** | open |
| **Labels** | `Testing`, `Travis` |
| **Opened** | 2017-05-31 |
| **Updated** | 2019-03-07 |

## Body

This failure seems to be on master, since it was triggered by the PR #12673 which didn't touch any code that could break it, here is the relevant Travis output:

https://travis-ci.org/sympy/sympy/jobs/236868407

```
sympy/integrals/tests/test_heurisch.py[4] 
No output has been received in the last 10m0s, this potentially indicates a stalled build or something wrong with the build itself.
Check the details on how to adjust your build configuration on: https://docs.travis-ci.com/user/common-build-problems/#Build-times-out-because-no-output-was-received
```
