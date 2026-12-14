# 25479: dsolve cannot solve simple cantilever beam equation for a beam of variable height

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25479](https://github.com/sympy/sympy/issues/25479) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-08-08 |
| **Updated** | 2023-08-08 |

## Body

This is a standard problem taught in the basic structural mechanics course in many universities.

The way this would be done in alternative CASs would resemble something like:
```
from sympy import symbols, Function, Derivative, Eq, dsolve
E, B, H, P, L, x = symbols('E B H P L x')
u4 = Function('u4')(x)
I = 1/12* B * (H*(1 - 0.3 * x / L))**3

equation = Eq(Derivative(E * I * Derivative(u4, x, 2), x, 2), 0)
boundary_conditions = {
    u4.subs(x, 0): 0,
    Derivative(u4, x).subs(x, 0): 0,
    E * I * Derivative(u4, x, x).subs(x, L): 0,
    Derivative(E * I * Derivative(u4, x, x), x).subs(x, L): P
}
solution = dsolve(equation, u4, ics=boundary_conditions)
```

However, this code fails in sympy with

> ValueError: Enter boundary conditions of the form ics={f(point): value, f(x).diff(x, order).subs(x, point): value}

due to limitations of the ics argument.

Even trying without the boundary conditions, dsolve takes for ever and hits a recursion limit
```
from sympy import symbols, Function, Derivative, Eq, dsolve
E,B,H,P,L,x = symbols('E B H P L x')
I = 1/12*B*(H*(1-0.3*x/L))**3  # Moment of inertia 
u4 = Function('u4')(x)

equation = Eq(Derivative(E * I * Derivative(u4, x, 2), x, 2), 0)
solution = dsolve(equation, u4)
```

> RecursionError: maximum recursion depth exceeded in comparison
