# 28312: Unexpected "expr not of form a*x**b: 3.1915"

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28312](https://github.com/sympy/sympy/issues/28312) |
| **State** | open |
| **Labels** | `floats`, `integrals.meijerg` |
| **Opened** | 2025-08-11 |
| **Updated** | 2025-08-12 |

## Body

Running the following code

```python
from sympy import *
from sympy.simplify.simplify import nthroot
x, y = symbols('x, y', real=True)
I = Integral((2*x**8+1)*(x**8+1)**(1/2)/(x**17+2*x**9+x),x)
I1 = I.doit()
I1.transform(x, nthroot(y-1, 8)).doit()
```

results in a somewhat bizarre error of 

```
_CoeffExpValueError: expr not of form a*x**b: 3.19153824321146
```

Why would it occur?
