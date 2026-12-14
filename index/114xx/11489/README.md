# 11489: Better document holonomic functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11489](https://github.com/sympy/sympy/issues/11489) |
| **State** | open |
| **Labels** | `holonomic` |
| **Opened** | 2016-08-08 |
| **Updated** | 2017-02-27 |

## Body

For example,

```
In [15]: expr_to_holonomic?
Signature: expr_to_holonomic(func, x=None, initcond=True, x0=0, lenics=None, domain=None, singular_ics=None)
Docstring:
Uses `meijerint._rewrite1` to convert to `meijerg` function and then
eventually to Holonomic Functions. Only works when `meijerint._rewrite1`
returns a `meijerg` representation of the function provided.

Examples
========

>>> from sympy.holonomic.holonomic import expr_to_holonomic
>>> from sympy import sin, exp, symbols
>>> x = symbols('x')
>>> expr_to_holonomic(sin(x))
HolonomicFunction((1) + (1)Dx**2, x), f(0) = 0, f'(0) = 1

>>> expr_to_holonomic(exp(x))
HolonomicFunction((-1) + (1)Dx, x), f(0) = 1

See Also
========

meijerint._rewrite1, _convert_poly_rat_alg, _create_table
```

This needs to have documentation for all the arguments (`initcond`, `x0`, `domain`, ...).

Similarly for all other functions in the holonomic module. The best documentation is a quick explanation what, say, `lenics` is, and then a few doctest examples.

