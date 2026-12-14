# 16750: plotting logarithm (handle imaginary and infinit)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16750](https://github.com/sympy/sympy/issues/16750) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2019-04-28 |
| **Updated** | 2020-01-25 |

## Body

With `x = symbols('x')`:
When naively plotting `plot(ln(x))` the plot is empty and no error is given. I would imagine, that in general a notification of the presence of poles or complex numbers would be helpful. If that is what is breaking it.
 
With prior knowledge setting the range reasonably `plot(ln(x),(x,0.1,5)` yields the correct plot.
Even the range from `plot(ln(x),(x,0.0,5)` behaves nicely,

Interestingly however `plot(ln(x),(x,0,10))` gives the following warning (to report a bug)

error message: sympy/plotting/experimental_lambdify.py:233: UserWarning: The evaluation of the expression is problematic. We are trying a failback method that may still work. Please report this as a bug.


