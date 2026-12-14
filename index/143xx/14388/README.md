# 14388: unexpected behavior of .subs() method

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14388](https://github.com/sympy/sympy/issues/14388) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2018-03-05 |
| **Updated** | 2019-02-26 |

## Body

Consider the following code:

```
from sympy import *

# Segment 1: Explicitly instantiate symbols x, y as complex
x, y = symbols("x y", complex=True)
expr = x**4 - 4*x**3 + 4*x**2 - 2*x + 3
replacements = \
    [(x**i, y**i) for i in range(5) if i%2==0]
new_expr = expr.subs(replacements)
print("symbols x, y instantiated as complex")
print("replacements list is:", "\b\n   ", replacements)
print("expr is:", "\b\n   ", expr)
print("new_expr is:", "\b\n   ", new_expr)

# Segment 2: Repeat above code, but explicitly instantiate symbols x, y as real
x, y = symbols("x y", real=True)
expr = x**4 - 4*x**3 + 4*x**2 - 2*x + 3
replacements = \
    [(x**i, y**i) for i in range(5) if i%2==0]
new_expr = expr.subs(replacements)
print("symbols x, y instantiated as real")
print("replacements list is:", "\b\n   ", replacements)
print("expr is:", "\b\n   ", expr)
print("new_expr is:", "\b\n   ", new_expr)
```

If one examines the outputs from the two segments of code, one sees that SymPy leaves the term `4*x**3` in `expr` unchanged in the first segment but changes that term to `4*y**2*Abs(y)` in the second segment.  I would expect that the second segment should act identically to the first.  
