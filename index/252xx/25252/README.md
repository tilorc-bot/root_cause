# 25252: ValueError:  Can't calculate derivative wrt Derivative(x(t), t)*Derivative(y(x(t)), x(t)).

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25252](https://github.com/sympy/sympy/issues/25252) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-06-17 |
| **Updated** | 2023-06-17 |

## Body

sympy 1.11.1-r2  
OS: Gentoo
USE="aesara imaging ipython opengl pdf png pyglet symengine -examples -latex -mathml -test (-texmacs)" PYTHON_TARGETS="python3_10 -python3_11"

code :

```
import sympy as sp
from sympy.solvers.ode import dsolve
from sympy import pprint as pp
from sympy.physics.units.quantities import Quantity

# from myexception import CannotBeUsedForThisException
# from utilities import is_contain_higher_order_deriv

class CannotBeUsedForThisException(Exception):
    pass


def find_extremum_euler(I, x: list, s, dict_of_initial_values, to_print=True):

    if len(x) > 1:
        raise CannotBeUsedForThisException(
            "the method uses euler equation. It's only for one function in functional: for integral(L(s,x(s),x'(s)),(s,a,b)). Use method which uses euler-puasson or euler-lagrange equation."
        )

    if to_print:
        print("the functional received:")
        pp(I)
        print("initial values:")
        print(dict_of_initial_values)

    L = I.args[0]

    # is_contain, expr = is_contain_higher_order_deriv(L, x, s)
    # if is_contain:
    #     raise CannotBeUsedForThisException(
    #         f"the method cannot be used. there's a higher order derivative: {expr}"
    #     )

    euler_equation = sp.Eq(
        sp.S.NegativeOne * sp.diff(sp.diff(L, sp.diff(x[0](s))), s) +
        sp.diff(L, x[0](s)), 0)

    if to_print:
        print("euler_equation")
        pp(euler_equation)

    try:
        result = dsolve(euler_equation,
                        func=x[0](s),
                        ics=dict_of_initial_values)
    except (NotImplementedError, ValueError) as e:
        if to_print:
            print(
                "the diff cannot be solved easily or impossible to solve. returning diff equation."
            )
        return euler_equation
    if to_print:
        print("returning solved diff equation:")
    return result

if __name__ == "__main__":
    # Brachistochrone curve equation
    x = sp.symbols('x', cls=sp.Function, real=True)
    t, b, b1 = sp.symbols('t b b1', real=True)
    g = Quantity('g')
    y = sp.symbols('y', cls=sp.Function, real=True)
    I3 = sp.Integral((1 / sp.sqrt(2 * g)) *
                     (sp.sqrt(1 + y(x(t)).diff(x(t))**2) / sp.sqrt(y(x(t)))),
                     (x(t), 0, b))
    res3 = find_extremum_euler(I3, [y], x(t), {y(0):0,y(b):b1})

```

stops at creating euler_equation.

result:
```
the functional received:
b                                        
⌠                                        
⎮         _______________________        
⎮        ╱                 2             
⎮       ╱  ⎛  d           ⎞              
⎮ √2⋅  ╱   ⎜─────(y(x(t)))⎟  + 1         
⎮    ╲╱    ⎝dx(t)         ⎠              
⎮ ─────────────────────────────── d(x(t))
⎮             _________                  
⎮         2⋅╲╱ y(x(t)) ⋅√g               
⌡                                        
0                                        
initial values:
{}
Traceback (most recent call last):
  File "/home/john/Documents/code/uni1/pichkur/./extr_euler_eq.py", line 76, in <module>
    res3 = find_extremum_euler(I3, [y], x(t), {})
  File "/home/john/Documents/code/uni1/pichkur/./extr_euler_eq.py", line 33, in find_extremum_euler
    sp.S.NegativeOne * sp.diff(sp.diff(L, sp.diff(x[0](s))), s) +
  File "/usr/lib/python3.10/site-packages/sympy/core/function.py", line 2490, in diff
    return f.diff(*symbols, **kwargs)
  File "/usr/lib/python3.10/site-packages/sympy/core/expr.py", line 3555, in diff
    return _derivative_dispatch(self, *symbols, **assumptions)
  File "/usr/lib/python3.10/site-packages/sympy/core/function.py", line 1914, in _derivative_dispatch
    return Derivative(expr, *variables, **kwargs)
  File "/usr/lib/python3.10/site-packages/sympy/core/function.py", line 1339, in __new__
    raise ValueError(filldedent('''
ValueError: 
Can't calculate derivative wrt Derivative(x(t), t)*Derivative(y(x(t)),
x(t)).
```

if in main a simple thing like:
```
if __name__ == "__main__":
    x = sp.symbols('x', cls=sp.Function, real=True)
    t, b, b1 = sp.symbols('t b b1', real=True)

    I1 = sp.Integral(x(t).diff()**2 - 2 * t * x(t), (t, 1, 2))
    dict1 = {x(1): 0, x(2): -1}
```
the result is correct:
```
the functional received:
2                             
⌠                             
⎮ ⎛                      2⎞   
⎮ ⎜            ⎛d       ⎞ ⎟   
⎮ ⎜-2⋅t⋅x(t) + ⎜──(x(t))⎟ ⎟ dt
⎮ ⎝            ⎝dt      ⎠ ⎠   
⌡                             
1                             
initial values:
{x(1): 0, x(2): -1}
euler_equation
           2          
          d           
-2⋅t - 2⋅───(x(t)) = 0
           2          
         dt           
returning solved diff equation:
          3    
         t    t
x(t) = - ── + ─
         6    6
```

So, I guess it's a specific problem of taking derivative by function.
I can show what it should be if you want.
