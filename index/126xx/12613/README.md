# 12613: [feature] add option for Polygon arbitrary_point to parameterize by segment position instead of total length

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12613](https://github.com/sympy/sympy/issues/12613) |
| **State** | open |
| **Labels** | `geometry` |
| **Opened** | 2017-05-02 |
| **Updated** | 2026-12-04 |

## Body

```
def arbitrary_point(self, t):  # modify to match existing functions
  args = []
  n = len(self.sides)
  for i,s in enumerate(self.sides):
    pt = s.arbitrary_point(t)
    pt = pt.subs(t, t-i)
    x = Mod(t, n)
    args.append((pt, And(i<=x,x<i+1)))
  return Piecewise(*args)
```

For example:

For `Polygon(Point2D(0,0),Point2D(0,1),Point2D(1,1),Point2D(3,0))` this would give
```
Piecewise(
(Point2D(0,t),And(Mod(t,4)<1,Mod(t,4)<>=0)),
(Point2D(t−1,1),And(Mod(t,4)<2,Mod(t,4)>=1)),
(Point2D(2∗t−3,−t+3),And(Mod(t,4)<3,Mod(t,4)>=2)),
(Point2D(3∗t−9,0),And(Mod(t,4)<4,Mod(t,4)>=3)))
```


