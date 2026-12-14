# 23995: Document _eval_mpmath

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23995](https://github.com/sympy/sympy/issues/23995) |
| **State** | open |
| **Labels** | `Documentation`, `functions` |
| **Opened** | 2022-08-30 |
| **Updated** | 2022-08-31 |

## Body

I missed _eval_mpmath when writing [the custom functions guide](https://docs.sympy.org/latest/guides/custom-functions.html#numerical-evaluation-with-evalf). See https://github.com/sympy/sympy/blob/c07abcc94e5b1521062c84d6d0a21b96dedfe07a/sympy/core/function.py#L545-L550

Also, IMO, we ought to use this method everywhere instead of the `MPMATH_TRANSLATIONS` dictionary, which is confusingly repurposed from `lambdify`. 
