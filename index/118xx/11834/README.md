# 11834: Constants (Concept and conditions, affects Differential concepts and similars)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11834](https://github.com/sympy/sympy/issues/11834) |
| **State** | open |
| **Labels** | `calculus`, `solvers.dsolve`, `solvers.dsolve.constantsimp` |
| **Opened** | 2016-11-10 |
| **Updated** | 2020-03-06 |

## Body

Hi all, well checking dsolve, integrals and similars i found a little problem, actually for example dsolve return a constant, but the conflict is in the definition of the constant in a context, lets explain a little:
```
Integrate(x*y, x) == x**2*y/2 + C
```
I suppose all are agree with that, now, what represent C in this context?, well here the point, in this context the constant means it don't depends of x, here all are agree, but this means it can depend of any other var, even if exist or not in the system, so when the constants are created we need specify in some way of reference of from what is a constant.

In other issue is proposed a new assumption, the Constant, i think is a nice idea and i think we can use it to handle part of this, maybe something like this:
```
C = Symbol("C", constant=true, ndepend=[x y z])
C = Symbol("C", constant=true, ndepend=x)
C = Symbol("C", constant=true)
```
The idea is, in the first case C don't depends of x y or z, in the second can't depends of x, and in the last only can be a number.

To be a little more clear:
```
>>> C = Symbol("C", constant=true, ndepend=[x y z])
>>> C.diff(k)
Derivative(C, k)
>>> C.diff(x) == 0
True
```
The first derivative is symbolic, because C only is restricted to can't depend of x y and z, but the other derivative is 0, because it doesn't depend of x.

This i think can help to handle in a better way pdsolve, dsolve, integral, derivative and all this type of functions.

Thx. Cya.
