# 26427: Implementing convexity using Hessian Matrix

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26427](https://github.com/sympy/sympy/issues/26427) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-03-30 |
| **Updated** | 2024-03-30 |

## Body

I saw in #15776 that `is_convex` cannot be used on multivariate functions.

I think it is possible to implement it using `hessian` and `is_positive_semidefinite` (see [this Wikipedia article](https://en.wikipedia.org/wiki/Convex_function)). 

In fact, I gave it a few tries and it worked fine, but I think some more testing is required. It is also mandatory to keep the disjunction between univariate and multivariate because `hessian` does not support univariate functions. I'm willing to contribute to the implementation and testing of this feature. However, I'd appreciate some feedback before proceeding further.

**Version** : sympy 1.12
