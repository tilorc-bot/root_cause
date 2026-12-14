# 20739: E and variance fail for Matrix distributions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20739](https://github.com/sympy/sympy/issues/20739) |
| **State** | open |
| **Labels** | `stats` |
| **Opened** | 2021-01-05 |
| **Updated** | 2023-02-27 |

## Body

@czgdp1807 
This is the output you get if you call Expectation or variance
```python
>>> from sympy.stats import density, MatrixStudentT, E, variance
>>> v = 2
>>> M = MatrixStudentT('M', v, [[1, 2]], [[1, 0], [0, 1]], [1])
>>> E(M)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/home/evilmorty/Documents/sympy/sympy/stats/rv.py", line 770, in expectation
    return Expectation(expr, condition).doit(**kwargs)
  File "/home/evilmorty/Documents/sympy/sympy/stats/symbolic_probability.py", line 275, in doit
    result = pspace(expr).compute_expectation(expr, evaluate=for_rewrite)
TypeError: compute_expectation() got an unexpected keyword argument 'evaluate'
>>> variance(M)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/home/evilmorty/Documents/sympy/sympy/stats/rv_interface.py", line 73, in variance
    return cmoment(X, 2, condition, **kwargs)
  File "/home/evilmorty/Documents/sympy/sympy/stats/rv_interface.py", line 229, in cmoment
    return CentralMoment(X, n, condition).doit()
  File "/home/evilmorty/Documents/sympy/sympy/stats/symbolic_probability.py", line 669, in doit
    return self.rewrite(Expectation).doit(**hints)
  File "/home/evilmorty/Documents/sympy/sympy/core/basic.py", line 1769, in rewrite
    return self._eval_rewrite(None, rule, **hints)
  File "/home/evilmorty/Documents/sympy/sympy/core/basic.py", line 1688, in _eval_rewrite
    rewritten = getattr(self, rule)(*args, **hints)
  File "/home/evilmorty/Documents/sympy/sympy/stats/symbolic_probability.py", line 673, in _eval_rewrite_as_Expectation
    return Moment(X, n, mu, condition, **kwargs).rewrite(Expectation)
  File "/home/evilmorty/Documents/sympy/sympy/core/basic.py", line 1769, in rewrite
    return self._eval_rewrite(None, rule, **hints)
  File "/home/evilmorty/Documents/sympy/sympy/core/basic.py", line 1688, in _eval_rewrite
    rewritten = getattr(self, rule)(*args, **hints)
  File "/home/evilmorty/Documents/sympy/sympy/stats/symbolic_probability.py", line 615, in _eval_rewrite_as_Expectation
    return Expectation((X - c)**n, condition)
  File "/home/evilmorty/Documents/sympy/sympy/matrices/expressions/matexpr.py", line 28, in __sympifyit_wrapper
    return func(a, b)
  File "/home/evilmorty/Documents/sympy/sympy/core/decorators.py", line 137, in binary_op_wrapper
    return func(self, other)
  File "/home/evilmorty/Documents/sympy/sympy/matrices/expressions/matexpr.py", line 115, in __sub__
    return MatAdd(self, -other, check=True).doit()
  File "/home/evilmorty/Documents/sympy/sympy/matrices/expressions/matexpr.py", line 97, in __neg__
    return MatMul(S.NegativeOne, self).doit()
  File "/home/evilmorty/Documents/sympy/sympy/matrices/expressions/matmul.py", line 172, in doit
    args = [arg.doit(**kwargs) for arg in self.args]
  File "/home/evilmorty/Documents/sympy/sympy/matrices/expressions/matmul.py", line 172, in <listcomp>
    args = [arg.doit(**kwargs) for arg in self.args]
  File "/home/evilmorty/Documents/sympy/sympy/stats/symbolic_probability.py", line 275, in doit
    result = pspace(expr).compute_expectation(expr, evaluate=for_rewrite)
TypeError: compute_expectation() got an unexpected keyword argument 'evaluate'
```

_Originally posted by @ks147 in https://github.com/sympy/sympy/issues/20651#issuecomment-753863477_
