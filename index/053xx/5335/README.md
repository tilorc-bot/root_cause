# 5335: solve fails for polysys with multiple solutions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5335](https://github.com/sympy/sympy/issues/5335) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `polys` |
| **Opened** | 2011-03-26 |
| **Updated** | 2021-11-19 |

## Body

```
Here is the original problem:

    >>> var('lam a0 conc')
    (lam, a0, conc)
    >>> eqs = [lam+2*y-a0*(1 - x/2)*x-0.005*x/2*x, a0*(1 - x/
    ... 2)*x-1*y-0.743436700916726*y, x+y-conc]
    >>> sym=[x,y,a0]
    >>> solve(eqs, sym)
    Traceback (most recent call last):
    ...
    sympy.polys.polyerrors.DomainError: can't compute a Groebner basis over RR

So the reals present a problem. Change them to rationals:

    >>> reqs=[nsimplify(e,rational=True) for e in eqs]
    >>> solve(reqs, sym)
    Traceback (most recent call last):
      File "<stdin>", line 1, in <module>
      File "sympy\solvers\solvers.py", line 385, in solve
        soln = solve_poly_system(polys)
      File "sympy\solvers\polysys.py", line 45, in solve_poly_system
        return solve_generic(polys, opt)
      File "sympy\solvers\polysys.py", line 179, in solve_generic
        result = solve_reduced_system(polys, opt.gens, entry=True)
      File "sympy\solvers\polysys.py", line 149, in solve_reduced_system
        raise NotImplementedError("only zero-dimensional systems supported (finite n
    umber of solutions)")
    NotImplementedError: only zero-dimensional systems supported (finite number of s
    olutions)

Try solve this by hand:
    >>> yy = solve(reqs[0],y)[0]
    >>> a00 = solve(reqs[1].subs(y,yy),a0)[0]
    >>> xx = solve(reqs[2].subs(((y,yy), (a0,a00)),x)
    >>> len(xx)
    2

So the problem appears to be that there are two solutions? The error message mentions finite number of solutions. Does it really mean that there should be a single solution?
```

Original issue for #5335: http://code.google.com/p/sympy/issues/detail?id=2236
Original author: https://code.google.com/u/117933771799683895267/
Original owner: https://code.google.com/u/117933771799683895267/

