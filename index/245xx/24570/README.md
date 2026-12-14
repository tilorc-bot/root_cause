# 24570: Issue while converting text/string into sympy math expression using sympify or parse_expr

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24570](https://github.com/sympy/sympy/issues/24570) |
| **State** | open |
| **Labels** | `parsing`, `unevaluated` |
| **Opened** | 2023-01-22 |
| **Updated** | 2023-01-22 |

## Body

I want my Python program to take text/string containing math formula/expression as input and convert it into latex format so that it can print/display in math format (eventually in a Word document). I am using the below code :

```
from sympy import *
text1 = '[1/1, -1/1, 1/4, 1/101]'
#expr1 = parse_expr(text1, evaluate=False)
expr1 = sympify(text1, evaluate=False)
print('type of expr1 ', type(expr1), expr1)
latex_expr = latex(expr1)
print('type of latex expr ', type(latex_expr), '[', latex_expr, ']')
```
I have tried both parse_expr() as well as sympify().

For some unknown reason, the output of this program is as follows:

type of expr1  <class 'list'> [1/1, -1/1, 1/4, 1/101]
type of latex expr  <class 'str'> [ \left[ 1 \cdot 1^{-1}, \  - 1^{-1}, \  1 \frac{1}{4}, \  1 \frac{1}{101}\right] ]

I am not able to figure out why an extra 1 is appearing in the latex output before \frac. As per my observation, this is happening only when numerator of the fraction in text1 is 1. For all other numerators given in text1, the latex output is correct. Also, if both numerator and denominator are 1, latex output is showing exponent ^ instead of frac.

I am using "evaluate=False" because I don't want the simplified form of the expression in the end output. For example, an input '2/4' needs to be displayed as 2/4 and not as 1/2.

Any help on this issue is most welcome.
