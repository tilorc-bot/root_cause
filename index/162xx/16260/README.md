# 16260: Bug and Unnessesary Relation Complexity

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16260](https://github.com/sympy/sympy/issues/16260) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise`, `plotting` |
| **Opened** | 2019-03-14 |
| **Updated** | 2019-08-19 |

## Body

_Using `Sympy 1.3`_

I am trying to plot the solutions to the wave equation but keep the initial conditions factored out until the last moment.

Here is the minimal working example:

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*- #

from sympy import *
from sympy.plotting import plot3d


def wave_equation(u0, u_prime0, c=1):
    def solution(x, t):
        s = symbols('s')
        ct = c * t
        left, right = x - ct, x + ct
        average_position = (u0(left) + u0(right)) / 2
        average_velocity = 1 / (2 * c) * integrate(u_prime0(s), (s, right, left))
        return average_position + average_velocity
    return solution


def f(s):
    """The initial height of the wave."""
    ### Cannot use comparison #############################################
    # if -2 <= s <= -1 or 1 <= s <= 2:
    #     return 1
    # return 0
    #######################################################################

    ### Cannot use piecewise ##############################################
    # def p(r):
    #     return Piecewise((1, -2 <= r <= -1 or 1 <= r <= 2), (0, True))
    # return p(s)
    #######################################################################

    left = Heaviside(s + 2, 0.5) - Heaviside(s + 1, 0.5)
    right = Heaviside(s - 1, 0.5) - Heaviside(s - 2, 0.5)
    return left + right


def g(s):
    """The initial velocity of the wave."""
    return 0


if __name__ == '__main__':
    x, t = symbols('x t')
    solution = wave_equation(f, g, c=1)
    plot3d((solution(x, t), (x, -10, 10), (t, 0, 3)), xlabel='x', ylabel='t', title='c = 1')
```

Which plots the appropriate thing but prints:

```bash
/usr/local/miniconda3/lib/python3.7/site-packages/sympy/plotting/experimental_lambdify.py:165: UserWarning: The evaluation of the expression is problematic. We are trying a failback method that may still work. Please report this as a bug.
  warnings.warn('The evaluation of the expression is'
```
(yes the error message ends there)

Is there some way of providing a simple comparison-like function as the first implementation of `f` above instead of using `Heaviside`? What about arbitrary indicator functions? Is there a way to provide lazy evaluation? It just seems unnecessarily complicated to do this sort of manipulation. I understand that this would work with comparison (well just with `Piecewise`) if I were to insert the `Piecewise` directly into the solution, but then there is no point in factoring out the code here. 

I appreciate any support here.

See Also
========
#8616 where the same plotting error occurred
#7646 
#9654
#11865 
esp. #15302

