# 22226: construct_domain fails for non-obvious zero expressions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22226](https://github.com/sympy/sympy/issues/22226) |
| **State** | open |
| **Labels** | `polys`, `solvers.dsolve` |
| **Opened** | 2021-10-05 |
| **Updated** | 2021-10-10 |

## Body

This comes from a SO question:
https://stackoverflow.com/questions/69451669/sympy-not-solving-linear-odes/69453231#69453231

The following should work but an exception is raised inside of `solve`:
```python
from sympy import *
from sympy.solvers.ode.systems import dsolve_system

t = symbols("t")
x, y = symbols("x y", cls=Function)
eqs = [Eq(y(t).diff(t), 1), Eq(x(t).diff(t), 1)]
a = dsolve_system(eqs, ics={x(0): 1, y(0): 2}, doit=True)
```
Running that gives:
```console
$ python t.py 
Traceback (most recent call last):
  File "t.py", line 8, in <module>
    a = dsolve_system(eqs, ics={x(0): 1, y(0): 2}, doit=True)
  File "/home/oscar/current/sympy/sympy.git/sympy/solvers/ode/systems.py", line 2136, in dsolve_system
    solved_constants = solve_ics(sol, funcs, constants, ics)
  File "/home/oscar/current/sympy/sympy.git/sympy/solvers/ode/ode.py", line 818, in solve_ics
    solved_constants = solve(subs_sols, constants, dict=True)
  File "/home/oscar/current/sympy/sympy.git/sympy/solvers/solvers.py", line 1097, in solve
    solution = _solve_system(f, symbols, **flags)
  File "/home/oscar/current/sympy/sympy.git/sympy/solvers/solvers.py", line 1773, in _solve_system
    subsol = _solve_system(subexpr, subsyms, **flags)
  File "/home/oscar/current/sympy/sympy.git/sympy/solvers/solvers.py", line 1804, in _solve_system
    poly = g.as_poly(*symbols, extension=True)
  File "/home/oscar/current/sympy/sympy.git/sympy/core/expr.py", line 1125, in as_poly
    poly = Poly(self, *gens, **args)
  File "/home/oscar/current/sympy/sympy.git/sympy/polys/polytools.py", line 164, in __new__
    return cls._from_expr(rep, opt)
  File "/home/oscar/current/sympy/sympy.git/sympy/polys/polytools.py", line 294, in _from_expr
    return cls._from_dict(rep, opt)
  File "/home/oscar/current/sympy/sympy.git/sympy/polys/polytools.py", line 238, in _from_dict
    domain, rep = construct_domain(rep, opt=opt)
  File "/home/oscar/current/sympy/sympy.git/sympy/polys/constructor.py", line 367, in construct_domain
    result = _construct_simple(coeffs, opt)
  File "/home/oscar/current/sympy/sympy.git/sympy/polys/constructor.py", line 65, in _construct_simple
    domain, result = _construct_algebraic(coeffs, opt)
  File "/home/oscar/current/sympy/sympy.git/sympy/polys/constructor.py", line 105, in _construct_algebraic
    g, span, H = primitive_element(exts, ex=True, polys=True)
  File "/home/oscar/current/sympy/sympy.git/sympy/polys/numberfields.py", line 866, in primitive_element
    f = minimal_polynomial(gen, x, polys=True)
  File "/home/oscar/current/sympy/sympy.git/sympy/polys/numberfields.py", line 672, in minimal_polynomial
    result = _minpoly_compose(ex, x, domain)
  File "/home/oscar/current/sympy/sympy.git/sympy/polys/numberfields.py", line 586, in _minpoly_compose
    raise NotAlgebraic("%s doesn't seem to be an algebraic element" % ex)
sympy.polys.polyerrors.NotAlgebraic: Integral(1, (t, 0)) doesn't seem to be an algebraic element
```
The problem is that `dsolve_system` has not evaluated the integrals and has passed them to solve when trying to find the value of the integration constants so we end up with this:
```python
In [1]: C1, C2, t = symbols('C1, C2, t')

In [2]: eqs = [Eq(1, C2 + Integral(1, (t, 0))), Eq(2, C1 + Integral(1, (t, 0)))]

In [3]: solve(eqs, [C1, C2])
...
NotAlgebraic: Integral(1, (t, 0)) doesn't seem to be an algebraic element
```
That in turn comes from the call to `as_poly(..., extension=True)`:
```python
In [4]: Integral(1, t).subs(t, 0)
Out[4]: 
0     
⌠     
⎮ 1 dt
⌡     
      

In [5]: Integral(1, t).subs(t, 0).as_poly(z, extension=True)
---------------------------------------------------------------------------
NotAlgebraic
```
The problem here is that `construct_domain` finds that the integral is algebraic (because it is in fact zero) but is unable to construct an algebraic extension field for it:
```python
In [6]: Integral(1, t).subs(t, 0).is_algebraic
Out[6]: True

In [7]: Integral(1, t).subs(t, 0).is_zero
Out[7]: True
```
I think that there is a problem with having `is_algebraic` be part of the assumption system. The polys module needs a structurally algebraic expression.

Also this happens with `doit=True` being passed to `dsolve_system` in which case the integrals will get evaluated so it might be better to evaluate them before calling `solve`.
