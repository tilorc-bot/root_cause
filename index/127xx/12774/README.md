# 12774: solveset() solutions need extra conditions when other symbols are involved

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12774](https://github.com/sympy/sympy/issues/12774) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2017-06-18 |
| **Updated** | 2019-03-07 |

## Body

Suppose we want to solve for 'x', and our equation involves another symbolic parameter 'a', whose value we also don't know. If 'a' has certain values, the equation might not be solvable because it results in 'x' disappearing. Examples:

x**a = 1
x*a = 0
x/a = b

The naive solutions to these equations are only valid if a != 0.
So solveset(x*a, x) should return {0} \ {a} instead of just {0}, similar to what happens for solveset(abs(x) - a, x, S.Reals)
