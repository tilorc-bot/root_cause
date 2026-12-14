# 12988: difference/sum of Ray and Segment gives Complement/Union set

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12988](https://github.com/sympy/sympy/issues/12988) |
| **State** | open |
| **Labels** | `geometry` |
| **Opened** | 2017-07-18 |
| **Updated** | 2019-03-06 |

## Body

While Point + Point is defined, Ray + Ray is not (in a vector sense) and it seems like that might be useful. Instead, current behavior gives a Complement set. (And also does so for the difference of Segments, though perhaps that should just raise an error.) And sums give Unions. 

```
>>> Ray((1,1),(2,2))-Ray((2,3),(4,5))
Ray2D(Point2D(1, 1), Point2D(2, 2)) \ Ray2D(Point2D(2, 3), Point2D(4, 5))
>>> Segment((1,1),(2,2))-Segment((2,3),(4,5))
Segment2D(Point2D(1, 1), Point2D(2, 2)) \ Segment2D(Point2D(2, 3), Point2D(4, 5))
>>> Segment((1,1),(2,2))+Segment((2,3),(4,5))
Union(Segment2D(Point2D(1, 1), Point2D(2, 2)), Segment2D(Point2D(2, 3), Point2D(4, 5)))
```


