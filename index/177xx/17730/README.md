# 17730: "experimental_lambdify.py:233: UserWarning: [ ... ] Please report this as a bug."

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17730](https://github.com/sympy/sympy/issues/17730) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2019-10-14 |
| **Updated** | 2019-10-15 |

## Body

Python asked me to report this as a bug so I obey:

```
from sympy import S, Sum, Symbol, oo, pi, tanh, plot

a = Symbol('a', real=True)
b = Symbol('b', real=True)
nu = Symbol(r'\nu', real=True, positive=True)
n = Symbol('n', integer=True)

C4 = lambda a, b, nu : 4./45. * a**3 * b * ( -12*a**2 - 15*nu*a**2 + 5*nu*b**2 ) \
                       + Sum( 16*nu**2*b**5 * (n*pi*a - b*tanh(n*pi*a/b)) / ((n*pi)**5*(1+nu)), (n,1,oo) ) \

k  = lambda a, b, nu : - 2*(1+nu) / ( 9/(4*a**5*b)*C4(a,b,nu) + nu*(1-b**2/a**2) )

Th =  0.063e-3
Wi = 15.000e-3

plot( k( 0.5*Wi, 0.5*Th, nu ), (nu, 0, 0.5))
```

the last line returns:

```
/home/myrealname/.conda/envs/pers/lib/python3.7/site-packages/sympy/plotting/experimental_lambdify.py:233: UserWarning: The evaluation of the expression is problematic. We are trying a failback method that may still work. Please report this as a bug.
  warnings.warn('The evaluation of the expression is'
```

Python 3.7.3 (default, Mar 27 2019, 22:11:17) 
[GCC 7.3.0] :: Anaconda, Inc. on linux
sympy, Version 1.4, Build py37_0, Channel conda-forge

What I notice in the plot is that the wrapping dollar characters are missing in the axes labels to trigger mathtex rendering.
