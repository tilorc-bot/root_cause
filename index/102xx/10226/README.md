# 10226: solveset doesn't handle high-order EX polynomials

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10226](https://github.com/sympy/sympy/issues/10226) |
| **State** | open |
| **Labels** | `solvers.solve`, `solvers.solveset` |
| **Opened** | 2015-12-10 |
| **Updated** | 2021-08-21 |

## Body

``` python
>>> eq = x**5+x-sqrt(2)
>>> solveset(eq,x,S.Reals)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "<stdin>", line 1, in <lambda>
  File "sympy\solvers\solveset.py", line 967, in solveset
    return solveset_real(f, symbol)
  File "sympy\solvers\solveset.py", line 511, in solveset_real
    as_poly_solver=_solve_as_poly_real)
  File "sympy\solvers\solveset.py", line 531, in _solve_as_rational
    return as_poly_solver(g, symbol)
  File "sympy\solvers\solveset.py", line 630, in _solve_as_poly_real
    invert_func=invert_real)
  File "sympy\solvers\solveset.py", line 576, in _solve_as_poly
    solns = poly.all_roots()
  File "sympy\polys\polytools.py", line 3362, in all_roots
    roots = sympy.polys.rootoftools.RootOf.all_roots(f, radicals=radicals)
  File "sympy\polys\rootoftools.py", line 149, in all_roots
    return cls._get_roots("_all_roots", poly, radicals)
  File "sympy\polys\rootoftools.py", line 509, in _get_roots
    coeff, poly = cls._preprocess_roots(poly)
  File "sympy\polys\rootoftools.py", line 488, in _preprocess_roots
    "sorted roots not supported over %s" % dom)
NotImplementedError: sorted roots not supported over EX
```

When trying to solve the inequality, EmptySet is returned:

``` python
>>> solveset(eq>0,x,S.Reals)
EmptySet()
```

The correct interval is `x > RootOf(x**10 + 2*x**6 + x**2 - 2, 1)`

``` python
>>> eq.subs(x,RootOf(x**10 + 2*x**6 + x**2 - 2, 1)).n()
0.e-124
>>> eq.subs(x,RootOf(x**10 + 2*x**6 + x**2 - 2, 1)+1).n()
24.0534761294837
```

