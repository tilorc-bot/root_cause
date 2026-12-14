# 5810: geometry element similarity

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5810](https://github.com/sympy/sympy/issues/5810) |
| **State** | open |
| **Labels** | `Bug`, `geometry`, `imported` |
| **Opened** | 2011-09-30 |
| **Updated** | 2021-11-19 |

## Body

The current definition of similarity only allows for objects being similar if they are the same except for scaling, so rotated objects don't compare as similar. It seems that the following could be done instead:

- Points, Parabolas and LinearEntities are always similar
- I'm not sure of the best way to tell if polygons are similar: make them canonical by orienting them so the vertex with the largest angle at the origin and the longest side from that vertex on the x axis and flipped so the centroid is above the x axis and then compare the angles and if that passes see if the sides are all the same to within a scale factor?

Original issue for #5810: http://code.google.com/p/sympy/issues/detail?id=2711
Original author: https://code.google.com/u/117933771799683895267/
Original owner: https://code.google.com/u/117933771799683895267/

