# 19803: Using trig identities while solving

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19803](https://github.com/sympy/sympy/issues/19803) |
| **State** | open |
| **Labels** | `solvers` |
| **Opened** | 2020-07-19 |
| **Updated** | 2023-12-14 |

## Body

I was trying to solve the following system of equations:

```
sin(40*degrees) / sin(30*degrees) - z / sin(80*degrees),
sin(x*degrees) / sin(60*degrees) - sin((x+10)*degrees) / z
```
The system of equations can be solved symbolically. The trick is to use the triple angle trig identity, but solve does not seem to be able to do it.

```
sin(3*alpha) = 4*sin(alpha)*sin(pi/3-alpha)*sin(pi/3+alpha)

z = sin(40)*sin(80)/sin(30) = 2*sin(40)*sin(80)
sin(x)/sin(60) = sin(x+10) / z
sin(x)/sin(60) = sin(x+10) / (2*sin(40)*sin(80))
sin(x)/(2*sin(60)*sin(20)) = sin(x+10) / (4*sin(60+20)*sin(60-20)*sin(20))
sin(x)/(2*sin(60)*sin(20)) = sin(x+10) / sin(3*20)
(1/2)*sin(x) = sin(x+10)*sin(20)

if we say sin(x)=sin(20) -> x = 20
which leaves us with sin(x+10)=sin(30)=1/2 which is true, so x=20 is the solution.
```

Is there any way to "teach" it?

Here is the code I have written:

```
from sympy import symbols
from sympy.solvers import solve, nsolve
from sympy import sin, S, pi


x, z = symbols('x, z', real=True, positive=True)

degrees = pi/180

eqs = [
    sin(40*degrees) / sin(30*degrees) - z / sin(80*degrees),
    sin(x*degrees) / sin(60*degrees) - sin((x+10)*degrees) / z
]
    
rn = nsolve(eqs, [x, z], [1, 1])
print('Numeric')
print(rn)

print('')
print('Symbolic')
rs = solve(eqs, [x, z], domain=S.Reals)
print(rs)
```

Background: The system of equations arises when trying to solve this problem: https://www.youtube.com/watch?v=NAnnnXtE5fw
