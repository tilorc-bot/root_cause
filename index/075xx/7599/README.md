# 7599: Addition of expression and order term fails

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7599](https://github.com/sympy/sympy/issues/7599) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2014-06-16 |
| **Updated** | 2014-06-19 |

## Body

`a = (x/2)**n*(1/(factorial(n)) - x**2/(4*factorial(n + 1)) + x**4/(32*factorial(n + 2)) + O(x**6))`

`o = O(x**6)`

a + o fails.

Related to #7552 

