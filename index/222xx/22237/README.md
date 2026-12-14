# 22237: Success of linsolve depends on how the unknowns are sorted (sympy>=1.7)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22237](https://github.com/sympy/sympy/issues/22237) |
| **State** | open |
| **Labels** | `Performance`, `solvers.linsolve`, `solvers.solveset` |
| **Opened** | 2021-10-08 |
| **Updated** | 2025-04-14 |

## Body

I am having a very strange issue with `linsolve`. After upgrading to a sympy version equal or higher than 1.7, the following code, which worked perfectly on sympy 1.6, gets stuck at solving the linear system:

```python
from sympy import symbols, Matrix, sin, cos, solve, linsolve
from sympy.physics.mechanics import dynamicsymbols

r, l, M, m, I, Im, J = symbols('r l M m I I_m J')
L, R, g, Kt, Kv, b, t = symbols('L R g K_t K_v b t')

x, th, V, i, tm, wm = dynamicsymbols('x theta V i tau_m omega_m')

thd = th.diff(t)
ths = th.diff(t, 2)
xd = x.diff(t)
xs = x.diff(t, 2)

vb = Matrix([x + l*sin(th), l*cos(th)]).diff(t)

Tb = (M*vb.dot(vb) + J*thd**2)/2
Tw = (m*xd**2 + I*(xd/r)**2)/2
Vb = M*g*l*cos(th)
L = Tb + Tw - Vb

eqs = Matrix([L.diff(thd).diff(t) - L.diff(th) + tm,
              L.diff(xd).diff(t) - L.diff(x) - tm/r])

eqm = Kt*i - Im*wm.diff(t) - b*wm - tm
eqm = eqm.subs(i, (V - Kv*wm)/R)
eqm = eqm.subs(wm, xd/r - thd)
eqs = eqs.subs(tm, solve(eqm, tm)[0])

var = Matrix([th, x, thd, xd, ths, xs])
jac = eqs.jacobian(var)
e0 = eqs.subs({v: 0 for v in var})
j0 = jac.subs({v: 0 for v in var})
lsys = e0 + j0*var

# This gets stuck
thsxs = Matrix(linsolve(lsys, [ths, xs]).args[0])
```
However, if I reverse the order of the unknowns, like this:

```python
# This works
xsths = Matrix(linsolve(lsys, [xs, ths]).args[0])
```
then everything works fine, regardless of the sympy version.
