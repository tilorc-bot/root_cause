# 17667: Solveset fails with trig and symbols

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17667](https://github.com/sympy/sympy/issues/17667) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2019-09-29 |
| **Updated** | 2019-12-18 |

## Body

Failing example:
```julia
In [2]: solveset(cos(x)-y, x, Interval(0, pi))                                                                                                 
Out[2]: {x | x ∊ ℝ ∧ -y + cos(x) = 0}
```
Firstly the domain of the ConditionSet is wrong. It should be `Interval(0, pi)` not `Reals`.

Secondly cos is invertible over that domain so we should be able to get `acos(y)`. We don't know that `y` is real and between `-1` and `1` but a better answer could be
```julia
In [12]: FiniteSet(acos(y)) & Interval(0, pi)                                                                                                  
Out[12]: [0, π] ∩ {acos(y)}
```
