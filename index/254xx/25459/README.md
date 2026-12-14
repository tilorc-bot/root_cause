# 25459: Request behavior change when using  sym.evaluate(False)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25459](https://github.com/sympy/sympy/issues/25459) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-08-02 |
| **Updated** | 2023-08-02 |

## Body

Hi,

I would like for sympy to stop evaluating an expression.

Here is a simplified example:

```
import numpy as np
import sympy as sym

a,b,c = sym.symbols('a b c')

with sym.evaluate(False):
    exp1 = (c + b) - (b + c - a)
```

`exp1` should evaluate to `a`

However, when I `print(exp1)` the is a signal change and the expression is not correct anyone. 
A more detailed explanation can be found in [https://stackoverflow.com/questions/76807108/stop-sympy-from-evaluating-an-expression/76807346?noredirect=1#comment135416907_76807346]

Could this behavior be corrected?

Best Regards
