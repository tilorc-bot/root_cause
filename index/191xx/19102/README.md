# 19102: solving trig equations results in an overly complex but correct result

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19102](https://github.com/sympy/sympy/issues/19102) |
| **State** | open |
| **Labels** | `Could Close`, `solvers.solve` |
| **Opened** | 2020-04-11 |
| **Updated** | 2020-05-31 |

## Body

solving trig equations returns an overly complex but correct result.
Example:
``` python
from sympy import *
b = symbols(" b")
eq1 = Eq(cos(b) * 3, sin(b)) 
eq2 = Eq( 3, tan(b)) #eq1 and eq2 are equivalent
pretty_print(solve(eq1, b)) #returns [-2*atan(1/3 - sqrt(10)/3), -2*atan(1/3 + sqrt(10)/3)]
pretty_print(solve(eq2, b)) #returns [atan(3)]
```
changing the domain doesn't have effect
```python
pretty_print(solve(eq1, b, domain=S.Reals)) #returns [-2*atan(1/3 - sqrt(10)/3), -2*atan(1/3 + sqrt(10)/3)]
pretty_print(solve(eq1, b, domain=S.Rationals)) #returns [-2*atan(1/3 - sqrt(10)/3), -2*atan(1/3 + sqrt(10)/3)]
```
The answer is correct, i.e, ```2*atan(1/3 + sqrt(10)/3) == atan(3)``` 
I have attempted to simplify but to no avail.
```python
a = solve(eq1, b)
trigsimp(a[1]) #returns -2*atan(1/3 + sqrt(10)/3)
expand_trig((a[1]) #returns -2*atan(1/3 + sqrt(10)/3)
```
whole code
```python
from sympy import *
b = symbols(" b")
eq1 = Eq(cos(b) * 3, sin(b)) 
eq2 = Eq( 3, tan(b)) #eq1 and eq2 are equivalent
pretty_print(solve(eq1, b)) #returns [-2*atan(1/3 - sqrt(10)/3), -2*atan(1/3 + sqrt(10)/3)]
pretty_print(solve(eq2, b)) #returns [atan(3)]

pretty_print(solve(eq1, b, domain=S.Reals)) #returns [-2*atan(1/3 - sqrt(10)/3), -2*atan(1/3 + sqrt(10)/3)]
pretty_print(solve(eq1, b, domain=S.Rationals)) #returns [-2*atan(1/3 - sqrt(10)/3), -2*atan(1/3 + sqrt(10)/3)]

a = solve(eq1, b)
trigsimp(a[1]) #returns -2*atan(1/3 + sqrt(10)/3)
expand_trig(a[1]) #returns -2*atan(1/3 + sqrt(10)/3)
```
