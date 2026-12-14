# 12623: Weird results for 2nd order ode

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12623](https://github.com/sympy/sympy/issues/12623) |
| **State** | open |
| **Labels** | `Easy to Fix`, `solvers.dsolve` |
| **Opened** | 2017-05-05 |
| **Updated** | 2026-11-13 |

## Body

Hello,

I was using sympy ode to solve good ol' RLC with excitation term. Depending on the constant of the excitation, I sometimes get very weird results.

Environnement:
sympy version `1.0`
Python `2.7.13`
Anaconda `2.0.1`

```python
from sympy import *
from sympy.interactive import printing
printing.init_printing(use_latex=True)
t = symbols("t")
u = symbols("u",cls=Function)
R, L, C, E_0, alpha = symbols("R L C E_0 alpha",positive=True)

eqRLC = Eq( L*C*u(t).diff(t,t) + R*C*u(t).diff(t) + u(t),E_0)
dsolve(eqRLC)
```

This is fine. I do not get the critical case where R = 2 sqrt(L/C), but as a physicist I do not really care. Then I divide my equation by LC.  `dsolve` takes a long time and I the results are...

```python
eqRLC_2 = Eq( u(t).diff(t,t) + R /L*u(t).diff(t) + 1/(L*C)*u(t),E_0/(L*C))
dsolve(eqRLC_2)
```

![rlc_error](https://cloud.githubusercontent.com/assets/7935738/25767271/201f3726-31f8-11e7-92f7-7ce1babb6e65.png)

Of course _something_ happens when `C*R*R - 4*L = 0`, and the final result might even be true, but should not look that awful. The problem comes from the LC in the source term: juste using another constant alpha = E_0/(L*C) makes the problem disappear:

```python
eqRLC3 = Eq( u(t).diff(t,t) + R /L*u(t).diff(t) + 1/(L*C)*u(t), alpha)
dsolve(eqRLC3)
```

![rlc_error2](https://cloud.githubusercontent.com/assets/7935738/25767424/5d334afc-31f9-11e7-8951-8cc104c7a61b.png)

The problem gets even worse with an excitation `E_0 * sin(omega*t)`, after division by LC the computation is very long and the result is unreadable.

Thank for all your work!
