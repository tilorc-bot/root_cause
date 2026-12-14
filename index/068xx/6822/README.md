# 6822: Multivariate Order()

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6822](https://github.com/sympy/sympy/issues/6822) |
| **State** | open |
| **Labels** | `Bug`, `Wrong Result`, `imported`, `series` |
| **Opened** | 2013-03-29 |
| **Updated** | 2021-11-19 |

## Body

```
Long time ago, we have: O((x + y)**2, x, y) == O(x**2 + x*y+ y**2, x, y) == O((x + 2*y)**2, x, y).  I'm not sure at all, that this is correct.  And to preserve such kind of transformations, I had to keep costly expand() call for multivariate O (see issue 6753 ).

Sadly, but we don't have any formal definition of O(f(x,y),x,y).  Moreover, the sentence "O(f(x, y), x, y) is transformed to O(f(x, y).as_leading_term(x,y).as_leading_term(y), x, y)" in the docstring for Order - seems to be wrong too (e.g., check that for f = x*(x + y)).

PS: see some discussion in https://github.com/sympy/sympy/pull/1930
```

Original issue for #6822: http://code.google.com/p/sympy/issues/detail?id=3723
Original author: https://code.google.com/u/113518207426301808764/
Referenced issues: #6753

