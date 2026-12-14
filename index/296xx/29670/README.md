# 29670: Infinite summations containing a parameter

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29670](https://github.com/sympy/sympy/issues/29670) |
| **State** | open |
| **Labels** | `concrete` |
| **Opened** | 2026-04-11 |
| **Updated** | 2026-05-05 |

## Body

I'm not sure if I've encountered a bug. It is far more likely that I am missing something, because I am a SymPy newbie (apologies in advance!).

The following code does not return the expected closed-form expression:
```
from sympy.abc import n
a = Symbol('a',real=True)
Sum(1/(n**2 + a**2),(n,1,oo)).doit()
```  
On the other hand, if I explicitly substitute the parameter `a` with an internal constant, e.g. `Sum(1/(n**2+exp(1)**2),(n,1,oo)).doit()`, then I get the expected result. Other choices of substitution, e.g. exp(2), exp(pi), etc, also work fine. I could exploit this trick as a work-around, but this seems ridiculous. 

I feel like there must be a way to tell SymPy to treat a symbol like an internal constant, but I can't figure out how to do it. Any advice would be much appreciated.
