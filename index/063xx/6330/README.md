# 6330: Intersections of ImageSets with monotonic expressions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6330](https://github.com/sympy/sympy/issues/6330) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `sets` |
| **Opened** | 2012-04-20 |
| **Updated** | 2021-11-19 |

## Body

Being able to intersect two sets is a fundamental and well used operation with the sets module. 

Transformation sets look like the following
```
ts = TransformationSet(Lambda(x, x**2), S.Naturals)
```
We don't yet have a good way to intersect transformation sets with other sets
```
ts.intersect(Interval(0, 10))
```
Because in general the Lambda could be quite ill behaved. 

However if the expression is relatively simple it may be that we can find solutions. For example it is obvious that in the above case the expression 
```
ts.intersect(Interval(0, 10)) == FiniteSet(1, 4, 9)
```
We know this because, over the range of the Naturals the expression is monotonic. This allows us to iterate over the Naturals until we are outside the bounds of the base intersected set and then stop. 

It would be nice to implement an _intersect method for TransformationSets that returned something non-trivial for some simple cases.

Original issue for #6330: http://code.google.com/p/sympy/issues/detail?id=3231
Original author: https://code.google.com/u/109882876523836932473/

