# 11166: Clean up periodic_argument

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11166](https://github.com/sympy/sympy/issues/11166) |
| **State** | open |
| **Labels** | `Documentation`, `Easy to Fix`, `functions`, `integrals` |
| **Opened** | 2016-05-25 |
| **Updated** | 2026-11-28 |

## Body

Based on some discussion on gitter, here are some things that should be cleaned up with `periodic_argument`:
- Clean up the docstring. Right now, it says "Represent the argument on a quotient of the Riemann surface of the logarithm. That is, given a period P, always return a value in (-P/2, P/2], by using exp(P*I) == 1.", but this is ambiguous. It doesn't explain why, for instance, `periodic_argument(exp_polar(5*I*pi), 3*pi)` returns `-pi` instead of `pi`. Also, more generally, it ought to have a discussion on how all this Riemann surface of the logarithm stuff works, or at least reference a discussion on it, for people who aren't already familiar with these functions. 
- Right now, `unbranched_argument(x)` is just small function that returns `periodic_argument(x, oo)`. But `unbranched_argument` is more descriptive (I don't see, from the current `periodic_argument` docstring, necessarily why a period of oo should give the unbranched argument). Also, based on a grep, the only use of periodic_argument in the code is from unbranched_argument. 
  
  Based on this, we ought to make `branched_argument` its own function, and have `periodic_argument(x, oo)` return `branched_argument(x)`. This would require moving some code around, and also writing a nice docstring for `unbranched_argument`. 

