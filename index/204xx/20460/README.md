# 20460: Triangle().area for zero-area triangle results in AttributeError

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20460](https://github.com/sympy/sympy/issues/20460) |
| **State** | open |
| **Labels** | `geometry` |
| **Opened** | 2020-11-20 |
| **Updated** | 2021-03-26 |

## Body

`Triangle(Point(0,0),Point(0,1),Point(0,0.5)).area`
results in 
AttributeError                            Traceback (most recent call last)
<ipython-input-11-4686e8494747> in <module>
----> 1 Triangle(Point(0,0),Point(0,1),Point(0,0.5)).area

AttributeError: 'Segment2D' object has no attribute 'area'

I'm new to the project and understand that there may be some good reasons to cast a zero-area Triangle to a Segment2D; I would also strongly argue that Triangle() and its functions should work correctly for arbitrary user-inputted or randomly-generated points. Perhaps a simple fix is to implement Segment2D.area and any other functions for finite-area polygons?
