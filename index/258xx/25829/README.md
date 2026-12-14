# 25829: Showing when deprecations were removed on the "active deprecations" page

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25829](https://github.com/sympy/sympy/issues/25829) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-10-25 |
| **Updated** | 2023-10-25 |

## Body

This page https://docs.sympy.org/dev/explanation/active-deprecations.html lists several deprecations which have already been removed. Deprecations should be removed from that page when they are completely removed, so that the page only lists "active" deprecations. 

Even more confusingly, it seems the string fallback document moved it up from "1.7" to "1.13", making it seem like it was deprecated in 1.13 https://docs.sympy.org/dev/explanation/active-deprecations.html#the-string-fallback-in-sympify https://github.com/sympy/sympy/pull/25761.
