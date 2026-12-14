# 24060: Nonlinsolve wrong solution

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24060](https://github.com/sympy/sympy/issues/24060) |
| **State** | open |
| **Labels** | `Performance`, `solvers`, `solvers.nonlinsolve`, `solvers.solve` |
| **Opened** | 2022-09-15 |
| **Updated** | 2022-10-04 |

## Body

Hello, 

I would like to automatise the resolution of this kind of equations (and increase litle by litle the number of variables) :

```
a*exp(-b*90)=33
a*exp(-b*92)=66
```
I first tried this with one equation and it worked:

```
import sympy as sym
from sympy import solveset, S
from sympy.abc import x
from sympy import Symbol

a = symbols('a')
eq=sym.Eq(sym.exp(a*90),33)
solveset(eq,a,domain=S.Reals)
```

Then I tried this but it didn’t work :

```
a,b = symbols('a,b')
eq1 = sym.Eq(a*sym.exp(-b*90),33)
eq2 = sym.Eq(a*sym.exp(-b*92),66)
result=sym.solveset([eq1,eq2],(a,b),domain=S.Reals)

```
I get the following error, I guess the exponential is the problem?

```
ValueError                                Traceback (most recent call last)
Input In [59], in <cell line: 9>()
      7 eq1 = sym.Eq(a*sym.exp(-b*90),33)
      8 eq2 = sym.Eq(a*sym.exp(-b*92),66)
----> 9 result=sym.solveset([eq1,eq2],(a,b),domain=S.Reals)

File C:\ProgramData\Anaconda\lib\site-packages\sympy\solvers\solveset.py:2178, in solveset(f, symbol, domain)
   2175     return S.EmptySet
   2177 if not isinstance(f, (Expr, Relational, Number)):
-> 2178     raise ValueError("%s is not a valid SymPy expression" % f)
   2180 if not isinstance(symbol, (Expr, Relational)) and  symbol is not None:
   2181     raise ValueError("%s is not a valid SymPy symbol" % (symbol,))

ValueError: [Eq(a*exp(-90*b), 33), Eq(a*exp(-92*b), 66)] is not a valid SymPy expression

```
Then I tried :

```
import sympy as sym
from sympy import symbols, nonlinsolve

a, b = symbols('a, b', real=True)
eq1 = sym.Eq(a*sym.exp(-b*90),33)
eq2 = sym.Eq(a*sym.exp(-b*92),66)

sol = nonlinsolve([eq1,eq2],[a,b])
print(sol)

```
I get

`{(NaN, NaN),(33𝑒90𝑖(2𝑛𝜋+𝜋)35184372088832, {𝑖(2𝑛𝜋+𝜋)+log(2⎯⎯√2)|||||𝑛∈ℤ}),(33𝑒180𝑛𝑖𝜋35184372088832, {2𝑛𝑖𝜋+log(2⎯⎯√2)|||||𝑛∈ℤ})}
`

However I want real solutions and if I solve if by hand, i get a= 33*2**(-45) and b= -ln(2)/2. I don't understand why I don't get this solution when computed. 

I checked if the manual solution belongs to the computed solution but I get `false`. 
```
sol_byhand=(33*2**(-45),-sym.log(2)/2)
sol_byhand in sol
```
Is it normal? It was suggested [here to raise an issue](https://stackoverflow.com/questions/73698509/resolution-of-multiple-equations-with-exponential?noredirect=1#comment130174276_73698509).

Thanks for reading

