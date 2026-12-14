# 26275: Maybe an improvement for simplify() function.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26275](https://github.com/sympy/sympy/issues/26275) |
| **State** | open |
| **Labels** | `solvers.dsolve` |
| **Opened** | 2024-02-25 |
| **Updated** | 2024-03-12 |

## Body

The code 

```
from sympy import Function, dsolve, Eq, Derivative, symbols, simplify
from sympy.abc import t

y = Function('y')

# Define the differential equation
ode = Derivative(y(t), t, t) + 3/(2*t)*Derivative(y(t), t) + y(t)/(4*t**3)

ySol = dsolve(ode, y(t))

print(simplify(ySol))
```

output
```
Eq(y(t), sqrt(2)*(C1*cos(1/sqrt(t)) - C2*sin(1/sqrt(t)))/(sqrt(pi)*t**(1/4)*sqrt(-1/sqrt(t))))
```

The part "t**(1/4)*sqrt(-1/sqrt(t))" not seems good.

I think
```
C2*cos(1/t^(1/2)) + C1*sin(1/t^(1/2))
```
is better.

So maybe simplify() needs some improvement.
