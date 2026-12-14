# 7169: Subs instance fails with evaluation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7169](https://github.com/sympy/sympy/issues/7169) |
| **State** | open |
| **Labels** | `core`, `core.evalf`, `imported` |
| **Opened** | 2013-10-24 |
| **Updated** | 2019-04-15 |

## Body

```
>>> Eq(x,0).diff(x).subs(x,1)
Subs(Derivative(x == 0, x), (x,), (1,))
>>> _.n()

this generates a recursion error, the last several lines of which are:

  File "sympy\core\function.py", line 1410, in evalf
    return self.doit().evalf(**options)
  File "sympy\core\function.py", line 1410, in evalf
    return self.doit().evalf(**options)
  File "sympy\core\function.py", line 1406, in doit
    return self.expr.doit().subs(list(zip(self.variables, self.point)))
  File "sympy\core\function.py", line 1121, in doit
    expr = expr.doit(**hints)
  File "sympy\core\relational.py", line 215, in doit
    return self._eval_relation_doit(lhs, rhs)
  File "sympy\core\relational.py", line 245, in _eval_relation_doit
    return Eq(lhs, rhs)
  File "sympy\core\relational.py", line 49, in Eq
    return Relational(a, b, '==')
  File "sympy\core\relational.py", line 163, in __new__
    diff = lhs - rhs
  File "sympy\core\decorators.py", line 77, in __sympifyit_wrapper
    return func(a, b)
  File "sympy\core\decorators.py", line 118, in binary_op_wrapper
    return func(self, other)
  File "sympy\core\expr.py", line 152, in __sub__
    return Add(self, -other)
  File "sympy\core\cache.py", line 90, in wrapper
    return func_cache_it_cache[k]
  File "sympy\core\numbers.py", line 1677, in __hash__
    return super(Integer, self).__hash__()
  File "sympy\core\numbers.py", line 1364, in __hash__
    return super(Rational, self).__hash__()
  File "sympy\core\numbers.py", line 384, in __hash__
    return super(Number, self).__hash__()
RuntimeError: maximum recursion depth exceeded while calling a Python object
```

Original issue for #7169: http://code.google.com/p/sympy/issues/detail?id=4070
Original author: https://code.google.com/u/117933771799683895267/

