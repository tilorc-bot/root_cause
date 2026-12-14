# 23399: Simplifying equation with function seemingly gets stuck 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23399](https://github.com/sympy/sympy/issues/23399) |
| **State** | open |
| **Labels** | `Performance`, `core` |
| **Opened** | 2022-04-20 |
| **Updated** | 2022-05-07 |

## Body

The following example gets stuck seemingly endless.

```python
import sympy

K = sympy.Symbol("K")
POWER = sympy.Symbol("POWER")
A_OUTPUT = sympy.Function("A_OUTPUT")
t = sympy.Symbol("t")

lhs = A_OUTPUT(t)
rhs = -K**POWER

eq = sympy.Eq(lhs, rhs)
sympy.simplify(eq)
```

This is the traceback after CTRL-C:

```
Traceback (most recent call last):

  File ~/.local/lib/python3.8/site-packages/sympy/core/evalf.py:1494 in evalf
    rf = evalf_table[type(x)]

KeyError: A_OUTPUT


During handling of the above exception, another exception occurred:

Traceback (most recent call last):

  File ~/.local/lib/python3.8/site-packages/sympy/core/evalf.py:1658 in evalf
    result = evalf(self, prec + 4, options)

  File ~/.local/lib/python3.8/site-packages/sympy/core/evalf.py:1495 in evalf
    r = rf(x, prec, options)

  File ~/.local/lib/python3.8/site-packages/sympy/core/evalf.py:602 in evalf_add
    terms = [evalf(arg, prec + 10, options) for arg in v.args]

  File ~/.local/lib/python3.8/site-packages/sympy/core/evalf.py:602 in <listcomp>
    terms = [evalf(arg, prec + 10, options) for arg in v.args]

  File ~/.local/lib/python3.8/site-packages/sympy/core/evalf.py:1502 in evalf
    raise NotImplementedError

NotImplementedError


During handling of the above exception, another exception occurred:

Traceback (most recent call last):

  Input In [21] in <cell line: 1>
    sympy.simplify(eq2)

  File ~/.local/lib/python3.8/site-packages/sympy/simplify/simplify.py:602 in simplify
    return _eval_simplify(**kwargs)

  File ~/.local/lib/python3.8/site-packages/sympy/core/relational.py:691 in _eval_simplify
    e = super()._eval_simplify(**kwargs)

  File ~/.local/lib/python3.8/site-packages/sympy/core/relational.py:429 in _eval_simplify
    elif dif.equals(0):  # XXX this is expensive

  File ~/.local/lib/python3.8/site-packages/sympy/core/expr.py:740 in equals
    constant = diff.is_constant(simplify=False, failing_number=True)

  File ~/.local/lib/python3.8/site-packages/sympy/core/expr.py:663 in is_constant
    b = expr._random(None, -1, 0, 1, 0)

  File ~/.local/lib/python3.8/site-packages/sympy/core/expr.py:487 in _random
    nmag = abs(self.evalf(2, subs=reps))

  File ~/.local/lib/python3.8/site-packages/sympy/core/evalf.py:1662 in evalf
    v = self.subs(subs)._eval_evalf(prec)

  File ~/.local/lib/python3.8/site-packages/sympy/core/basic.py:989 in subs
    rv = rv._subs(old, new, **kwargs)

  File ~/.local/lib/python3.8/site-packages/sympy/core/cache.py:70 in wrapper
    retval = cfunc(*args, **kwargs)

  File ~/.local/lib/python3.8/site-packages/sympy/core/basic.py:1103 in _subs
    rv = fallback(self, old, new)

  File ~/.local/lib/python3.8/site-packages/sympy/core/basic.py:1075 in fallback
    arg = arg._subs(old, new, **hints)

  File ~/.local/lib/python3.8/site-packages/sympy/core/cache.py:70 in wrapper
    retval = cfunc(*args, **kwargs)

  File ~/.local/lib/python3.8/site-packages/sympy/core/basic.py:1103 in _subs
    rv = fallback(self, old, new)

  File ~/.local/lib/python3.8/site-packages/sympy/core/basic.py:1080 in fallback
    rv = self.func(*args)

  File ~/.local/lib/python3.8/site-packages/sympy/core/cache.py:70 in wrapper
    retval = cfunc(*args, **kwargs)

  File ~/.local/lib/python3.8/site-packages/sympy/core/power.py:369 in __new__
    obj = b._eval_power(e)

  File ~/.local/lib/python3.8/site-packages/sympy/core/numbers.py:1807 in _eval_power
    return S.NegativeOne**expt*Rational(self.q, -self.p)**ne

  File ~/.local/lib/python3.8/site-packages/sympy/core/expr.py:226 in __pow__
    return self._pow(other)

  File ~/.local/lib/python3.8/site-packages/sympy/core/decorators.py:236 in _func
    return func(self, other)

  File ~/.local/lib/python3.8/site-packages/sympy/core/decorators.py:106 in binary_op_wrapper
    return func(self, other)

  File ~/.local/lib/python3.8/site-packages/sympy/core/expr.py:222 in _pow
    return Pow(self, other)

  File ~/.local/lib/python3.8/site-packages/sympy/core/cache.py:70 in wrapper
    retval = cfunc(*args, **kwargs)

  File ~/.local/lib/python3.8/site-packages/sympy/core/power.py:369 in __new__
    obj = b._eval_power(e)

  File ~/.local/lib/python3.8/site-packages/sympy/core/numbers.py:1834 in _eval_power
    return Integer(self.p)**expt*Integer(self.q)**ratfracpart*Rational(1, self.q, 1)

  File ~/.local/lib/python3.8/site-packages/sympy/core/expr.py:226 in __pow__
    return self._pow(other)

  File ~/.local/lib/python3.8/site-packages/sympy/core/decorators.py:236 in _func
    return func(self, other)

  File ~/.local/lib/python3.8/site-packages/sympy/core/decorators.py:106 in binary_op_wrapper
    return func(self, other)

  File ~/.local/lib/python3.8/site-packages/sympy/core/expr.py:222 in _pow
    return Pow(self, other)

  File ~/.local/lib/python3.8/site-packages/sympy/core/cache.py:70 in wrapper
    retval = cfunc(*args, **kwargs)

  File ~/.local/lib/python3.8/site-packages/sympy/core/power.py:369 in __new__
    obj = b._eval_power(e)

  File ~/.local/lib/python3.8/site-packages/sympy/core/numbers.py:2348 in _eval_power
    x, xexact = integer_nthroot(abs(self.p), expt.q)

  File ~/.local/lib/python3.8/site-packages/sympy/core/power.py:86 in integer_nthroot
    return _integer_nthroot_python(y, n)

  File ~/.local/lib/python3.8/site-packages/sympy/core/power.py:123 in _integer_nthroot_python
    t = x**n

KeyboardInterrupt
```

If instead using a plain symbol instead of a function for the left hand side the simplification terminates quickly:

```python
import sympy

K = sympy.Symbol("K")
POWER = sympy.Symbol("POWER")
x = sympy.Symbol("x")

lhs = x
rhs = -K**POWER

eq = sympy.Eq(lhs, rhs)
sympy.simplify(eq)
```

I could sometimes get the first example to terminate quickly. I couldn't reproduce this behaviour though. Everytime I run the example directly after restarting my Python console it got stuck.
