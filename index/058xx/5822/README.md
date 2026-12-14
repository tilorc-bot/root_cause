# 5822: What should summation() do with non-integer limits?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5822](https://github.com/sympy/sympy/issues/5822) |
| **State** | open |
| **Labels** | `Bug`, `concrete`, `imported` |
| **Opened** | 2011-10-10 |
| **Updated** | 2021-11-19 |

## Body

```
Hi,

while trying to do a simple summation in sympy 0.7.1 I got a division by zero error which should not happen.

The session looks as follows:

>>> from sympy import *
>>>
>>> a, x = symbols('a x')
>>> f = exp(a*x)
>>> g = summation(f, (x, -0.5, 0.5))
>>> g_func = lambdify(a, g)
>>> g_func(0)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "<string>", line 1, in <lambda>
ZeroDivisionError: float division by zero

What I would expect for g is
g = exp(-0.5*a) + exp(0.5*a) and therefore
g(0) = 2.0

but the summation gives this result:
g = (-exp(1.5*a) + exp(-0.5*a))/(-exp(a) + 1), which sympy does not want to simplify any further and fails for a=0.

Thanks for looking into this!
Alexander
```

Original issue for #5822: http://code.google.com/p/sympy/issues/detail?id=2723
Original author: https://code.google.com/u/115849668097078750829/

