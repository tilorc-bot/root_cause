# 8851: Run Travis tests on OSX

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8851](https://github.com/sympy/sympy/issues/8851) |
| **State** | open |
| **Labels** | `Testing` |
| **Opened** | 2015-01-20 |
| **Updated** | 2016-07-08 |

## Body

Travis has OSX support: http://docs.travis-ci.com/user/osx-ci-environment/

It would be nice to run a full sweep of the tests (especially those requiring external dependencies) to check for cross platform bugs. For example, issue #8847 could have been caught earlier on.

