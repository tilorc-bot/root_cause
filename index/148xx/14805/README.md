# 14805: More effective backsubstitution in solve_poly_system()

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14805](https://github.com/sympy/sympy/issues/14805) |
| **State** | open |
| **Labels** | `solvers` |
| **Opened** | 2018-06-17 |
| **Updated** | 2019-02-09 |

## Body

The solve_poly_system function, which is used for solving systems of polynomial equations, currently implements the backsubstitution method: construct groebner basis w.r.t. the lexicographic ordering and then use backsubstitution to find all solutions, starting with the univariate basis polynomial. If you look into the implementation of solve_poly_system, you can see that at each step of the backsubstitution, the groebner basis is computed again from scratch. Computation of groebner basis can be very expensive and you don't want to do it more than once if it's not necessary. In this case, it is quite easy to implement the backsubstitution method in a way that constructs the groebner basis only once.

So unless there is a reason why the groebner basis is computed from scratch at each step, I suggest I could fix this.
