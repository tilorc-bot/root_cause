# 24104: still having problem in lambdification

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24104](https://github.com/sympy/sympy/issues/24104) |
| **State** | open |
| **Labels** | `Performance`, `concrete`, `core.evalf`, `plotting` |
| **Opened** | 2022-10-02 |
| **Updated** | 2023-01-14 |

## Body


      from sympy import *
       x,t,h,l,a,n,c,s=var('x t h l a n c s')

       def y(x,t):
            return (2*h*l**2)/(a*(l-a)*pi**2)*summation(sin(n*pi*a/l)*sin(n*pi*x/l)*cos(n*pi*c*t/l)*(1/n**2),(n,1,oo))

       display(y(x,t))
       t=0
       h=1
       l=1
       a=0.3
       plotting.plot(y(x,0),(x,0,l))

Output:
...\Python\Anaconda\lib\site-packages\sympy\plotting\experimental_lambdify.py:188: UserWarning: The evaluation of the expression is problematic. We are trying a failback method that may still work. Please report this as a bug.
  return self.__call__(args)
