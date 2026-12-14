# 10086: solve generates a NaN comparison error

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10086](https://github.com/sympy/sympy/issues/10086) |
| **State** | open |
| **Labels** | `core.evalf`, `functions.elementary.piecewise`, `solvers.solve` |
| **Opened** | 2015-10-31 |
| **Updated** | 2020-03-08 |

## Body

``` python
>>> solve(Abs(x-4)-(x-1)/(x+2)-(x-3)/(x+1))
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "sympy\solvers\solvers.py", line 1194, in solve
    solution.sort(key=default_sort_key)
  File "sympy\core\numbers.py", line 1807, in __lt__
    return Rational.__lt__(self, other)
  File "sympy\core\numbers.py", line 1485, in __lt__
    return Expr.__lt__(expr, other)
  File "sympy\core\expr.py", line 301, in __lt__
    raise TypeError("Invalid NaN comparison")
TypeError: Invalid NaN comparison
```

It looks like the problem is that it is trying to sort the solution which contains a nan. One can see the solutions it is working with by requesting a set:

```
>>> print filldedent(solve(Abs(x-4)-(x-1)/(x+2)-(x-3)/(x+1), set=True))

([x], set([(1 + sqrt(6),), (Piecewise((2**(2/3)*(-4 + (1 +
sqrt(3)*I)*(2 + (-1 - sqrt(3)*I)*(6 + 2*sqrt(7)*I)**(1/3))*(6 +
2*sqrt(7)*I)**(1/3)/4)/((1 + sqrt(3)*I)*(3 + sqrt(7)*I)**(1/3)),
2**(2/3)*(4 + (1 + sqrt(3)*I)*(6 + 2*sqrt(7)*I)**(1/3)*(6 + (1 +
sqrt(3)*I)*(6 + 2*sqrt(7)*I)**(1/3))/4)/((1 + sqrt(3)*I)*(3 +
sqrt(7)*I)**(1/3)) <= 0), (nan, True)),), (-sqrt(6) + 1,), (nan,),
(-3,), (Piecewise((1 + 2*2**(2/3)/(3 + sqrt(7)*I)**(1/3) + 2**(1/3)*(3
+ sqrt(7)*I)**(1/3), -3 + 2*2**(2/3)/(3 + sqrt(7)*I)**(1/3) +
2**(1/3)*(3 + sqrt(7)*I)**(1/3) >= 0), (nan, True)),)]))
```

It's interesting to see that a Piecewise is present because it couldn't decide the sign of an expression.

BTW, the actual solutions (confirmed visually) are:

```
>>> nsolve(eq,-3)
mpf('-3.0')
>>> nsolve(eq,-1.5)
mpf('-1.4494897427831781')
>>> nsolve(eq,3.2)
mpf('3.4494897427831781')
>>> nsolve(eq,5)
mpf('4.8844837019393323')
```

