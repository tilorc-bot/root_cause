# 26871: `is_increasing` and similar monotonicity function not returning any solution

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26871](https://github.com/sympy/sympy/issues/26871) |
| **State** | open |
| **Labels** | `calculus`, `sets`, `solvers.solveset` |
| **Opened** | 2024-07-29 |
| **Updated** | 2024-07-29 |

## Body

I was trying the some monotonicity testing functions such as the `is_increasing` function and it seems it is unable to return the solutions for some cases.
```
In [24]: expr = x - 1/x**2

In [25]: is_increasing(expr) # returns none 

```
it seems it stems from the following lines 
https://github.com/sympy/sympy/blob/1a7afca81a3b4bcf5c60a41f04c27eb677309d6d/sympy/calculus/singularities.py#L165-L167

as the following does not gives a solution, returns none
```
In [11]: og =  Interval.open(-oo,oo)

In [12]: sol = Union(Interval(-oo, -2**(1/3)), Interval.open(0, oo))

In [13]: og.is_subset(sol) # returns none should be false

```
