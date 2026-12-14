# 13683: Document methods and classes when *args, **kwargs are present

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13683](https://github.com/sympy/sympy/issues/13683) |
| **State** | open |
| **Labels** | `Documentation` |
| **Opened** | 2017-12-06 |
| **Updated** | 2024-01-27 |

## Body

A lot of functions in sympy use `*args` and `**kwargs`, which ofcourse is itself is like making a good use of python language.

But usage of `*args`, `**kwargs` brings in obscurity as to what possible argument the method or functions could possibly take. For example, this is the signature of `collect_const`
```python
Signature: collect_const(expr, *vars, **kwargs)
Docstring:
A non-greedy collection of terms with similar number coefficients in
an Add expr. If ``vars`` is given then only those constants will be
targeted. Although any Number can also be targeted, if this is not
desired set ``Numbers=False`` and no Float or Rational will be collected.

Examples
========

>>> from sympy import sqrt
>>> from sympy.abc import a, s, x, y, z
>>> from sympy.simplify.radsimp import collect_const
>>> collect_const(sqrt(3) + sqrt(3)*(1 + sqrt(2)))
sqrt(3)*(sqrt(2) + 2)
>>> collect_const(sqrt(3)*s + sqrt(7)*s + sqrt(3) + sqrt(7))
(sqrt(3) + sqrt(7))*(s + 1)
>>> s = sqrt(2) + 2
>>> collect_const(sqrt(3)*s + sqrt(3) + sqrt(7)*s + sqrt(7))
(sqrt(2) + 3)*(sqrt(3) + sqrt(7))
>>> collect_const(sqrt(3)*s + sqrt(3) + sqrt(7)*s + sqrt(7), sqrt(3))
sqrt(7) + sqrt(3)*(sqrt(2) + 3) + sqrt(7)*(sqrt(2) + 2)

The collection is sign-sensitive, giving higher precedence to the
unsigned values:

>>> collect_const(x - y - z)
x - (y + z)
>>> collect_const(-y - z)
-(y + z)
>>> collect_const(2*x - 2*y - 2*z, 2)
2*(x - y - z)
>>> collect_const(2*x - 2*y - 2*z, -2)
2*x - 2*(y + z)

See Also
========
collect, collect_sqrt, rcollect
File:      ~/dev/sympy/sympy/simplify/radsimp.py
Type:      function
```

this doesn't have a good mention of what possible arguments could be taken. So the issue is to properly document the possible arguments in case `*args` and `**kwargs` is used. So if a user can't directly make use of signature to get idea of possible arguments, atleast the docstring should make it very clear about possible `*args`, `**kwargs`.

This is probably a not to be fixed by a single PR but by some smaller PR's.
