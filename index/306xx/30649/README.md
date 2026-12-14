# 30649: Simplification of complex exponential to trigonometric function fails for simple example

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30649](https://github.com/sympy/sympy/issues/30649) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-10-02 |
| **Updated** | 2026-10-25 |

## Body

Consider the following code:
``` python
from sympy import *

theta1, theta2 = symbols('theta_1 theta_2')
expr = (exp(I * theta1) / 2 + exp(-I * theta1) / 2) * cos(theta2) + cos(theta1) 
expr.trigsimp()
```

The output is unchanged despite the obvious identity to turn the complex exponentials into a cosine. If `simplify` is applied, then it just distributes the complex exponentials and also fails to use the simplifying identity.

The ideal behavior would be to turn `exp(I * theta1) / 2 + exp(-I * theta1) / 2` into `cos(theta1)`. 
