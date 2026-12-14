# 15113: Sympy.ODE cannot identify or solve the Legendre Equation Correctly.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15113](https://github.com/sympy/sympy/issues/15113) |
| **State** | open |
| **Labels** | `solvers.dsolve` |
| **Opened** | 2018-08-20 |
| **Updated** | 2021-02-04 |

## Body

Using: `sympy                     1.2                      py36_0    conda-forge`

~~Sympy cannot identify the Legendre equation with classify ODE:~~

```
Derivative(((1-x**2)*Derivative(f(x),x)),x)+n*(n+1)*f(x)
```

~~which instead returns:~~
```
>>>classify_ode(Derivative(((1-x**2)*Derivative(f(x),x)),x)+n*(n+1)*f(x))
()
```
This works when one uses `from sympy import *` but apparently `classify_ODE` does not work unless certain tests are loaded


Additionally,when plugging into the ODE solver, Sympy does not return the appropriate polynomials.
First, it is unable to perform the calculation for arbitrary `n*(n+1)`.

`dsolve(Derivative(((1-x**2)*Derivative(f(x),x)),x)+n*(n+1)*f(x),f(x))`

<details>

```
---------------------------------------------------------------------------
NotImplementedError                       Traceback (most recent call last)
<ipython-input-70-c34689127e77> in <module>()
----> 1 dsolve(Derivative(((1-x**2)*Derivative(f(x),x)),x)+n*(n+1)*f(x),f(x))

~/miniconda3/lib/python3.6/site-packages/sympy/solvers/ode.py in dsolve(eq, func, hint, simplify, ics, xi, eta, x0, n, **kwargs)
    628         hints = _desolve(eq, func=func,
    629             hint=hint, simplify=True, xi=xi, eta=eta, type='ode', ics=ics,
--> 630             x0=x0, n=n, **kwargs)
    631 
    632         eq = hints.pop('eq', eq)

~/miniconda3/lib/python3.6/site-packages/sympy/solvers/deutils.py in _desolve(eq, func, hint, ics, simplify, **kwargs)
    233             raise ValueError(string + str(eq) + " does not match hint " + hint)
    234         else:
--> 235             raise NotImplementedError(dummy + "solve" + ": Cannot solve " + str(eq))
    236     if hint == 'default':
    237         return _desolve(eq, func, ics=ics, hint=hints['default'], simplify=simplify,

NotImplementedError: solve: Cannot solve n*(n + 1)*f(x) - 2*x*Derivative(f(x), x) + (-x**2 + 1)*Derivative(f(x), (x, 2))

```

</details>

 Second, it does not bother to return even or odd solution based off of the boundary conditions.

`dsolve(Derivative(((1-x**2)*Derivative(f(x),x)),x)+2*f(x),f(x),ics={f(-1):-1,f(1):1})`

![bad equation](http://www.latex2png.com/output//latex_768f332190e1f96b4ae6bfdeaeba4683.png)

where the constants C_1 and C_2 are not appropriate. Since *any* of the Legendre polynomials are solutions to Legendre's equation, and I have specified boundary conditions which demand odd solutions, it follows that first, C_2 should be zero for all even solutions, and second, there should be a call to a function LegendreP(x,0,2*n-1) (which is dont believe exists).

This might be a part of an overall issue regarding solutions to Differential equations. 
Alternatively this could be solved by calling the hypergeometric function (which i believe is implemented), but this would leave a bad taste as it is unclear to users and also does not keep up with `dsolve` as offered by mathematica and other CAS 
