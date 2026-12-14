# 25360: lambdify with module="sympy" and Rational in expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25360](https://github.com/sympy/sympy/issues/25360) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-07-13 |
| **Updated** | 2023-07-14 |

## Body

I'm trying to evaluate a polynomial in order to have an exact result:

```py
from sympy import *
var("x, y")
expr = 19 * x**19 * y**19 * (Rational(1, 3) - x**2 + x * y) - x * y
```

`subs` works fine:

```py
expr.subs({x: 6, y: 7})
# out: 835838679390093387381195746574294
```

However, I'm trying to understand how much time it takes to evaluate it. I can't use `subs` with `%timeit` because `subs` is cached. So I thought I could convert the expression to a lambda function and let sympy do the evaluation:

```py
f = lambdify([x, y], expr, "sympy")
print(f(6, 7))
# out: 8.358386793900933e+32
```

Surprise, the lambda function returns a float number even when the evaluation module is sympy. This is the problem:

```py
import inspect
print(inspect.getsource(f))
# def _lambdifygenerated(x, y):
#     return 19*x**19*y**19*(-x**2 + x*y + 1/3) - x*y
```

The rational number 1/3 has been written as literal Pyhon, and not with `Rational(1, 3)`.
