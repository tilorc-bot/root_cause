# 2715: Support constraints in solve

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#2715](https://github.com/sympy/sympy/issues/2715) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2013-12-26 |
| **Updated** | 2020-03-07 |

## Body

It would be nice if solve() did the right thing with boolean expressions:

``` py
In [6]: x1, x2, x3, x4 = symbols('x1:5')

In [7]: solve([x2, x3, x1 + x4, x1**3 - x1, x2**3 - x2, x3**3 - x3, x4**3 - x4], [x1, x2, x3, x4], dict=True)
Out[7]: [{x₁: -1, x₂: 0, x₃: 0, x₄: 1}, {x₁: 0, x₂: 0, x₃: 0, x₄: 0}, {x₁: 1, x₂: 0, x₃: 0, x₄: -1}]

In [9]: solve([x2, x3, x1 + x4, x1**3 - x1, x2**3 - x2, x3**3 - x3, x4**3 - x4, Not(And(Eq(x1, 0), Eq(x2, 0), Eq(x3, 0), Eq(x4, 0)))], [x1, x2, x3, x4], dict=True)
---------------------------------------------------------------------------
AttributeError                            Traceback (most recent call last)
<ipython-input-9-f23b387e01c8> in <module>()
----> 1 solve([x2, x3, x1 + x4, x1**3 - x1, x2**3 - x2, x3**3 - x3, x4**3 - x4, Not(And(Eq(x1, 0), Eq(x2, 0), Eq(x3, 0), Eq(x4, 0)))], [x1, x2, x3, x4], dict=True)

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/solvers/solvers.py in solve(f, *symbols, **flags)
    901         solution = _solve(f[0], *symbols, **flags)
    902     else:
--> 903         solution = _solve_system(f, symbols, **flags)
    904
    905     #

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/solvers/solvers.py in _solve_system(exprs, symbols, **flags)
   1433     for j, g in enumerate(exprs):
   1434         dens.update(denoms(g, symbols))
-> 1435         i, d = _invert(g, *symbols)
   1436         g = d - i
   1437         g = exprs[j] = g.as_numer_denom()[0]

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/solvers/solvers.py in _invert(eq, *symbols, **kwargs)
   2421         was = lhs
   2422         while True:
-> 2423             indep, dep = lhs.as_independent(*symbols)
   2424
   2425             # dep + indep == rhs

AttributeError: 'Or' object has no attribute 'as_independent'
```

I would expect the Not(And(...)) to exclude the trivial solution. I think it's just a matter of plugging the solution into the Boolean and excluding it if it simplifies to False.

