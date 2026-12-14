# 29801: `(z * conjugate(z)).is_real` gives `None` instead of `True`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29801](https://github.com/sympy/sympy/issues/29801) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2026-05-28 |
| **Updated** | 2026-05-31 |

## Body

Running the code bellow
```py
from sympy import symbols, simplify, conjugate, sqrt, I, exp

x = symbols("x", complex=True)
y = symbols("r", real=True) * exp(I * symbols("phi", real=True))

def f1(v):
    return (v * conjugate(v)).simplify()
    
def f2(v):
    return (sqrt(v * conjugate(v)) - conjugate(sqrt(v * conjugate(v)))).simplify()

print([f1(x).is_real, f1(y).is_real])
print([f2(x), f2(y)])
```
outputs
```py
[None, True]
[sqrt(x*conjugate(x)) - conjugate(sqrt(x*conjugate(x))), 0]
```

So writing complex variables explicitly in polar form results in better simplification than just using a complex symbol.
This is causing multiple problems like https://github.com/sympy/sympy/issues/9890.
Ideally simplification would aggregate `z * conjugate(z)` and set it as a real value, although I'm not sure how doable that is.
