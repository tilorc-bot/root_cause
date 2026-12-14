# 15283: ValueError: intersection of ellipse

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15283](https://github.com/sympy/sympy/issues/15283) |
| **State** | open |
| **Labels** | `geometry` |
| **Opened** | 2018-09-24 |
| **Updated** | 2019-01-31 |

## Body

Env: sympy-1.3 (mpmath-1.0.0), on Linux
Issue: The computing of intersection of 2 ellipses can sometimes raise issues. For example,
el1 = Ellipse(Point(0, 0), 2, 1)
el2 = Ellipse(Point(5, 0), 2, 1)
el3 = Ellipse(Point(3, 5), 4, 3)
el1.intersect(el2) # good, no intersection, but has Complex solutions in maths.
el1.intersect(el3) # ValueError: Imaginary coordinates are not permitted
