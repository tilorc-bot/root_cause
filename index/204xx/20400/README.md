# 20400: Finding the density or CDF for certain powers and roots of uniform random variables fails

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20400](https://github.com/sympy/sympy/issues/20400) |
| **State** | open |
| **Labels** | `stats` |
| **Opened** | 2020-11-08 |
| **Updated** | 2021-05-14 |

## Body

Given `unif=Uniform('U',0,1)`&mdash;

- finding `density(unif**2)` or `cdf(unif**2)` (or any even power) works, and
- finding `density(unif**(S(1)/3))` or `cdf(unif**(S(1)/3))` (or any odd root) works, but
- finding `density(unif**3)` or `cdf(unif**3)` (or any odd power greater than 3) <s>fails with "TypeError: expecting Expr but got: `ExprCondPair`"</s> <u>throws no exceptions, but outputs an expression involving Dirac delta which may or may not be ideal</u>, and
- finding `density(unif**(S(1)/2))` or `cdf(unif**(S(1)/2))` (or any even root, including `sqrt(unif)`) fails with "TypeError: The computation had not completed because of the undecidable set membership is found in every candidates." (which is ungrammatical, by the way), and
- finding `density(unif**(S(3)/4))` (as well as other cases where the power is a multiple of 1/even) fails with the same TypeError.


