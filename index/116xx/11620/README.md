# 11620: points are reordered on Segment's constructor

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11620](https://github.com/sympy/sympy/issues/11620) |
| **State** | open |
| **Labels** | `diffgeom` |
| **Opened** | 2016-09-16 |
| **Updated** | 2019-03-13 |

## Body

In the source code for Segment's constructor: 

```
 # Reorder the two points under the following ordering:
 #   if p1.x != p2.x then p1.x < p2.x
 #   if p1.x == p2.x then p1.y < p2.y
```

Maybe this makes some internal calculations easier, but I can't think of ANY reason why this would be desirable default behavior. If I construct a segment as `s = Segment(p1,p2)` I'm expecting to access  `p1` when I do `s.p1`.

Every single application I've written with sympy I have to rewrite the Segment class just so I can get this basic consistency. It seems like extra work for no added value and makes usage less intuitive. 

If some internal calculation expects the listed conditions to be true, maybe there should be a private method which grooms the data as needed. 

