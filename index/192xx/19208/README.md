# 19208: A simple ODE involving Piecewise leads to a discontinuous solution

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19208](https://github.com/sympy/sympy/issues/19208) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise`, `simplify`, `solvers.dsolve` |
| **Opened** | 2020-04-27 |
| **Updated** | 2020-05-01 |

## Body

I am trying to solve a linear ODE with a rectangular signal as second member, for the first and second order : 

![First order][1]                                  
![Second order][2]

I define the second member with sympy.Piecewise. For The first order, Sympy gives the expecting result. But for the second order, the result is discontinuous. Sympy seems not to take y(5) as initial condition for the t>5 part.

![Result for the first order][4]         ![Result for the second order][3]

Is it a bug or did I make a mistake ? How could I have a continuous solution ?

Here is my code :

```python
import numpy as np
import matplotlib.pyplot as plt
import sympy as sp

t = sp.symbols('t')
y = sp.Function('y')
f = sp.Function('f')


#%% First order
t = sp.symbols('t')
y = sp.Function('y')

f = sp.Piecewise((1, t<5), (0, True))
eq = sp.Eq(y(t).diff(t) + y(t), f)
ics = {y(0): 0}
sol = sp.dsolve(eq, ics=ics)

# plot
yl = sp.lambdify(t, sol.rhs, modules='numpy')
fl = sp.lambdify(t, f, modules='numpy')
t_val = np.linspace(0,10,500)
plt.figure()
plt.plot(t_val, yl(t_val), label='y(t)')
plt.plot(t_val, fl(t_val), label='f(t)')
plt.title('first order', fontsize=30)
plt.legend(fontsize=20)

#%% Second order
t = sp.symbols('t')
y = sp.Function('y')

f = sp.Piecewise((1, t<5), (0, True))
eq = sp.Eq(sp.diff(y(t),t,t) + y(t) + sp.diff(y(t),t), f)
ics = {sp.diff(y(t),t).subs(t, 0): 0, y(0): 0}
sol = sp.dsolve(eq, ics=ics)

# plot
yl = sp.lambdify(t, sol.rhs, modules='numpy')
fl = sp.lambdify(t, f, modules='numpy')
t_val = np.linspace(0,10,500)
plt.figure()
plt.plot(t_val, yl(t_val), label='y(t)')
plt.plot(t_val, fl(t_val), label='f(t)')
plt.title('Second order', fontsize=30)
plt.legend(fontsize=20)

```
  [1]: https://i.stack.imgur.com/lGhIx.png
  [2]: https://i.stack.imgur.com/CtuTq.png
  [3]: https://i.stack.imgur.com/WZmoW.png
  [4]: https://i.stack.imgur.com/IRndg.png
