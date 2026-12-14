# 12371: pde_separate fails for the hydrogen atom equation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12371](https://github.com/sympy/sympy/issues/12371) |
| **State** | open |
| **Labels** | `solvers.dsolve` |
| **Opened** | 2017-03-20 |
| **Updated** | 2019-03-11 |

## Body

Trying to solve the Hydrogen atom equation using separation of variables for the radial and angular part (as it is commonly done) it returns ``None``, see code below.

    from sympy import symbols, S, diff, sin, pde_separate, Function, Eq
    psi = symbols("psi", cls=Function)
    r, theta, phi, E = symbols("r theta phi E")
    R, T, ang = symbols("R T ang", cls=Function)
    u = psi(r, theta,phi)
    eq = Eq(-S(1)/2*(1/r**2*diff(r**2*diff(u, r), r) +
            1/(r**2*sin(theta))*diff(sin(theta)*diff(u, theta), theta) +
            1/(r**2*sin(theta)**2)*diff(u, phi, 2)) - u/r, E*u)
    sep = pde_separate(eq, u, [R(r), ang(theta, phi)], strategy='mul')

If one tries a separation that involves the azimut angle alone, it works, though

    from sympy import symbols, S, diff, sin, pde_separate, Function, Eq
    psi = symbols("psi", cls=Function)
    r, theta, phi, E = symbols("r theta phi E")
    Phi, RT = symbols("Phi RT", cls=Function)
    u = psi(r, theta,phi)
    eq = Eq(-S(1)/2*(1/r**2*diff(r**2*diff(u, r), r) +
            1/(r**2*sin(theta))*diff(sin(theta)*diff(u, theta), theta) +
            1/(r**2*sin(theta)**2)*diff(u, phi, 2)) - u/r, E*u)
    sep = pde_separate(eq, u, [Phi(phi), RT(r, theta)], strategy='mul')

returning
    
    [Derivative(Phi(phi), phi, phi)/Phi(phi),
     -2*E*r**2*sin(theta)**2 - r**2*sin(theta)**2*Derivative(RT(r, theta), r, r)/RT(r, theta) - 2*r*sin(theta)**2 - 2*r*sin(theta)**2*Derivative(RT(r, theta), r)/RT(r, theta) - sin(2*theta)*Derivative(RT(r, theta), theta)/(2*RT(r, theta)) + cos(2*theta)*Derivative(RT(r, theta), theta, theta)/(2*RT(r, theta)) - Derivative(RT(r, theta), theta, theta)/(2*RT(r, theta))]
