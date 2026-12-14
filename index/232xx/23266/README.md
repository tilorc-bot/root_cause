# 23266: Regression(?) in 1.10 for limits

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23266](https://github.com/sympy/sympy/issues/23266) |
| **State** | open |
| **Labels** | `regression`, `series` |
| **Opened** | 2022-03-21 |
| **Updated** | 2022-03-31 |

## Body

I believe there may be a bug in 1.10 wrt evaluating the limits for a summation of two exponentials. The code below takes an indefinite amount of time in the limit step (I have only let it run for 10 minutes max before canceling it). This limit was working correctly (evaluates to zero in <1 s) for sympy 1.9 and the individual summands also evaluate correctly in negligible time for sympy 1.10. The limit also evaluates much faster if the factors are limited to <4 significant figures (manually changing the precision is not a long-term solution though as the expression in question comes from a solution to the damped harmonic oscillator ODE with parameter values substituted prior to limit evaluation as part of an example of creating ODE-based models symbolically for the yggdrasil package).

Perhaps this is the expected behavior and I am missing something or misusing subs? I do not know enough about the inner workings of sympy to offer a suggestion as to the cause, but I am happy to help with debugging.

```
from sympy import Symbol, sympify, oo
t = Symbol('t')
x = sympify('-0.295084971874737*exp(-18.9442719099992*t) + 5.29508497187474*exp(-1.05572809000084*t)')
x.limit(Symbol('t'), oo)
```
