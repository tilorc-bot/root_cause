# 15580: Issues with MatrixExpr.from_index_summation from KroneckerProduct

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15580](https://github.com/sympy/sympy/issues/15580) |
| **State** | open |
| **Labels** | `Wrong Result`, `assumptions`, `matrices.expressions` |
| **Opened** | 2018-12-04 |
| **Updated** | 2019-03-05 |

## Body

From https://github.com/sympy/sympy/pull/15562#issuecomment-442641365.

```py
>>> i, j = symbols('i j', integer=True)
>>> X = MatrixSymbol('X', 1, n*m)
>>> A1 = MatrixSymbol("A1", n, 1)
>>> A2 = MatrixSymbol("A2", m, 1)
>>> expr = X*KroneckerProduct(A1, A2)
>>> MatrixExpr.from_index_summation(expr._entry(i, j))
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "./sympy/matrices/expressions/matexpr.py", line 587, in from_index_summation
    return remove_matelement(retexpr, *ind0)
  File "./sympy/matrices/expressions/matexpr.py", line 468, in remove_matelement
    return rule(expr)
  File "./sympy/strategies/core.py", line 44, in chain_rl
    expr = rule(expr)
  File "./sympy/strategies/traverse.py", line 15, in <lambda>
    return chain(lambda expr: sall(bottom_up(rule, fns), fns)(expr), rule)
  File "./sympy/strategies/traverse.py", line 37, in all_rl
    return new(op(expr), *args)
  File "./sympy/strategies/core.py", line 44, in chain_rl
    expr = rule(expr)
  File "./sympy/strategies/traverse.py", line 15, in <lambda>
    return chain(lambda expr: sall(bottom_up(rule, fns), fns)(expr), rule)
  File "./sympy/strategies/traverse.py", line 37, in all_rl
    return new(op(expr), *args)
  File "./sympy/strategies/core.py", line 44, in chain_rl
    expr = rule(expr)
  File "./sympy/strategies/traverse.py", line 15, in <lambda>
    return chain(lambda expr: sall(bottom_up(rule, fns), fns)(expr), rule)
  File "./sympy/strategies/traverse.py", line 37, in all_rl
    return new(op(expr), *args)
  File "./sympy/strategies/core.py", line 44, in chain_rl
    expr = rule(expr)
  File "./sympy/strategies/traverse.py", line 15, in <lambda>
    return chain(lambda expr: sall(bottom_up(rule, fns), fns)(expr), rule)
  File "./sympy/strategies/traverse.py", line 37, in all_rl
    return new(op(expr), *args)
  File "./sympy/strategies/core.py", line 44, in chain_rl
    expr = rule(expr)
  File "./sympy/matrices/expressions/matexpr.py", line 467, in <lambda>
    rule = bottom_up(lambda x: reduce(lambda a, b: a*b, x.args) if isinstance(x, (Mul, MatMul)) else x)
  File "./sympy/matrices/expressions/matexpr.py", line 467, in <lambda>
    rule = bottom_up(lambda x: reduce(lambda a, b: a*b, x.args) if isinstance(x, (Mul, MatMul)) else x)
  File "./sympy/core/decorators.py", line 91, in __sympifyit_wrapper
    return func(a, b)
  File "./sympy/core/decorators.py", line 132, in binary_op_wrapper
    return func(self, other)
  File "./sympy/core/expr.py", line 151, in __mul__
    return Mul(self, other)
  File "./sympy/core/operations.py", line 45, in __new__
    c_part, nc_part, order_symbols = cls.flatten(args)
  File "./sympy/core/mul.py", line 297, in flatten
    elif o.is_commutative:
AttributeError: is_commutative
>>> MatrixExpr.from_index_summation(expr._entry(i, j))
X[i, _i_1]*A1*A2.T
```

There are two bugs: one is that it gives AttributeError on the first call but works on the second call, and the other is that the answer is wrong and has a dummy symbol in it.
