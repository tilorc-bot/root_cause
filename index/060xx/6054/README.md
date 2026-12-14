# 6054: Function to compute the domain of a function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6054](https://github.com/sympy/sympy/issues/6054) |
| **State** | open |
| **Labels** | `calculus`, `functions`, `imported` |
| **Opened** | 2012-01-01 |
| **Updated** | 2019-11-02 |

## Body

We've had several requests for a function that computes the domain of definition for a function, so, e.g., domain(1/(x - 1)) would give C - {1}.  We probably need a more advanced sets module first.  

It also should be able to compute the domain based on the function being real, or more generally f^-1(S), where S is some set.

Original issue for #6054: http://code.google.com/p/sympy/issues/detail?id=2955
Original author: https://code.google.com/u/asmeurer@gmail.com/
Referenced issues: #6405

