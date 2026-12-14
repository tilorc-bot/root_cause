# 16428: [DISCUSSION] handling linear modular equation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16428](https://github.com/sympy/sympy/issues/16428) |
| **State** | open |
| **Labels** | `Could Close`, `solvers.solveset` |
| **Opened** | 2019-03-24 |
| **Updated** | 2020-03-22 |

## Body

As solveset is required to handle modular equations. I had implemented a approach to solve a linear modular equation in #16427 . And one more approach was implemented by @ishanaj in #14284 .
The issue related to this is #13178 .
```
n = symbols('n', integer=True)
a = 742938285
z = 1898888478
m = 2**31 - 1
x = 20170816
solveset(x - Mod(a**n*z, m), n, S.Integers)
#should be {100}
```
I want to discuss what mentors think of this @smichr @asmeurer @Yathartha22 @aktech .
