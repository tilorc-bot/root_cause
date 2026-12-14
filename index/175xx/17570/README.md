# 17570: Solve should be able to handle equations with Tuples in

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17570](https://github.com/sympy/sympy/issues/17570) |
| **State** | open |
| **Labels** | `solvers` |
| **Opened** | 2019-09-02 |
| **Updated** | 2019-09-07 |

## Body

```
>>> from sympy import *
>>> x = Symbol('x')

>>> solve(Eq(x, (1, 2)), x)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/Users/enojb/current/sympy/sympy/sympy/solvers/solvers.py", line 982, in solve
    fi = fi.rewrite(Add, evaluate=False)
  File "/Users/enojb/current/sympy/sympy/sympy/core/basic.py", line 1804, in rewrite
    return self._eval_rewrite(None, rule, **hints)
  File "/Users/enojb/current/sympy/sympy/sympy/core/basic.py", line 1711, in _eval_rewrite
    rewritten = getattr(self, rule)(*args, **hints)
  File "/Users/enojb/current/sympy/sympy/sympy/core/relational.py", line 511, in _eval_rewrite_as_Add
    args = Add.make_args(L) + Add.make_args(-R)
TypeError: bad operand type for unary -: 'Tuple'

>>> solve(Eq((1, x), (1, 2)), x)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/Users/enojb/current/sympy/sympy/sympy/solvers/solvers.py", line 982, in solve
    fi = fi.rewrite(Add, evaluate=False)
  File "/Users/enojb/current/sympy/sympy/sympy/core/basic.py", line 1804, in rewrite
    return self._eval_rewrite(None, rule, **hints)
  File "/Users/enojb/current/sympy/sympy/sympy/core/basic.py", line 1711, in _eval_rewrite
    rewritten = getattr(self, rule)(*args, **hints)
  File "/Users/enojb/current/sympy/sympy/sympy/core/relational.py", line 511, in _eval_rewrite_as_Add
    args = Add.make_args(L) + Add.make_args(-R)
TypeError: bad operand type for unary -: 'Tuple'

>>> solve(Eq((1, 2), x), x)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/Users/enojb/current/sympy/sympy/sympy/solvers/solvers.py", line 1169, in solve
    solution = _solve(f[0], *symbols, **flags)
  File "/Users/enojb/current/sympy/sympy/sympy/solvers/solvers.py", line 1506, in _solve
    f_num, sol = solve_linear(f, symbols=symbols)
  File "/Users/enojb/current/sympy/sympy/sympy/solvers/solvers.py", line 2081, in solve_linear
    n, d = eq.as_numer_denom()
  File "/Users/enojb/current/sympy/sympy/sympy/core/add.py", line 467, in as_numer_denom
    content, expr = self.primitive()
  File "/Users/enojb/current/sympy/sympy/sympy/core/add.py", line 936, in primitive
    c, m = a.as_coeff_Mul()
AttributeError: 'Tuple' object has no attribute 'as_coeff_Mul'
```
