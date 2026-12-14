# 8832: Comparing a symbol with a matrix symbol

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8832](https://github.com/sympy/sympy/issues/8832) |
| **State** | open |
| **Labels** | `matrices.expressions` |
| **Opened** | 2015-01-16 |
| **Updated** | 2019-03-22 |

## Body

We don't have any assumption `is_matrix`, neither in the old nor in the new assumptions system. I guess it is like that since we have a different class for these: `MatrixSymbol`, which is not even a subclass of `Symbol`. In this case, I'd expect that one will not be able to compare instances of the classes `Symbol` and `MatrixSymbol`. However,

``` python
>>> x = Symbol('x', real=True)
>>> A = MatrixSymbol('A', 2, 3)
>>> x < A
x < A
```

This should probably raise an error instead; which error? This is discussed briefly in #8830.

This also leads to the following error:

``` python
>>> solve(x < A)
```

raises

``` pytb
Traceback (most recent call last):
  File "<ipython-input-11-59ba69b135ec>", line 1, in <module>
    solve(x<A)
  File "sympy/solvers/solvers.py", line 695, in solve
    return reduce_inequalities(f, symbols=symbols)
  File "sympy/solvers/inequalities.py", line 553, in reduce_inequalities
    i = i.func(i.lhs.as_expr() - i.rhs.as_expr(), 0)
AttributeError: 'MatrixSymbol' object has no attribute 'as_expr'
```

