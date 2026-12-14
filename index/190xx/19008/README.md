# 19008: Inconsistent simplify() of Sum()

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19008](https://github.com/sympy/sympy/issues/19008) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2020-03-29 |
| **Updated** | 2020-03-30 |

## Body

Passing a `Sum` directly to `simplify()` doesn't simplify it:

Input: `simplify(Sum(i, (i, 0, 10)))`
Output: `Sum(i, (i, 0, 10))`

But when it's part of a sub-expression it does:

Input: `simplify(1 + Sum(i, (i, 0, 10)))`
Output: `56`

The same behavior happens with other sums, although sometimes with opposite desirability:

Input: `simplify(Sum(sin(i), (i, 0, 10)))`
Output: `Sum(sin(i), (i, 0, 10))`

Input: `simplify(1 + Sum(sin(i), (i, 0, 10)))`
Output: `sin(5) + sin(4) + sin(10) + sin(6) + sin(3) + sin(9) + sin(7) + sin(1) + sin(2) + sin(8) + 1`

That last output is obviously not 'simpler'.
