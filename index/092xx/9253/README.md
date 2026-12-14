# 9253: gamma and beta function name collisions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9253](https://github.com/sympy/sympy/issues/9253) |
| **State** | open |
| **Labels** | `Uncategorised` |
| **Opened** | 2015-04-05 |
| **Updated** | 2019-03-22 |

## Body

In my research, the variables "beta", "gamma", and "lambda" are used frequently, with standard meanings.  However, these all have name collisions in sympy.  The "lambda" problem has been fixed through the use of "lamda" and their's no reasonable alternative, given that lambda's are a core python concept.  But beta and gamma also cause me problems regularly.  I think there should be a general prohibition on using character names for sympy functions.  Instead, the gamma-function should be called GAMMA, and the beta-function should be called BETA.  This would also be consistent with maple's convention.

