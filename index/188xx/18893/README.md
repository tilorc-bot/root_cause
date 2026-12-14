# 18893: Disallowing Interval in Sum

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18893](https://github.com/sympy/sympy/issues/18893) |
| **State** | open |
| **Labels** | `concrete` |
| **Opened** | 2020-03-17 |
| **Updated** | 2020-03-30 |

## Body

Currently, `Sum` accepts `Interval` which is basically meaningless as there are infinite elements which can be given as an input to the function over which summation is performed. 
See, https://github.com/sympy/sympy/pull/14597 and https://github.com/sympy/sympy/issues/14587 for examples.  
