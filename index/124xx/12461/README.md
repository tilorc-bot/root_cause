# 12461: No simplification for union of symbolic Interval

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12461](https://github.com/sympy/sympy/issues/12461) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2017-03-30 |
| **Updated** | 2019-03-10 |

## Body


I have two Sympy interval:
```(Interval(1, m), Interval(1, m+1)) ``` 

To make the union of those interval you can do:
```
m = symbols('m', integer=True)
Union(Interval(1, m), Interval(1, m+1))
>> [1, m] U [1, m + 1]
```
But now I and to simplify this expression.  I know that `m>=1` so the union should be  `[1, m+1]`.  Unfortunately It not possible (to my knowledge) to use this constraint on `m`.

##### Nota Bene
A quick  and naive mock-up of the desired result to make things more concrete:
```
m = symbols('m', integer=True)
u = Union(Interval(1, m), Interval(1, m+1)
solveset(u,m, [m>=1]) # Proposition
>> [1, m+1]
```
