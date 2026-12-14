# 10218: AttributeError when solving Eq(1/x, 2) > 0

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10218](https://github.com/sympy/sympy/issues/10218) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2015-12-09 |
| **Updated** | 2019-08-05 |

## Body

The expression is kind of odd and I'm not sure right now what should be done with it, but I am just documenting the issue:

``` python
>>> solve(Eq(1/x, 2)>0)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "sympy\solvers\solvers.py", line 814, in solve
    return reduce_inequalities(f, symbols=symbols)
  File "sympy\solvers\inequalities.py", line 608, in reduce_inequalities
    rv = _reduce_inequalities(inequalities, symbols)
  File "sympy\solvers\inequalities.py", line 540, in _reduce_inequalities
    other.append(_solve_inequality(Relational(expr, 0, rel), gen))
  File "sympy\solvers\inequalities.py", line 493, in _solve_inequality
    return solve_univariate_inequality(ie, s)
  File "sympy\solvers\inequalities.py", line 457, in solve_univariate_inequality

    if valid((start + end)/2 if start != S.NegativeInfinity else end - 1):
  File "sympy\solvers\inequalities.py", line 430, in valid
    r = expr.func(v, 0)
  File "sympy\core\relational.py", line 407, in __new__
    r = cls._eval_relation(lhs, rhs)
  File "sympy\core\relational.py", line 728, in _eval_relation
    return _sympify(lhs.__gt__(rhs))
AttributeError: 'BooleanFalse' object has no attribute '__gt__'
```

