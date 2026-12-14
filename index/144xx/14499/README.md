# 14499: Add support for defining sympy Function from sympy expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14499](https://github.com/sympy/sympy/issues/14499) |
| **State** | open |
| **Labels** | `functions` |
| **Opened** | 2018-03-14 |
| **Updated** | 2019-02-26 |

## Body

Sympy support the creation of user defined function by sub-classing the Function, these function can be used in expressions. However it dosen't seam to support the concept of defining a function interns of a sympy expression, this should be supported.

I.e.

```.py
theta = symbol('theta')
hvc = sympy_lambda(theta, Rational(1,2)*(1+cos(theta)))
```

This would work similar to the sympy.utilities.lambdify.lambdify, but rather than return a python function it would create a type based on Function that implements the provided expression and all operations supported on the expression. This would be useful for reducing complex expression to independent function when doing complicated calculations with sympy, while implicity supporting sympy operations i.e. 

```.py
>>> theta = symbol('theta', real=True)
>>> hvc(theta).diff(theta)
-sin(theta)/2
```
an extra argument could be use to define options about the function i.e. return evaluated derivatives i.e.

```.py
>>> theta = symbol('theta', real=True)
>>> hvc(theta).diff(theta)
Derivative(hvc(theta), theta)
```

This would again be useful when working out expressions for use in code, given the function and its derivative are defined functions, it could also be possible to provide python symbols that could replace the function/derivative when using sympy.utilities.lambdify.lambdify and such.

Base on my research this feature is currently unimplemented, if its already possible could someone point me to the way of doing this.
