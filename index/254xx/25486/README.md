# 25486: square root of -1/2 is not the same as square root of 1/x for x= -2?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25486](https://github.com/sympy/sympy/issues/25486) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-08-09 |
| **Updated** | 2023-11-16 |

## Body

I was getting ambiquos results using sympy, and it all boiled down to the issue that can be reproduce by the following simple code.

`import sympy as smp
from sympy import sqrt

x = smp.symbols('x')

expr1 = sqrt(1/x)

expr2 = sqrt(1/-2)

value1 = smp.lambdify((x), expr1)

value2 = smp.lambdify((x), expr2)

xnum = -2 + 0j

print('Value1 = ',value1(xnum ))
print('Value2 = ',value2(xnum))`

output:

Value1 =  -0.7071067811865476j
value2 =  0.707106781186548j

As we can see, there is a sign ambiguity.

This issue got fixed when I used the module 'mpmath' with lambdify. i.e.

`value1 = smp.lambdify((x), expr1, modules='mpmath')`
