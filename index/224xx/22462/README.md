# 22462: coefficients in Bernoulli DE

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22462](https://github.com/sympy/sympy/issues/22462) |
| **State** | open |
| **Labels** | `Performance`, `solvers.dsolve`, `solvers.solve` |
| **Opened** | 2021-11-10 |
| **Updated** | 2022-01-08 |

## Body

Hello, everyone! 

I've ran into problems using Bernoulli equation with certain coefficients. I wanted to solve this equation with `dsolve(de, f(x))`
```
de = Eq(f(x).diff(x), 20*f(x)**2 - 500*f(x)/7200)
```
but got stuck on a long executing time. I checked the reduced coefficients
```
de = Eq(f(x).diff(x), 2*f(x)**2 - 5*f(x)/7)
```
and got this answer:
```
Eq(x - 7*log(f(x) - 5/14)/5 + 7*log(f(x))/5, C1)
```
By using `classify_ode` I found out that equations aren't completely classified. They aren't classified as 'Bernoulli' so I can't use a hint to point the type manually. I checked all available coefficients from -2 to 2 and it turns out that equations based on some of them aren't classified as Bernoulli equations. 
```
from sympy import *
f = Function("f")
x = symbols("x")
for i in range(-2,3,1):
    for j in range(-2,3,1):
        if i != 0 and j != 0:
            de = Eq(f(x).diff(x), i*f(x) + j*f(x)**2)
            if classify_ode(de).count('Bernoulli') == 0:
                print(de) 
# gives
#Eq(Derivative(f(x), x), -2*f(x)**2 - 2*f(x))
#Eq(Derivative(f(x), x), -2*f(x)**2 - f(x))
#Eq(Derivative(f(x), x), -2*f(x)**2 + f(x))
#Eq(Derivative(f(x), x), -2*f(x)**2 + 2*f(x))
```
Using `dsolve` leads to the correct answers for this four equations. However changing `-2*f(x)**2` to `-0.5*f(x)**2` leads to incomplete answers.

I am running SymPy 1.9. I checked live version with SymPy 1.5.1 and have similar results, except that the type is classified as Bernoulli and I can manually specify it with `hint='Bernoulli'` and get the right answers.

Any suggestions to solve the initial equation with SymPy 1.9?

 Thanks in advance
