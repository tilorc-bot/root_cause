# 20932: Sum can evaluate to wrong result with more than 50 iterations

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20932](https://github.com/sympy/sympy/issues/20932) |
| **State** | open |
| **Labels** | `concrete`, `core.evalf` |
| **Opened** | 2021-02-10 |
| **Updated** | 2025-05-03 |

## Body

I have found that when a `Sum` has more than 50 iterations, SymPy can evaluate it to the wrong result.  The following is an example I noticed.

```
from sympy.stats import *

w,k,n=symbols('w k n',integer=True)

expr=sin(k/128) - Sum(sin(w/64)*binomial(k, w)*binomial(128 - k, 64 - w)/ \
   23951146041928082866135587776380551750, (w, 0, 64)) + S(1)/256
print(expr.subs(k,50).n()) # Correct result
print(expr.subs(k,51).n()) # Wrong result

# Summation rather than sum, so it simplifies
expr=sin(k/128) - summation(sin(w/64)*binomial(k, w)*binomial(128 - k, 64 - w)/ \
   23951146041928082866135587776380551750, (w, 0, 64)) + S(1)/256
print(expr.subs(k,50).n()) # Correct result
print(expr.subs(k,51).n()) # Correct result

hgeo=Hypergeometric('H',2*n,k,n)
func=sin(k/n) - 1/(2*n)
# Builds Sum object
equ = func.subs(n,2*n).subs(k,k) - E(func.subs(n,n).subs(k,hgeo))
print(equ.subs(n,64).subs(k,50).n()) # Correct result
print(equ.subs(n,64).subs(k,51).n()) # Wrong result

```

