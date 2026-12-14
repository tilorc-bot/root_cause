# 4058: make sympy do vector manipulations

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4058](https://github.com/sympy/sympy/issues/4058) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `matrices` |
| **Opened** | 2008-07-24 |
| **Updated** | 2021-11-19 |

## Body

bc.. Justin in sage-devel:

Here, I use the single quote for
a transpose.

g(v) = (A'v + w)' exp(B'v + u - 1)

so, v and u are vectors, and A and B are matrices.  Now the gradient
of g is (if I worked this out correctly):

dg(v)/dv = exp(B'v + u - 1) 1'  . B' + exp(B'v + u - 1) 1' . B' . (B'v
- u - 1) 1'

Here, I use " . " for the element-wise product, and " 1' " to
represent a row vector of ones.  I don't believe it is possible to
represent the output with out both of these tricks.

I hope this helps to get a feeling for what would need to be done in
order to do these things automatically.  It seems very challenging to
me.  I actually checked out Mathematica on the recommendation of Tim
Lahey above, and while it can handle simple cases like x' A x, so far
as I can tell, it can't handle things like the above.

p. Original issue for "#4058":https://github.com/sympy/sympy/issues/4058: "http://code.google.com/p/sympy/issues/detail?id=959":http://code.google.com/p/sympy/issues/detail?id=959

p. Original author: "https://code.google.com/u/104039945248245758823/":https://code.google.com/u/104039945248245758823/

