# 19398: generalize Circle to n-Dimensional Spere

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19398](https://github.com/sympy/sympy/issues/19398) |
| **State** | open |
| **Labels** | `geometry` |
| **Opened** | 2020-05-22 |
| **Updated** | 2020-06-12 |

## Body

Hi, I am currently trying to solve a packing problem that I want to generalize to nd-space.
Example in 2D:
Given 2 Circles, c1 and c2, we can find 0-2 positions for a third circle of given radius that perfectly touches c1 and c2 (0,1,2 positions if (c1.r + c2.r + 2 * c3.r >, =, < distance between c1 and c2). We find that point by using the intersection of c1 with radius c1.r + c3.r and c2 with c2.r + c3.r.

However, Circle is only defined for 2d. What would be great is to have the position as a tuple of n-length for nd-space.
Instead of having (x, y) we would have (a1, a2, ..., an) for n-dimensions.

This would make it easier to solve packing problems of n dimensions.
