# 13355: Test failures in master

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13355](https://github.com/sympy/sympy/issues/13355) |
| **State** | open |
| **Labels** | `Performance`, `Testing` |
| **Opened** | 2017-09-27 |
| **Updated** | 2019-02-28 |

## Body

See https://travis-ci.org/sympy/sympy/builds/280268429.

The docs build one you can ignore (that's https://github.com/sympy/sympy/pull/13352, which should be fixed in the next build). For the others, one seems to be a slowdown, which should be investigated. The other seem symengine related. CC @isuruf 

I'm unclear if the changes from https://github.com/sympy/sympy/pull/13237 caused any of these, but we should investigate. 
