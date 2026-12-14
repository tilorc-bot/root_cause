# 16441: integrate does not account for assumptions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16441](https://github.com/sympy/sympy/issues/16441) |
| **State** | open |
| **Labels** | `assumptions`, `integrals` |
| **Opened** | 2019-03-25 |
| **Updated** | 2019-03-26 |

## Body

I do not discount that it may be user-error, but I cannot get integrate to take my assumptions into account.

The following is a smaller version of what I am trying to do. It is an export of a Jupyter Notebook which is why I have a bunch of `_` statements to show results.

SymPy 1.3, Python 3.6.8

```python
from sympy import *
from sympy.assumptions.assume import global_assumptions

x0,x1,b0,b1 = symbols('x0,x1,b0,b1')

# Add these to a list first since I will try to use them later
ass = []
ass.append(Q.positive(b0))
ass.append(Q.finite(b0))
ass.append(Q.positive(b1))
ass.append(Q.finite(b1))

# First attempt:
for ass_ in ass:
    global_assumptions.add(ass_)

F = exp(b0*x0 + b1*x1) - (exp(b0) - 1)*(exp(b1) - 1)/(b0*b1)

print(integrate(F,(x0,0,1),(x1,0,1)))

with assuming(*ass):
    _ = integrate(F,(x0,0,1),(x1,0,1))
print(_)

with assuming(*ass):
    _ = simplify(integrate(F,(x0,0,1),(x1,0,1)))
print(_)
```

These all do not take into account the assumptions. Am I missing something? Or is SymPy missing it?
