# 11624: [geometry] Should dimensions be mutated?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11624](https://github.com/sympy/sympy/issues/11624) |
| **State** | open |
| **Labels** | `geometry` |
| **Opened** | 2016-09-17 |
| **Updated** | 2019-03-13 |

## Body

At the moment there are several places in the `geometry` module where the dimension of the `Point` object is mutated.  Specifically, `Point3D(1,2)` results in `Point3D(1,2,0)`.  There is a question of whether we should be more flexible in this regard or less.  Should `Point2D(Point3D(1,2,0))` result in `Point2D(1,2)`?  Should `Line(Point3D(1,2,0), Point3D(2,2,0)) == Line(Point2D(1,2), Point2D(2,2))`?  Additionally, `Plane3D((0,0,0), (1,0,0), (0,1,0)).contains(Point2D(0,0))` returns `True`.  Is this what is expected?

One the one hand, we might see the world geometrically as embedded in `R^oo`, and so all objects have as many trailing zeros as we need them to.  In this case, upcasting and downcasting the number of zeros is appropriate.  On the other hand, we might see pairs of coordinates and triples of coordinates as different things.

My personal opinion on the matter is:
- Dimensions should **never** be mutated downwards.  That is, trailing zeros should never be removed and trailing non-zeros should especially never be removed.
- Dimensions may be mutated upwards _provided_ a warning is raised telling the user the dimension implicitly changed.
- Dimensions should never be changed silently unless the user passes an `allow_mutate` (or other appropriately named) flag to the called functions.

