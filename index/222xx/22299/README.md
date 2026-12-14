# 22299: cos and sin can be removed as factors in some inequalites

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22299](https://github.com/sympy/sympy/issues/22299) |
| **State** | open |
| **Labels** | `core.relational` |
| **Opened** | 2021-10-17 |
| **Updated** | 2021-10-21 |

## Body

Given an expression like `cos(x)*f(x) >= a` where `a >= 1`, the `cos(x)` could be removed to give `f(x) >= a` if `x` is real or if `f(x)` is also not real. (If whatever `f(x)` is is real then there would be no guard against imaginary `x` causing an error to raise an error. e.g. for `cos(x)*abs(x) > 1` if `x` were `1 + I` that would raise an error that would not be raised if the `cos(x)` were dropped. Alternatively, the expression could just become `And(x <= oo, f(x) >= 1)`. 

The same argument would apply for `cos(x)*f(x) <= -a` being represented as `And(x <= oo, f(x) <= a)`.  Such expressions appear in some of the `joint_rv` test functions that are failing in #22286.

----
per comments below, perhaps it could be
```python
cos(x)*f(x) > a  =>  And(Ne(cos(x), 0), f(x) >= a) or And(Ne(Mod(x, pi), 0), f(x) >= a)
```
