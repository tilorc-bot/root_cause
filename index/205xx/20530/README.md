# 20530: Timeout for sympy where it is not able to solve

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20530](https://github.com/sympy/sympy/issues/20530) |
| **State** | open |
| **Labels** | `solvers`, `solvers.dsolve`, `solvers.solve`, `solvers.solveset` |
| **Opened** | 2020-12-02 |
| **Updated** | 2020-12-13 |

## Body

I ran the following code and the jupyter cell continues to run till infinity. Often even after clicking **interrupt execution** it doesn't work and the jupyter notebook freezes sometimes. 
Is there someway to set a timeout after which sympy raises some error if it is unable to solve something? 
I use symoy to solve equations in exams so it can be devastating for me.

```

import sympy as sm
from sympy.physics.units import  liter, kg, seconds, hour, pounds, moles, meter, foot, atm
def PBR():
    k = 0.0141 /3600 * (moles/(hour*atm))
    rate, Pa, Pb, Ca, Cb,Ca0 ,W,  epsilon, R, T, y = sm.symbols("rate Pa Pb Ca Cb Ca0 W epsilon R T y")
    X = sm.Function("X")(W)
    Pa0 = 10 * atm
    Ca0 = (Pa0 )/(R*T * atm)
    delta = (1 - 1/2 - 1)/ 1
    ya0 = 0.3/(.3 + .15)
    epsilon = delta * ya0
    Ca = (Ca0*(1 - X)/(1 + epsilon*X)) * y
    Cb = (Ca0*(1/2 - 1/2 * X)/(1 + epsilon*X))* y
    Pa = Ca*R*T * atm
    Pb = Cb * R*T * atm
    
    rate = -k * Pa**(1/3)  * Pb**(2/3)
    rate = sm.dsolve(sm.Eq(.3*(moles/seconds) * X.diff(W) , -rate))
    return sm.simplify(-rate).xreplace({_ : round(_,4) for _ in rate.atoms(sm.Float)})
PBR()    

``` 
