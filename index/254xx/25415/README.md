# 25415: init_vprinting wrong derivative shown with Latex

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25415](https://github.com/sympy/sympy/issues/25415) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-07-23 |
| **Updated** | 2023-07-27 |

## Body

I was playing with the `sympy.physics.mechanics` module, but I found a bug when rendering a derivative with Latex.

```py
from sympy import *
import sympy.physics.mechanics as me
me.init_vprinting()
# init_printing()
R = Symbol('R')
t = Symbol('t')
L = Symbol('L')
theta = Function('theta')
e = -R*sin(theta(t))*Derivative(theta(t), t) - R*sin(theta(t))*Derivative(asin(R*sin(theta(t))/L), t)
e
```
![image](https://github.com/sympy/sympy/assets/9921777/2ec20306-9092-4a59-842b-668fdaae83d3)

The terms inside the big parenthesis is an unevaluated derivative, but it is not clear by looking at it the way it is rendered.

In contrast, this is what SymPy's `LatexPrinter` shows:

```py
init_printing()
e
```
![image](https://github.com/sympy/sympy/assets/9921777/f282c30a-5049-491c-ad22-e7b63e540962)

