# 22493: Series expansion introduces new variables

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22493](https://github.com/sympy/sympy/issues/22493) |
| **State** | open |
| **Labels** | `core`, `series` |
| **Opened** | 2021-11-14 |
| **Updated** | 2022-01-04 |

## Body

Hi all, I'm trying to automatically compute 2nd order accurate stencil values for a homework exercise (to set the context, doesn't matter). So just taylor expanding a function `u(x,y)` at various neighbouring points at spacing `h`.

If I run this:

```python
from sympy import *
x, y, h = symbols('x y h')
u = Function('u')
u(x-h, y).series(h, x0=0, n=3).simplify()
```

I get a perfectly reasonable output:
![image](https://user-images.githubusercontent.com/15674457/141689365-2587c681-0f5e-4dc6-9d95-d2117a4c29b3.png)

However, if I expand one of the corner values of the stencil
```python
from sympy import *
x, y, h = symbols('x y h')
u = Function('u')
u(x-h, y-h).series(h, x0=0, n=3).simplify()
```
I get this:

![image](https://user-images.githubusercontent.com/15674457/141689575-205e2c9d-12fb-4434-a549-32c624c69232.png)

which has gained some strange `xi` and `_x` variables, resulting from the original `Subs` object in the expression. This is more clear if we print as ascii:

```
u(x, y) - h*(Derivative(u(x, y), x) + Derivative(u(x, y), y)) + h**2*(Derivative(u(x, y), (x, 2)) + Derivative(u(x, y), (y, 2)) + 2*Derivative(u(_x - xi, y), _x - xi, y))/2 + O(h**3)
```


Of course this is not what is expected. For example if I query WolframAlpha for the same question `"taylor expand u(x-h, y-h) up to 2rd order"` I get

![image](https://user-images.githubusercontent.com/15674457/141689502-f1810a8d-2fa8-4451-a213-a01450d40649.png)

which is the right answer.

Is this a bug or am I doing something wrong?

Kind regards,
Lennart
