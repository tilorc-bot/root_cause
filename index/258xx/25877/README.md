# 25877: Cannot evaluate simple integrals

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25877](https://github.com/sympy/sympy/issues/25877) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2023-11-06 |
| **Updated** | 2024-01-06 |

## Body

Hi I tried the integral
```
from sympy import *

x, a, b = symbols('x a b')

integrate(sin(x)*(a*cos(x) - b)/(a**2 + b**2 - 2*a*b*cos(x))**(3/2), x)

```
The output just echos the input

The answer can be easily found to be 

```
(-a + b*cos(x))/((b**2)*sqrt(a**2 + b**2 -2*a*b*cos(x)))
```
Another example is 

```
integrate(cos(x)/(1 - (b**2)*(sin((x -a))**2)**(3/2), x);
```
sympy just hanged,

The answer can be found by hand or with Mathematica

```
(2*(1 - b**2)*sin(x) + (b**2)*sin((2*a - x)))/(2*(1 - b**2)*sqrt(1 - (b**2)*(sin((a -x))**2))

```
 python 3.10.9

sympy 1.12

OS Ubuntu 22.04
