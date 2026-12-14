# 16532: simplifying infinite sums containing piecewise functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16532](https://github.com/sympy/sympy/issues/16532) |
| **State** | open |
| **Labels** | `concrete`, `functions.elementary.piecewise`, `series` |
| **Opened** | 2019-04-02 |
| **Updated** | 2019-08-19 |

## Body

I am running the following in my jupyter-notebook.

    from sympy import *
    
    B = IndexedBase('B')
    x, L = symbols('x L', real=True)
    n = Symbol('n', integer=True)
    n = Idx(n, (0, oo))
    Bn = Indexed('B', n)
    m = Symbol('m', integer=True)
    
    Sum(Piecewise((0, Ne(m, n)), (L, True))*B[n], (n, 0, oo)).doit()

The last expression should evaluate to $L B_m$. I have tried using `simplify`, `doit`, `limit` and `evalf` methods on it to without success. I also found more similar issues in [github][1] but couldn't taylor this to my specific problem.

I also tried fiddling around with the underlying assumptions for integer `m` but couldn't find anything suitable.

Is there any direct or indirect way to get `sympy` to simplify infinite sums containing piecewise functions? 

Just as an aside this code below works:

    p = Piecewise((1, n<5), (0, True))
    Sum(p, (n, 1, oo)).evalf()


  [1]: https://github.com/sympy/sympy/issues/8322
