# 6699: Strange behavior with the solve() function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6699](https://github.com/sympy/sympy/issues/6699) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2013-01-22 |
| **Updated** | 2020-03-07 |

## Body

Hello,

  I have a function with some parameters and when I ask sympy to solve it in the general form, it take some time (30 secs or so) and when I replace the parameters with some values, instead of solving it much faster, my computer starts using much more memory (one of the cores is at 100%) and after some minutes and before it eats all my memory, I stop the process. 

  I attach here my code:
```
from sympy import *
r=var('r', real=True)
q=var('q', real=True)
rho=var('rho', real=True)
shame=var('shame', real=True)
gamma1=var('gamma1', real=True)
beta1=var('beta1', real=True)
w=var('w', real=True)
U1 = (1- (1-shame)*((1-r)/(1+rho*r))**2)*gamma1*(1-r*(q+rho*q-rho))/(1+rho*r)+beta1*ln(w/(1+rho*r))
U1prime = U1.diff(r)
U1primeSub = U1prime.subs({rho:0.25, shame:-0.3, gamma1:1, beta1:4.7, w:1})
```

So, if I do:
```
rstar= solve(U1prime, r)
```
I get a generic solution (depending on rho, shame, gamma1, beta1 and w) in 30 secs or so. If, instead, I do:
```
rstar= solve(U1primeSub, r)
```
It get stucked. It should be, I think, the way around. 

Thank you in advance,

 Lorenzo

