# 27834: Inconsistent Results for ```ask(Q.zero(expr), Q.eq(var, value))``` with and without the ```Q.real``` assumption

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27834](https://github.com/sympy/sympy/issues/27834) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2025-03-27 |
| **Updated** | 2025-06-05 |

## Body

#### Description:
When evaluating whether an expression is zero using ```ask(Q.zero(...), ...)``` with an equality condition, there seems to be an inconsistency in the results when the variable is explicitly declared as real versus when the ```Q.real``` assumption is added later.

#### Code Snippet Demonstrating the Issue:
Case 1: Variable explicitly declared real
```
from sympy import symbols, ask, Q
x = symbols('x', real=True)
print(ask(Q.zero(x - 1), Q.eq(x, 1)))  # Output: True (Expected)
```

Case 2: Variable without explicit real assumption but with Q.real in the condition
```
from sympy import symbols, ask, Q
y = symbols('y')
print(ask(Q.zero(y - 1), Q.eq(y, 1) & Q.real(y)))  # Output: None (Unexpected)
```

#### Expected Behavior:
In both cases, the expression y - 1 should evaluate to zero when y is equal to 1 and is known to be real. Since the conditions ```Q.eq(y, 1) & Q.real(y)``` explicitly state that y is real and equal to 1, the result should logically be ```True```, consistent with the first case.
