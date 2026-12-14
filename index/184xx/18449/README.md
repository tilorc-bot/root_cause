# 18449: incorrect solutions given by nonlinsolve

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18449](https://github.com/sympy/sympy/issues/18449) |
| **State** | open |
| **Labels** | `Wrong Result`, `solvers.solveset` |
| **Opened** | 2020-01-24 |
| **Updated** | 2020-06-16 |

## Body

The example from #17494 no longer raises, but the solution set seems to comprise a number of invalid solutions:
```
In [1]: f = (x**2 + y**2)**2 + (x**2 + z**2)**2 - 2*(2*x**2 + y**2 + z**2)                                                                 
In [2]: fx = diff(f, x); fy = diff(f, y); fz = diff(f, z)                                                                                  
In [3]: sol = nonlinsolve([fx, fy, fz], [x, y, z])                                                                                         
In [4]: ssol = FiniteSet(*(Tuple(*(simplify(w) for w in s)) for s in sol))                                                                 
In [5]: len(ssol)
Out[5]: 16                                                                                                                                 
In [6]: for (xs, ys, zs) in ssol:
   ...:     d = {x: xs, y: ys, z: zs}
   ...:     print(list(simplify(_.subs(d)) for _ in (fx, fy, fz)))
   ...:
[0, 4*y*(y**2 - 1), 0]
[0, 4*y*(y**2 - 1), 4*z*(z**2 - 1)]
[0, 4*z*(z**2 - 1), 4*z*(z**2 - 1)]
[0, 4*z*(1 - z**2), 4*z*(z**2 - 1)]
[0, 4*(z**2 - 1)*sqrt(z**2), 4*z*(z**2 - 1)]
[0, 4*(1 - z**2)*sqrt(z**2), 4*z*(z**2 - 1)]
[0, 0, 0]
[0, 0, 0]
[0, 0, 0]
[0, 2*y**3, 0]
[0, 2*y**3, 0]
[0, 0, 0]
[0, 0, 0]
[0, 0, 0]
[0, 0, 0]
[0, 0, 0]
```

For reference here's the relevant excerpt from the test file: https://github.com/sympy/sympy/blob/bbb3bf2897c29b7306a422fb8ff8893abfd27b49/sympy/solvers/tests/test_solveset.py#L181-L198
