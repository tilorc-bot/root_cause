# 12915: make is_convergent more robust wrt Piecewise cond testing

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12915](https://github.com/sympy/sympy/issues/12915) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2017-07-08 |
| **Updated** | 2018-02-08 |

## Body

A very [fragile piece of code exists](https://github.com/sympy/sympy/blob/master/sympy/concrete/summations.py#L410) in `Sum.is_convergent` where a condition of a Piecewise argument is being tested to see if it involves a range going to infinity. The former test was a check for a relational involving ">". But '-n < 1' was not detected (even though it represents n > 1) so the convergence test gave a wrong result. Now, the test is more robust but will fail if a condition is an unevaluated empty set (`And(x>1, x<0)`) or if it is multivariate (`x > y`).
