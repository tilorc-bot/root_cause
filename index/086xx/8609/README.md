# 8609: integrate 1/(a - log(x + b)) 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8609](https://github.com/sympy/sympy/issues/8609) |
| **State** | open |
| **Labels** | `Enhancement`, `integrals` |
| **Opened** | 2014-12-13 |
| **Updated** | 2014-12-13 |

## Body

Hi,
I would like to calculate the indefinite integral of this function 1/(a - log(x + b)) so I typed in python3 shell:

from sympy import *
x = Symbol('x')
a = Symbol('a')
b = Symbol('b')
integrate(1/(a - log(x + b)) , x)

But it gives me this output:

">>> integrate(1 / (a + log(x + b) ), x)
Integral(1/(a + log(b + x)), x)

So it simply return what I type, but if I type a simpler function (ex. x**2) it works.
If I try to calculate the same integral in wolframalpha.com it gives me:

-(E^a ExpIntegralEi[-a + Log[b + x]])

That seems to be right.

Thanks

