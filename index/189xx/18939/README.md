# 18939: Bug: Solveset with piecewise constant functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18939](https://github.com/sympy/sympy/issues/18939) |
| **State** | open |
| **Labels** | `solvers`, `solvers.solveset` |
| **Opened** | 2020-03-23 |
| **Updated** | 2020-06-03 |

## Body

Hi! I couldn't find a procedure to call for inverting a specified real-valued function.
For inverting I mean that it should return the different branches of the inverse, i.e. if I would ask it to invert $f(x) = x^2$ I would like to have returned $(g_1(y) = \sqrt{y}, y \in [0, \infty])$ and $(g_2(y) = - \sqrt{y}, y \in [0, \infty])$.

The "trick" of using solveset as in
```python
from sympy import *
x, y = var("x y", real=True)
solveset(y - f(x), x, Reals)
```
seems not to specify the validity domain of the returned functions (i.e. in the example above does not return the result as Image(x -> sqrt(x), [0, \infty]) but only returns sqrt(x), sqrt(-x)).

Moreover it also appears to have major difficulties in dealing with the inversion of piecewise constant functions, such as the Heaviside function:
```python
H = Lambda(x, Max(x, 0).diff(x))
solveset(y - H(x), x, Reals)
```
returns emptyset, while I would expect it to return a piecewise definition such as:
- If y = 0, then (-\infty, 0]
- If y = 1, then (0, \infty)
- Otherwise, Emptyset

Is there any function that does this that I have overlooked? How difficult would it be to integrate such functionality (returning more appropriate information from solveset in functional form) into sympy?
