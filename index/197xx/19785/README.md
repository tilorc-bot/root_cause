# 19785: ValueError using nonlinsolve 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19785](https://github.com/sympy/sympy/issues/19785) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2020-07-16 |
| **Updated** | 2020-07-16 |

## Body

```python
>>> from sympy.abc import x, y
>>> from sympy import nonlinsolve
>>> eqlist = eqlist = [3*x**5*y - 2*x**4 + 10*x**3*y**3 - 23*x**3*y - 12*x**2*y**2 + 11*x**2 \
+ 3*x*y**5 - 23*x*y**3 + 34*x*y - 2*y**4 + 11*y**2 + 6, \
15*x**4*y - 8*x**3 + 30*x**2*y**3 - 69*x**2*y - 24*x*y**2 + 22*x + 3*y**5 - 23*y**3 + 34*y, \
3*x**5 + 30*x**3*y**2 - 23*x**3 - 24*x**2*y + 15*x*y**4 - 69*x*y**2 + 34*x - 8*y**3 + 22*y]
>>>
>>> nonlinsolve((eqlist, [x, y])
  File "<stdin>", line 1, in <module>
  File "/home/faisal/sympy/sympy/solvers/solveset.py", line 3524, in nonlinsolve
    polys_expr + nonpolys, symbols, exclude=denominators)
  File "/home/faisal/sympy/sympy/solvers/solveset.py", line 3189, in substitution
    old_result, solveset_real)
  File "/home/faisal/sympy/sympy/solvers/solveset.py", line 3095, in _solve_using_known_values
    depen1, depen2 = (eq2.rewrite(Add)).as_independent(*unsolved_syms)
  File "/home/faisal/sympy/sympy/core/basic.py", line 1780, in rewrite
    return self._eval_rewrite(None, rule, **hints)
  File "/home/faisal/sympy/sympy/core/basic.py", line 1678, in _eval_rewrite
    for a in self.args]
  File "/home/faisal/sympy/sympy/core/basic.py", line 1678, in <listcomp>
    for a in self.args]
  File "/home/faisal/sympy/sympy/core/basic.py", line 1678, in _eval_rewrite
    for a in self.args]
  File "/home/faisal/sympy/sympy/core/basic.py", line 1678, in <listcomp>
    for a in self.args]
  File "/home/faisal/sympy/sympy/core/basic.py", line 1678, in _eval_rewrite
    for a in self.args]
  File "/home/faisal/sympy/sympy/core/basic.py", line 1678, in <listcomp>
    for a in self.args]
  File "/home/faisal/sympy/sympy/core/basic.py", line 1688, in _eval_rewrite
    return self.func(*args) if hints.get('evaluate', True) else self
  File "/home/faisal/sympy/sympy/functions/elementary/piecewise.py", line 32, in __new__
    not `%s`''' % func_name(cond)))
TypeError: 
Second argument must be a Boolean, not `Add`
```
