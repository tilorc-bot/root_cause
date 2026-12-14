# 18794: `rubi_integrate` takes too long for computation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18794](https://github.com/sympy/sympy/issues/18794) |
| **State** | open |
| **Labels** | `integrals.rubi` |
| **Opened** | 2020-03-07 |
| **Updated** | 2020-03-07 |

## Body

The following code doesn't work,
```python
Python console for SymPy 1.6.dev (Python 3.6.9-64-bit) (ground types: python)

These commands were executed:
>>> from __future__ import division
>>> from sympy import *
>>> x, y, z, t = symbols('x y z t')
>>> k, m, n = symbols('k m n', integer=True)
>>> f, g, h = symbols('f g h', cls=Function)
>>> init_printing()

Documentation can be found at https://docs.sympy.org/dev

Python 3.6.9 (default, Nov  7 2019, 10:44:02) 
[GCC 8.3.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
(SymPyConsole)
>>> from sympy.integrals.rubi.rubimain import rubi_integrate
>>> x = Symbol('x', real=True)
>>> rubi_integrate(S(1), x)
^CTraceback (most recent call last):
  File "/home/czgdp1807ssd/sympy_project/sympy/sympy/core/assumptions.py", line 260, in getit
    return self._assumptions[fact]
KeyError: 'zero'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/home/czgdp1807ssd/sympy_project/sympy/sympy/core/assumptions.py", line 260, in getit
    return self._assumptions[fact]
KeyError: 'zero'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/home/czgdp1807ssd/sympy_project/sympy/sympy/core/assumptions.py", line 260, in getit
    return self._assumptions[fact]
KeyError: 'finite'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/usr/lib/python3.6/code.py", line 91, in runcode
    exec(code, self.locals)
  File "<console>", line 1, in <module>
  File "/home/czgdp1807ssd/sympy_project/sympy/sympy/integrals/rubi/rubimain.py", line 192, in rubi_integrate
    rubi = LoadRubiReplacer().load()
  File "/home/czgdp1807ssd/sympy_project/sympy/sympy/integrals/rubi/rubimain.py", line 97, in load
    rubi, rules = get_rubi_object()
  File "/home/czgdp1807ssd/sympy_project/sympy/sympy/integrals/rubi/rubimain.py", line 70, in get_rubi_object
    rubi = ManyToOneReplacer(*rules)
  File "/usr/local/lib/python3.6/dist-packages/matchpy/matching/many_to_one.py", line 764, in __init__
    self.add(rule)
  File "/usr/local/lib/python3.6/dist-packages/matchpy/matching/many_to_one.py", line 773, in add
    self.matcher.add(rule.pattern, rule.replacement)
  File "/usr/local/lib/python3.6/dist-packages/matchpy/matching/many_to_one.py", line 367, in add
    self._internal_add(pattern, label, renaming)
  File "/usr/local/lib/python3.6/dist-packages/matchpy/matching/many_to_one.py", line 386, in _internal_add
    pattern = rename_variables(pattern.expression, renaming)
  File "/usr/local/lib/python3.6/dist-packages/matchpy/expressions/functions.py", line 134, in rename_variables
    operands = [rename_variables(o, renaming) for o in op_iter(expression)]
  File "/usr/local/lib/python3.6/dist-packages/matchpy/expressions/functions.py", line 134, in <listcomp>
    operands = [rename_variables(o, renaming) for o in op_iter(expression)]
  File "/usr/local/lib/python3.6/dist-packages/matchpy/expressions/functions.py", line 135, in rename_variables
    return create_operation_expression(expression, operands)
  File "/usr/lib/python3.6/functools.py", line 807, in wrapper
    return dispatch(args[0].__class__)(*args, **kw)
  File "/home/czgdp1807ssd/sympy_project/sympy/sympy/utilities/matchpy_connector.py", line 81, in sympy_op_factory
    return type(old_operation)(*new_operands)
  File "/home/czgdp1807ssd/sympy_project/sympy/sympy/core/cache.py", line 96, in wrapper
    retval = cfunc(*args, **kwargs)
  File "/home/czgdp1807ssd/sympy_project/sympy/sympy/core/operations.py", line 54, in __new__
    c_part, nc_part, order_symbols = cls.flatten(args)
  File "/home/czgdp1807ssd/sympy_project/sympy/sympy/core/mul.py", line 199, in flatten
    if not a.is_zero and a.is_Rational:
  File "/home/czgdp1807ssd/sympy_project/sympy/sympy/core/assumptions.py", line 264, in getit
    return _ask(fact, self)
  File "/home/czgdp1807ssd/sympy_project/sympy/sympy/core/assumptions.py", line 307, in _ask
    a = evaluate(obj)
  File "/home/czgdp1807ssd/sympy_project/sympy/sympy/core/power.py", line 558, in _eval_is_zero
    if self.base.is_zero:
  File "/home/czgdp1807ssd/sympy_project/sympy/sympy/core/assumptions.py", line 264, in getit
    return _ask(fact, self)
  File "/home/czgdp1807ssd/sympy_project/sympy/sympy/core/assumptions.py", line 319, in _ask
    _ask(pk, obj)
  File "/home/czgdp1807ssd/sympy_project/sympy/sympy/core/assumptions.py", line 319, in _ask
    _ask(pk, obj)
  File "/home/czgdp1807ssd/sympy_project/sympy/sympy/core/assumptions.py", line 319, in _ask
    _ask(pk, obj)
  File "/home/czgdp1807ssd/sympy_project/sympy/sympy/core/assumptions.py", line 307, in _ask
    a = evaluate(obj)
  File "/home/czgdp1807ssd/sympy_project/sympy/sympy/core/expr.py", line 860, in _eval_is_positive
    finite = self.is_finite
  File "/home/czgdp1807ssd/sympy_project/sympy/sympy/core/assumptions.py", line 264, in getit
    return _ask(fact, self)
  File "/home/czgdp1807ssd/sympy_project/sympy/sympy/core/assumptions.py", line 319, in _ask
    _ask(pk, obj)
  File "/home/czgdp1807ssd/sympy_project/sympy/sympy/core/assumptions.py", line 319, in _ask
    _ask(pk, obj)
  File "/home/czgdp1807ssd/sympy_project/sympy/sympy/core/assumptions.py", line 319, in _ask
    _ask(pk, obj)
  [Previous line repeated 10 more times]
  File "/home/czgdp1807ssd/sympy_project/sympy/sympy/core/assumptions.py", line 314, in _ask
    shuffle(prereq)
  File "/usr/lib/python3.6/random.py", line 276, in shuffle
    j = randbelow(i+1)
KeyboardInterrupt
>>> rubi_integrate(1, x)
^CTraceback (most recent call last):
  File "/usr/lib/python3.6/code.py", line 91, in runcode
    exec(code, self.locals)
  File "<console>", line 1, in <module>
  File "/home/czgdp1807ssd/sympy_project/sympy/sympy/integrals/rubi/rubimain.py", line 192, in rubi_integrate
    rubi = LoadRubiReplacer().load()
  File "/home/czgdp1807ssd/sympy_project/sympy/sympy/integrals/rubi/rubimain.py", line 97, in load
    rubi, rules = get_rubi_object()
  File "/home/czgdp1807ssd/sympy_project/sympy/sympy/integrals/rubi/rubimain.py", line 61, in get_rubi_object
    rules += tangent()
  File "/home/czgdp1807ssd/sympy_project/sympy/sympy/integrals/rubi/rules/tangent.py", line 1414, in tangent
    pattern3825 = Pattern(Integral((a_ + (S(1)/tan(x_*WC('e', S(1)) + WC('d', S(0))))**WC('n', S(1))*WC('b', S(1)) + (S(1)/tan(x_*WC('e', S(1)) + WC('d', S(0))))**WC('n2', S(1))*WC('c', S(1)))**WC('p', S(1)), x_), cons2, cons3, cons8, cons29, cons50, cons4, cons48, cons47, cons40)
  File "/home/czgdp1807ssd/sympy_project/sympy/sympy/core/decorators.py", line 253, in _func
    return func(self, other)
  File "/home/czgdp1807ssd/sympy_project/sympy/sympy/core/decorators.py", line 129, in binary_op_wrapper
    return func(self, other)
  File "/home/czgdp1807ssd/sympy_project/sympy/sympy/core/expr.py", line 200, in __mul__
    return Mul(self, other)
  File "/home/czgdp1807ssd/sympy_project/sympy/sympy/core/cache.py", line 96, in wrapper
    retval = cfunc(*args, **kwargs)
  File "/home/czgdp1807ssd/sympy_project/sympy/sympy/core/operations.py", line 54, in __new__
    c_part, nc_part, order_symbols = cls.flatten(args)
  File "/home/czgdp1807ssd/sympy_project/sympy/sympy/core/mul.py", line 619, in flatten
    _mulsort(c_part)
  File "/home/czgdp1807ssd/sympy_project/sympy/sympy/core/mul.py", line 34, in _mulsort
    args.sort(key=_args_sortkey)
  File "/home/czgdp1807ssd/sympy_project/sympy/sympy/core/basic.py", line 195, in compare
    n1 = self.__class__
KeyboardInterrupt
```
You may refer, https://github.com/sympy/sympy/issues/15543 and https://github.com/sympy/sympy/issues/15554
