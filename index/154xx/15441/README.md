# 15441: remove linear subsets from systems of equations

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15441](https://github.com/sympy/sympy/issues/15441) |
| **State** | open |
| **Labels** | `Performance`, `solvers.solveset` |
| **Opened** | 2018-10-30 |
| **Updated** | 2024-09-10 |

## Body

In #15422 there is a system of equations identified which runs into problem with `nonlinsolve` that might be resolved, but there is also the issue that systems of equations may be partially linear and those subsets of equations could be profitably removed and solved. This might remove other non-linearity (at best) or simply reduce the number of equations that need to be processed by a more general algorithm. Neither solvers nor solveset algorithms implement this.

In this set of equations takes from #15422, all but 4 equations can be recursively handled as linear and then the 4 remaining equations can be solved:
```
-x10 - (x8 + 1)/(-x1*x12 + (x10 + 3)*(x8 + 1)) + 2
-x12 - x12/(-x1*x12 + (x10 + 3)*(x8 + 1))
-x1 - x1/(-x1*x12 + (x10 + 3)*(x8 + 1))
-x8 - (x10 + 3)/(-x1*x12 + (x10 + 3)*(x8 + 1)) + 2
````
Here is the full equation set:
```
riccati = (-x15 + 1, -x30 + 1, -x20, -x2, -x27, -x0, -x5 + 1, x11*(-x0*(x10 +
3)/(-x1*x12 + (x10 + 3)*(x8 + 1)) + x12*x20/(-x1*x12 + (x10 + 3)*(x8 +
1))) + x15 - x17 - x29*(-x0*x1/(-x1*x12 + (x10 + 3)*(x8 + 1)) +
x20*(x8 + 1)/(-x1*x12 + (x10 + 3)*(x8 + 1))) + 1, -x25 + x30 +
x32*(-x0*(x10 + 3)/(-x1*x12 + (x10 + 3)*(x8 + 1)) + x12*x20/(-x1*x12 +
(x10 + 3)*(x8 + 1))) - x6*(-x0*x1/(-x1*x12 + (x10 + 3)*(x8 + 1)) +
x20*(x8 + 1)/(-x1*x12 + (x10 + 3)*(x8 + 1))), -x19, x2 -
x21*(-x0*x1/(-x1*x12 + (x10 + 3)*(x8 + 1)) + x20*(x8 + 1)/(-x1*x12 +
(x10 + 3)*(x8 + 1))) + x33*(-x0*(x10 + 3)/(-x1*x12 + (x10 + 3)*(x8 +
1)) + x12*x20/(-x1*x12 + (x10 + 3)*(x8 + 1))) - x7,
-x18*(-x0*x1/(-x1*x12 + (x10 + 3)*(x8 + 1)) + x20*(x8 + 1)/(-x1*x12 +
(x10 + 3)*(x8 + 1))) + x27 - x35 + x4*(-x0*(x10 + 3)/(-x1*x12 + (x10 +
3)*(x8 + 1)) + x12*x20/(-x1*x12 + (x10 + 3)*(x8 + 1))), -x29,
x11*(x12*x25/(-x1*x12 + (x10 + 3)*(x8 + 1)) - x35*(x10 + 3)/(-x1*x12 +
(x10 + 3)*(x8 + 1))) - x29*(-x1*x35/(-x1*x12 + (x10 + 3)*(x8 + 1)) +
x25*(x8 + 1)/(-x1*x12 + (x10 + 3)*(x8 + 1))) + x5 - x6, -x10 + x17 +
x32*(x12*x25/(-x1*x12 + (x10 + 3)*(x8 + 1)) - x35*(x10 + 3)/(-x1*x12 +
(x10 + 3)*(x8 + 1))) - x6*(-x1*x35/(-x1*x12 + (x10 + 3)*(x8 + 1)) +
x25*(x8 + 1)/(-x1*x12 + (x10 + 3)*(x8 + 1))), -x21, -x18 + x19 -
x21*(-x1*x35/(-x1*x12 + (x10 + 3)*(x8 + 1)) + x25*(x8 + 1)/(-x1*x12 +
(x10 + 3)*(x8 + 1))) + x33*(x12*x25/(-x1*x12 + (x10 + 3)*(x8 + 1)) -
x35*(x10 + 3)/(-x1*x12 + (x10 + 3)*(x8 + 1))), -x12 -
x18*(-x1*x35/(-x1*x12 + (x10 + 3)*(x8 + 1)) + x25*(x8 + 1)/(-x1*x12 +
(x10 + 3)*(x8 + 1))) + x4*(x12*x25/(-x1*x12 + (x10 + 3)*(x8 + 1)) -
x35*(x10 + 3)/(-x1*x12 + (x10 + 3)*(x8 + 1))) + x7, -x16, -x9, -x31,
-x13 + 1, -x26 - 1, -x28, -x22, x11*(x12*x31/(-x1*x12 + (x10 + 3)*(x8
+ 1)) - x28*(x10 + 3)/(-x1*x12 + (x10 + 3)*(x8 + 1))) - x14 + x16 -
x29*(-x1*x28/(-x1*x12 + (x10 + 3)*(x8 + 1)) + x31*(x8 + 1)/(-x1*x12 +
(x10 + 3)*(x8 + 1))), x32*(x12*x31/(-x1*x12 + (x10 + 3)*(x8 + 1)) -
x28*(x10 + 3)/(-x1*x12 + (x10 + 3)*(x8 + 1))) - x34 -
x6*(-x1*x28/(-x1*x12 + (x10 + 3)*(x8 + 1)) + x31*(x8 + 1)/(-x1*x12 +
(x10 + 3)*(x8 + 1))) + x9, -x24 - 1, x13 - x21*(-x1*x28/(-x1*x12 +
(x10 + 3)*(x8 + 1)) + x31*(x8 + 1)/(-x1*x12 + (x10 + 3)*(x8 + 1))) -
x23 + x33*(x12*x31/(-x1*x12 + (x10 + 3)*(x8 + 1)) - x28*(x10 +
3)/(-x1*x12 + (x10 + 3)*(x8 + 1))) + 1, -x18*(-x1*x28/(-x1*x12 + (x10
+ 3)*(x8 + 1)) + x31*(x8 + 1)/(-x1*x12 + (x10 + 3)*(x8 + 1))) + x26 -
x3 + x4*(x12*x31/(-x1*x12 + (x10 + 3)*(x8 + 1)) - x28*(x10 +
3)/(-x1*x12 + (x10 + 3)*(x8 + 1))), -x11, x11*(x12*x34/(-x1*x12 + (x10
+ 3)*(x8 + 1)) - x3*(x10 + 3)/(-x1*x12 + (x10 + 3)*(x8 + 1))) + x22 -
x29*(-x1*x3/(-x1*x12 + (x10 + 3)*(x8 + 1)) + x34*(x8 + 1)/(-x1*x12 +
(x10 + 3)*(x8 + 1))) - x32, -x1 + x14 + x32*(x12*x34/(-x1*x12 + (x10 +
3)*(x8 + 1)) - x3*(x10 + 3)/(-x1*x12 + (x10 + 3)*(x8 + 1))) -
x6*(-x1*x3/(-x1*x12 + (x10 + 3)*(x8 + 1)) + x34*(x8 + 1)/(-x1*x12 +
(x10 + 3)*(x8 + 1))), -x33, -x21*(-x1*x3/(-x1*x12 + (x10 + 3)*(x8 +
1)) + x34*(x8 + 1)/(-x1*x12 + (x10 + 3)*(x8 + 1))) + x24 +
x33*(x12*x34/(-x1*x12 + (x10 + 3)*(x8 + 1)) - x3*(x10 + 3)/(-x1*x12 +
(x10 + 3)*(x8 + 1))) - x4, -x18*(-x1*x3/(-x1*x12 + (x10 + 3)*(x8 + 1))
+ x34*(x8 + 1)/(-x1*x12 + (x10 + 3)*(x8 + 1))) + x23 +
x4*(x12*x34/(-x1*x12 + (x10 + 3)*(x8 + 1)) - x3*(x10 + 3)/(-x1*x12 +
(x10 + 3)*(x8 + 1))) - x8)
```
Here are the solutions and demonstration that they are solutions:
```
sol = [{x1: 0, x8: 1/2 + sqrt(5)/2, x10: -1/2 + sqrt(21)/2, x12: 0, x33: 0,
x11: 0, x24: -1, x22: 0, x28: 0, x26: -1, x13: 1, x31: 0, x9: 0, x16:
0, x21: 0, x29: 0, x19: 0, x5: 1, x0: 0, x27: 0, x2: 0, x20: 0, x30:
1, x15: 1, x4: -1, x32: 0, x3: -1, x23: 2, x34: 0, x14: 0, x18: 0, x6:
1, x35: 0, x7: 0, x25: 1, x17: 2}, {x1: 0, x8: 1/2 + sqrt(5)/2, x10:
-sqrt(21)/2 - 1/2, x12: 0, x33: 0, x11: 0, x24: -1, x22: 0, x28: 0,
x26: -1, x13: 1, x31: 0, x9: 0, x16: 0, x21: 0, x29: 0, x19: 0, x5: 1,
x0: 0, x27: 0, x2: 0, x20: 0, x30: 1, x15: 1, x4: -1, x32: 0, x3: -1,
x23: 2, x34: 0, x14: 0, x18: 0, x6: 1, x35: 0, x7: 0, x25: 1, x17: 2},
{x1: 0, x8: -sqrt(5)/2 + 1/2, x10: -1/2 + sqrt(21)/2, x12: 0, x33: 0,
x11: 0, x24: -1, x22: 0, x28: 0, x26: -1, x13: 1, x31: 0, x9: 0, x16:
0, x21: 0, x29: 0, x19: 0, x5: 1, x0: 0, x27: 0, x2: 0, x20: 0, x30:
1, x15: 1, x4: -1, x32: 0, x3: -1, x23: 2, x34: 0, x14: 0, x18: 0, x6:
1, x35: 0, x7: 0, x25: 1, x17: 2}, {x1: 0, x8: -sqrt(5)/2 + 1/2, x10:
-sqrt(21)/2 - 1/2, x12: 0, x33: 0, x11: 0, x24: -1, x22: 0, x28: 0,
x26: -1, x13: 1, x31: 0, x9: 0, x16: 0, x21: 0, x29: 0, x19: 0, x5: 1,
x0: 0, x27: 0, x2: 0, x20: 0, x30: 1, x15: 1, x4: -1, x32: 0, x3: -1,
x23: 2, x34: 0, x14: 0, x18: 0, x6: 1, x35: 0, x7: 0, x25: 1, x17: 2}]

>>> [set([i.subs(s).simplify() for i in riccati]) for s in sol]
[{0}, {0}, {0}, {0}]
```
