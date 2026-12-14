# 24868: Solving nonlinear system of equations with `nonlinsolve` results in AttributeError: 'Interval' object has no attribute 'as_coeff_Mul'

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24868](https://github.com/sympy/sympy/issues/24868) |
| **State** | open |
| **Labels** | `Performance`, `solvers.nonlinsolve` |
| **Opened** | 2023-03-06 |
| **Updated** | 2026-03-09 |

## Body

I am trying to do a simple Lagrange multiplier question in Sympy. The constraint equation is $x^2 + y^2 + z^2 = 9$ and the optimizing function is $f(x, y, z) = \sqrt{(x + 1)^2 + (y-1)^2 + (z+1)^2}$

Essentially, the equations to solve are (for some reason I renamed lambda to l)

$\frac{z + 1}{\sqrt{\left(x + 1\right)^{2} + \left(y - 1\right)^{2} + \left(z + 1\right)^{2}}} = 2 l z$
$\frac{y - 1}{\sqrt{\left(x + 1\right)^{2} + \left(y - 1\right)^{2} + \left(z + 1\right)^{2}}} = 2 l y$
$\frac{z + 1}{\sqrt{\left(x + 1\right)^{2} + \left(y - 1\right)^{2} + \left(z + 1\right)^{2}}} = 2 l z$
$x^{2} + y^{2} + z^{2} - 9 = 0$

The following is my code to do this:

```python
from sympy import *
x, y, z = symbols('x y z')
l = symbols('l') # "lambda"
g = (x**2) + (y**2) + (z**2) - 9
f = sqrt(((x+1) ** 2) + ((y-1) ** 2) + ((z+1)**2))

eqs = [Eq(f.diff(x), l * g.diff(x)), Eq(f.diff(y), l * g.diff(y)) , Eq(f.diff(z), l * g.diff(z)), Eq(g, 0)]
solns = nonlinsolve(eqs, list(Tuple(*eqs).free_symbols))

for soln in solns:
    sub = [(x, soln[0]) ,(y, soln[1]), (z, soln[2])]
    display(soln)
    display(f.subs(sub).evalf()) # print the value of f at the critical point
```

However, I get a deprecation warning: "Add/Mul with non-Expr args has been deprecated since SymPy 1.7. Use
Expr args instead" and 

```
[/usr/local/lib/python3.8/dist-packages/sympy/core/mul.py](https://localhost:8080/#) in flatten(cls, seq)
    198             assert not a is S.One
    199             if not a.is_zero and a.is_Rational:
--> 200                 r, b = b.as_coeff_Mul()
    201                 if b.is_Add:
    202                     if r is not S.One:  # 2-arg hack

AttributeError: 'Interval' object has no attribute 'as_coeff_Mul'
```
(originating from the `nonlinsolve` function)

Solving this system of equations works fine in other things, like Mathematica. 
