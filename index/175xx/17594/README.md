# 17594: Nonlinsolve doesn't handle exponential equations

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17594](https://github.com/sympy/sympy/issues/17594) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2019-09-09 |
| **Updated** | 2021-02-02 |

## Body

`2**x + 2**y - 3=0, 4**x + 4**y - 5=0` can't be solved by `nonlinsolve`.
The problem is `soln += solveset_complex(eq2, sym)`: complex solveset returns ConditionSet and union of ConditionSet and FiniteSet gives ConditionSet.
